#!/usr/bin/env python3
"""
SCE Design System 1.7 - Conformance Checker (guardrail), Python port.
----------------------------------------------------------------------------
Stack-agnostic. Flags design-token violations in ANY source that carries
style: CSS/SCSS/LESS, HTML, JSX/TSX, Vue, Svelte, Astro, PHP, Python,
Ruby/ERB, and template languages (Jinja, Handlebars, Twig, Blade, ...).

Self-contained: reads the bundled token set at ../reference/tokens.json.
Standard library only (Python 3.8+). Behaviourally matches the Node version
(scripts/check-sce-conformance.mjs) - use whichever runtime you have.

Usage:
  python3 check_sce_conformance.py [paths...] [options]

Options:
  --strict            Exit non-zero on warnings too (not just errors).
  --json              Emit findings as JSON.
  --quiet             Print only the summary line.
  --max-warnings N    Fail if warnings exceed N.
  --ext a,b,c         Comma-separated extensions to scan (overrides defaults).
  -h, --help          Show help.

Escape hatch: add a comment containing `sce-allow` to the offending line.
`sce-allow` alone suppresses every rule on that line; `sce-allow rule-a,rule-b`
only those.

Exit codes: 0 = clean (within thresholds), 1 = violations, 2 = bad invocation.
"""

import json
import os
import re
import sys
from urllib.parse import unquote

# ============================================================================
# Token set (self-contained - bundled with the skill)
# ============================================================================

FALLBACK = {
    "fontFamilyName": "Open Sans",
    "typeScalePx": [12, 14, 16, 18, 20, 24, 32, 40],
    "spacingBasePx": 4,
    "radiusPx": [4, 8, 16, 32],
    "hexToToken": {},
}


def load_tokens():
    path = os.path.join(os.path.dirname(__file__), "..", "reference", "tokens.json")
    try:
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
        return {**FALLBACK, **data}
    except Exception:
        return FALLBACK


T = load_tokens()
TYPE = set(T["typeScalePx"])
RADIUS = set(T["radiusPx"])
BASE = T.get("spacingBasePx", 4)
FONT = T.get("fontFamilyName", "Open Sans")
HEX2TOKEN = T.get("hexToToken", {})


def suggest_for_hex(hex_str):
    h = hex_str.lower()
    if re.match(r"^#[0-9a-f]{3}$", h):
        h = "#" + "".join(c + c for c in h[1:])
    tok = HEX2TOKEN.get(h)
    if tok:
        return "Use the token for this color: %s (var(--sce-...) / SceColor.* / SceColors.*)" % tok.split(" / ")[0]
    return "Use a design token (var(--sce-...) / SceColor.* / SceColors.*) - never a raw color"


def hex_from_color_literal(digits):
    """Normalize a Flutter/Compose 0xAARRGGBB or 0xRRGGBB literal to #rrggbb."""
    d = digits[2:] if len(digits) == 8 else digits.rjust(6, "0")[-6:]
    return "#" + d.lower()


# ============================================================================
# Rules
# ============================================================================

HEX = re.compile(r"#[0-9a-fA-F]{3,8}\b")
RAW_FN = re.compile(r"\b(rgba?|hsla?)\(\s*-?[0-9.]")
HALF_STEP = re.compile(r"""(?:^|[\s"'`(])-?(p|px|py|pt|pb|pl|pr|m|mx|my|mt|mb|ml|mr|gap|gap-x|gap-y|space-x|space-y)-(0\.5|1\.5|2\.5|3\.5)\b""")
ARB_TYPE = re.compile(r"\b(?:text|leading)-\[(-?[\d.]+)px\]")
ARB_SPACE = re.compile(r"\b(p[xytblr]?|m[xytblr]?|gap(?:-[xy])?|space-[xy]|inset|top|left|right|bottom)-\[(-?[\d.]+)px\]")
ARB_RADIUS = re.compile(r"\brounded(?:-[a-z]+)?-\[(-?[\d.]+)px\]")
ARB_FONT = re.compile(r"\bfont-\[([^\]]+)\]")
CSS_FONTSIZE = re.compile(r"font-size\s*:\s*([\d.]+)px", re.I)
CSS_SPACING = re.compile(r"\b(margin|padding|gap|row-gap|column-gap|inset)(?:-[a-z]+)?\s*:\s*([^;{}]+)", re.I)
CSS_RADIUS = re.compile(r"border-radius\s*:\s*([^;{}]+)", re.I)
CSS_FONTFAMILY = re.compile(r"font-family\s*:\s*([^;{}]+)", re.I)
# Webfont loaded via CSS @import or an HTML <link> to a font service.
_FONT_HOSTS = r"fonts\.googleapis\.com|fonts\.bunny\.net|use\.typekit|fontshare\.com"
WEBFONT_IMPORT = re.compile(r"@import\s+(?:url\(\s*)?[\"']?[^\"')]*(?:" + _FONT_HOSTS + r")[^\"')]*[?&]family=([^&\"')]+)", re.I)
WEBFONT_LINK = re.compile(r"<link\b[^>]*href=[\"'][^\"']*(?:" + _FONT_HOSTS + r")[^\"']*[?&]family=([^&\"'>]+)", re.I)
PX = re.compile(r"(-?[\d.]+)px")

# --- Mobile (native / cross-platform) -------------------------------------
FLUTTER_COLOR = re.compile(r"\bColor\(\s*0x([0-9a-fA-F]{6,8})\b")  # Flutter & Jetpack Compose
SWIFT_RGB_COLOR = re.compile(r"\b(?:UI)?Color\(\s*(?:\.\w+\s*,\s*)?red:\s*[\d.]")  # SwiftUI / UIKit channels
JS_FONTSIZE = re.compile(r"""\bfontSize\s*:\s*['"]?(\d+(?:\.\d+)?)(?![\d.a-z%])""")
SP_TYPE = re.compile(r"\bfontSize\s*=\s*(\d+(?:\.\d+)?)\.sp\b")  # Compose
SWIFT_FONTSIZE = re.compile(r"\.system\(\s*size:\s*(\d+(?:\.\d+)?)")
JS_SPACE = re.compile(r"""\b(padding|margin)(?:Top|Bottom|Left|Right|Horizontal|Vertical|Start|End)?\s*:\s*['"]?(\d+(?:\.\d+)?)(?![\d.a-z%])""")
JS_GAP = re.compile(r"""\b(gap|rowGap|columnGap)\s*:\s*['"]?(\d+(?:\.\d+)?)(?![\d.a-z%])""")
COMPOSE_SPACE = re.compile(r"\b(padding|PaddingValues|spacedBy)\s*\(\s*(?:[a-zA-Z]+\s*=\s*)?(\d+(?:\.\d+)?)\.dp")
SWIFT_SPACE = re.compile(r"\.padding\(\s*(?:\.[a-zA-Z]+\s*,\s*)?(\d+(?:\.\d+)?)\s*\)")
FLUTTER_SPACE = re.compile(r"\bEdgeInsets\.\w+\(([^)]*)\)")  # scan every number in the args
NUMLIT = re.compile(r"(\d+(?:\.\d+)?)")
JS_RADIUS = re.compile(r"""\bborder[A-Za-z]*Radius\s*:\s*['"]?(\d+(?:\.\d+)?)(?![\d.a-z%])""")
COMPOSE_RADIUS = re.compile(r"\bRoundedCornerShape\(\s*(\d+(?:\.\d+)?)\.dp")
SWIFT_RADIUS = re.compile(r"\bcornerRadius\s*[(:]\s*(\d+(?:\.\d+)?)")
FLUTTER_RADIUS = re.compile(r"\b(?:BorderRadius|Radius)\.circular\(\s*(\d+(?:\.\d+)?)")

FOCUS = re.compile(r"\boutline-none\b|outline\s*:\s*(?:none|0)\b|outline-style\s*:\s*none")
FOCUS_OK = re.compile(r":focus|focus-visible|focus:|box-shadow|\bring\b|outline-offset")

HALF_PX = {"0.5": 2, "1.5": 6, "2.5": 10, "3.5": 14}


def type_fix():
    return "Use a type-scale size: %s (var(--sce-font-size-*) / text-* / SceFontSize.*)" % ", ".join(map(str, T["typeScalePx"]))


def grid_fix():
    return "Snap to the %dpx grid (var(--sce-spacing-*) / p-sce-* / SceSpacing.*)" % BASE


def radius_fix():
    return "Use a radius token: %s (var(--sce-radius-*) / rounded-sce-* / SceRadius.*)" % ", ".join(map(str, T["radiusPx"]))


def font_fix():
    return ('Use the brand typeface %s (var(--sce-font-sans) / font-sans). '
            "Don't override or import another family unless the user explicitly asks; "
            'then suppress with "sce-allow off-brand-font".' % FONT)


def allowed_radius(n):
    return n == 0 or n >= 9999 or n in RADIUS


def is_brand_font(v):
    v = v.strip()
    return FONT.lower() in v.lower() or "var(" in v or re.search(r"inherit|initial|unset", v) is not None


def num(s):
    f = float(s)
    return int(f) if f.is_integer() else f


def rule_color(line):
    out = []
    for m in HEX.finditer(line):
        out.append((m.start() + 1, 'Hardcoded color "%s"' % m.group(0), suggest_for_hex(m.group(0))))
    for m in RAW_FN.finditer(line):
        out.append((m.start() + 1, "Hardcoded %s() color" % m.group(1),
                    "Use a design token from tokens.css (e.g. var(--sce-...)) or hsl(var(--token)); not literal channels"))
    for m in FLUTTER_COLOR.finditer(line):
        out.append((m.start() + 1, "Hardcoded Color(0x%s)" % m.group(1), suggest_for_hex(hex_from_color_literal(m.group(1)))))
    for m in SWIFT_RGB_COLOR.finditer(line):
        out.append((m.start() + 1, "Hardcoded Color(red:green:blue:) channels",
                    "Use a token (SceColor.* from Tokens.swift) - never literal RGB channels"))
    return out


def rule_type(line):
    out = []
    for m in ARB_TYPE.finditer(line):
        n = num(m.group(1))
        if n not in TYPE:
            out.append((m.start() + 1, "Font size %spx is off the type scale" % n, type_fix()))
    for m in CSS_FONTSIZE.finditer(line):
        n = num(m.group(1))
        if n not in TYPE:
            out.append((m.start() + 1, "font-size: %spx is off the type scale" % n, type_fix()))
    for rx in (JS_FONTSIZE, SP_TYPE, SWIFT_FONTSIZE):
        for m in rx.finditer(line):
            n = num(m.group(1))
            if n not in TYPE:
                out.append((m.start() + 1, "Font size %s is off the type scale" % n, type_fix()))
    return out


def rule_spacing(line):
    out = []
    for m in HALF_STEP.finditer(line):
        out.append((m.start() + 1, '"%s-%s" is off the %dpx grid (resolves to %dpx)' % (m.group(1), m.group(2), BASE, HALF_PX[m.group(2)]), grid_fix()))
    for m in ARB_SPACE.finditer(line):
        n = num(m.group(2))
        if n % BASE != 0:
            out.append((m.start() + 1, '"%s-[%spx]" is off the %dpx grid' % (m.group(1), m.group(2), BASE), grid_fix()))
    for m in CSS_SPACING.finditer(line):
        val_start = m.start(2)
        for pm in PX.finditer(m.group(2)):
            n = num(pm.group(1))
            if n != 0 and n % BASE != 0:
                out.append((val_start + pm.start() + 1, "%s value %spx is off the %dpx grid" % (m.group(1), n, BASE), grid_fix()))
    # Mobile: unitless RN values, Compose `.dp`, SwiftUI .padding().
    for rx in (JS_SPACE, JS_GAP, COMPOSE_SPACE):
        for m in rx.finditer(line):
            n = num(m.group(2))
            if n != 0 and n % BASE != 0:
                out.append((m.start() + 1, "%s value %s is off the %dpx grid" % (m.group(1), n, BASE), grid_fix()))
    for m in SWIFT_SPACE.finditer(line):
        n = num(m.group(1))
        if n != 0 and n % BASE != 0:
            out.append((m.start() + 1, "padding value %s is off the %dpx grid" % (n, BASE), grid_fix()))
    for m in FLUTTER_SPACE.finditer(line):
        args_at = m.start(1)
        for nm in NUMLIT.finditer(m.group(1)):
            n = num(nm.group(1))
            if n != 0 and n % BASE != 0:
                out.append((args_at + nm.start() + 1, "EdgeInsets value %s is off the %dpx grid" % (n, BASE), grid_fix()))
    return out


def rule_radius(line):
    out = []
    for m in ARB_RADIUS.finditer(line):
        n = num(m.group(1))
        if not allowed_radius(n):
            out.append((m.start() + 1, "Border radius %spx is not a token" % n, radius_fix()))
    for m in CSS_RADIUS.finditer(line):
        val_start = m.start(1)
        for pm in PX.finditer(m.group(1)):
            n = num(pm.group(1))
            if not allowed_radius(n):
                out.append((val_start + pm.start() + 1, "border-radius %spx is not a token" % n, radius_fix()))
    for rx in (JS_RADIUS, COMPOSE_RADIUS, SWIFT_RADIUS, FLUTTER_RADIUS):
        for m in rx.finditer(line):
            n = num(m.group(1))
            if not allowed_radius(n):
                out.append((m.start() + 1, "Border radius %s is not a token" % n, radius_fix()))
    return out


def rule_font(line):
    out = []
    for m in ARB_FONT.finditer(line):
        v = m.group(1).strip("'\"")
        if not is_brand_font(v):
            out.append((m.start() + 1, 'Custom font "%s"' % v, font_fix()))
    for m in CSS_FONTFAMILY.finditer(line):
        if not is_brand_font(m.group(1)):
            out.append((m.start() + 1, 'font-family "%s" is not the brand typeface' % m.group(1).strip(), font_fix()))
    for m in WEBFONT_IMPORT.finditer(line):
        fam = unquote(m.group(1)).replace("+", " ").split(":")[0].strip()
        if not is_brand_font(fam):
            out.append((m.start() + 1, 'Imports a non-brand webfont "%s"' % fam, font_fix()))
    for m in WEBFONT_LINK.finditer(line):
        fam = unquote(m.group(1)).replace("+", " ").split(":")[0].strip()
        if not is_brand_font(fam):
            out.append((m.start() + 1, '<link> loads a non-brand webfont "%s"' % fam, font_fix()))
    return out


def rule_focus(line):
    m = FOCUS.search(line)
    if not m or FOCUS_OK.search(line):
        return []
    return [(m.start() + 1, "Focus outline removed with no visible replacement",
             "Provide a visible focus indicator (e.g. focus-visible ring / box-shadow). Never leave focus invisible (WCAG 2.4.7).")]


RULES = [
    ("no-hardcoded-color", "error", rule_color),
    ("off-scale-type", "error", rule_type),
    ("off-grid-spacing", "warning", rule_spacing),
    ("off-token-radius", "warning", rule_radius),
    ("off-brand-font", "error", rule_font),
    ("no-removed-focus", "warning", rule_focus),
]

# ============================================================================
# Engine
# ============================================================================

BLOCK_COMMENT = re.compile(r"/\*.*?\*/")
LINE_COMMENT = re.compile(r"(^|[^:])//")
SUPPRESS = re.compile(r"sce-allow(?::?\s*([a-z0-9,\-\s]+))?", re.I)


def strip_comments(line):
    s = BLOCK_COMMENT.sub("", line)
    m = LINE_COMMENT.search(s)
    if m:
        idx = s.find("//", 0 if m.start() == 0 else m.start() + 1)
        s = s[:idx]
    return s


def get_suppressions(raw):
    m = SUPPRESS.search(raw)
    if not m:
        return None
    if not m.group(1) or not m.group(1).strip():
        return "ALL"
    return set(p.strip() for p in m.group(1).split(",") if p.strip())


def check_file(path):
    findings = []
    try:
        with open(path, encoding="utf-8", errors="replace") as f:
            lines = f.read().split("\n")
    except Exception:
        return findings
    for idx, raw in enumerate(lines):
        allow = get_suppressions(raw)
        if allow == "ALL":
            continue
        line = strip_comments(raw)
        for rule_id, severity, fn in RULES:
            if allow and rule_id in allow:
                continue
            for col, message, fix in fn(line):
                findings.append({"file": path, "line": idx + 1, "col": col, "severity": severity, "ruleId": rule_id, "message": message, "fix": fix})
    return findings


# ============================================================================
# File discovery
# ============================================================================

# Note: .svg/.xml are excluded by default (icons/logos legitimately bake in
# brand colors). Opt in with `--ext svg` if you want to lint them.
DEFAULT_EXTS = [
    "css", "scss", "sass", "less", "html", "htm",
    "tsx", "jsx", "ts", "js", "mjs", "cjs", "vue", "svelte", "astro",
    "php", "py", "rb", "erb", "ejs", "hbs", "handlebars", "mustache", "twig", "jinja", "jinja2", "j2", "blade",
    "dart", "swift", "kt", "kts",  # mobile: Flutter, SwiftUI/UIKit, Jetpack Compose (React Native uses ts/tsx/js/jsx)
]
IGNORE_DIRS = {"node_modules", ".git", "dist", "build", ".next", "out", "coverage", ".turbo", ".cache", "vendor", "__pycache__", ".venv", "venv"}
IGNORE_FILES = {
    "tokens.css", "tokens.json", "tailwind.preset.js", "tailwind.preset.cjs",
    "tokens.ts", "tokens.dart", "Tokens.swift", "Tokens.kt",  # generated mobile token files
    "sce_theme.py",  # bundled Streamlit theme module — defines the tokens (hex by design)
}


def ignored(path):
    return os.path.basename(path) in IGNORE_FILES or "sce-design-ui" in path or "use-sce-ui-streamlit" in path


def walk(root, exts, acc):
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in IGNORE_DIRS and not d.startswith(".")]
        for name in filenames:
            if any(name.endswith("." + x) for x in exts):
                full = os.path.join(dirpath, name)
                if not ignored(full):
                    acc.append(full)


def glob_to_regex(pattern):
    out = "^"
    i = 0
    while i < len(pattern):
        ch = pattern[i]
        if ch == "*":
            if i + 1 < len(pattern) and pattern[i + 1] == "*":
                i += 1
                if i + 1 < len(pattern) and pattern[i + 1] == "/":
                    i += 1
                out += "(?:.*/)?"
            else:
                out += "[^/]*"
        elif ch == "?":
            out += "[^/]"
        elif ch in ".+^${}()|[]\\":
            out += "\\" + ch
        else:
            out += ch
        i += 1
    return re.compile(out + "$")


def expand_glob(pattern, exts):
    base = re.split(r"[*?]", pattern)[0]
    root = os.path.dirname(base) or "." if os.sep in base or "/" in base else "."
    rx = glob_to_regex(pattern)
    acc = []
    walk(root, exts, acc)
    return [f for f in acc if rx.match(f) or rx.match("./" + f)]


def resolve_inputs(inputs, exts):
    files = set()
    for inp in inputs:
        if "*" in inp or "?" in inp:
            files.update(expand_glob(inp, exts))
        elif os.path.isdir(inp):
            acc = []
            walk(inp, exts, acc)
            files.update(acc)
        elif os.path.isfile(inp):
            if not ignored(inp):
                files.add(inp)
        else:
            sys.stderr.write("warning: path not found: %s\n" % inp)
    return sorted(files)


# ============================================================================
# CLI
# ============================================================================

HELP = """SCE Design System 1.7 - Conformance Checker (stack-agnostic)

Usage: python3 check_sce_conformance.py [paths...] [options]

Options:
  --strict            Fail on warnings as well as errors
  --json              Output findings as JSON
  --quiet             Print only the summary line
  --max-warnings N    Fail if warnings exceed N
  --ext a,b,c         Extensions to scan (default: css,html,jsx,tsx,vue,py,...)
  -h, --help          Show this help

Suppress a line with a comment containing: sce-allow <ruleId>"""


def parse_args(argv):
    opts = {"strict": False, "json": False, "quiet": False, "max_warnings": float("inf"), "exts": DEFAULT_EXTS, "paths": [], "help": False}
    i = 0
    while i < len(argv):
        a = argv[i]
        if a == "--strict":
            opts["strict"] = True
        elif a == "--json":
            opts["json"] = True
        elif a == "--quiet":
            opts["quiet"] = True
        elif a == "--max-warnings":
            i += 1
            opts["max_warnings"] = float(argv[i])
        elif a == "--ext":
            i += 1
            opts["exts"] = [s.strip().lstrip(".") for s in argv[i].split(",")]
        elif a in ("--help", "-h"):
            opts["help"] = True
        elif a.startswith("--"):
            sys.stderr.write("unknown option: %s\n" % a)
            sys.exit(2)
        else:
            opts["paths"].append(a)
        i += 1
    return opts


def main():
    opts = parse_args(sys.argv[1:])
    if opts["help"]:
        print(HELP)
        return 0
    use_color = sys.stdout.isatty() and not os.environ.get("NO_COLOR")

    def c(code, s):
        return "\x1b[%sm%s\x1b[0m" % (code, s) if use_color else s

    inputs = opts["paths"] or ["."]
    files = resolve_inputs(inputs, opts["exts"])
    findings = []
    for f in files:
        findings.extend(check_file(f))
    errors = [f for f in findings if f["severity"] == "error"]
    warnings = [f for f in findings if f["severity"] == "warning"]

    if opts["json"]:
        print(json.dumps({"scanned": len(files), "errors": len(errors), "warnings": len(warnings), "findings": findings}, indent=2))
    elif not opts["quiet"]:
        by_file = {}
        for f in findings:
            by_file.setdefault(f["file"], []).append(f)
        print("\n%s %s" % (c("1", "SCE conformance check"), c("2", "- %d file%s scanned" % (len(files), "" if len(files) == 1 else "s"))))
        for path, items in by_file.items():
            print("\n%s" % c("1", path))
            for f in sorted(items, key=lambda x: (x["line"], x["col"])):
                loc = c("2", ("%d:%d" % (f["line"], f["col"])).ljust(7))
                sev = c("31", "error  ") if f["severity"] == "error" else c("33", "warning")
                print("  %s %s %s %s" % (loc, sev, c("2", f["ruleId"].ljust(20)), f["message"]))
                print("  %s %s %s" % (" " * 7, " " * 8, c("2", "-> " + f["fix"])))

    fail = bool(errors) or (opts["strict"] and bool(warnings)) or len(warnings) > opts["max_warnings"]
    if not opts["json"]:
        parts = []
        if errors:
            parts.append(c("31", "%d error%s" % (len(errors), "" if len(errors) == 1 else "s")))
        if warnings:
            parts.append(c("33", "%d warning%s" % (len(warnings), "" if len(warnings) == 1 else "s")))
        if not findings:
            print("\n%s No conformance issues - matches SCE Design System 1.7.\n" % c("32", "OK"))
        else:
            print("\n%s %s" % (c("31", "FAIL") if fail else c("33", "WARN"), ", ".join(parts)))
            if errors:
                print(c("2", "Errors must be fixed to match the SCE design system."))
            print("")
    return 1 if fail else 0


if __name__ == "__main__":
    sys.exit(main())
