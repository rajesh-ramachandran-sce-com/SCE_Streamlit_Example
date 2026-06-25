#!/usr/bin/env node
/**
 * SCE Design System 1.7 — Conformance Checker (guardrail)
 * ----------------------------------------------------------------------------
 * Stack-agnostic. Flags design-token violations in ANY source that carries
 * style: CSS/SCSS/LESS, HTML, JSX/TSX, Vue, Svelte, Astro, PHP, Python,
 * Ruby/ERB, and template languages (Jinja, Handlebars, Twig, Blade, …).
 *
 * Self-contained: reads the bundled token set at ../reference/tokens.json.
 * Zero dependencies — needs only Node 18+. A matching Python port lives at
 * scripts/check_sce_conformance.py for environments without Node.
 *
 * Usage:
 *   node check-sce-conformance.mjs [paths...] [options]
 *
 * Paths may be files, directories (walked), or globs ("src/**\/*.css").
 * Defaults to the current directory.
 *
 * Options:
 *   --strict           Exit non-zero on warnings too (not just errors).
 *   --json             Emit findings as JSON.
 *   --quiet            Print only the summary line.
 *   --max-warnings <n> Fail if warnings exceed n (default: Infinity).
 *   --ext <list>       Comma-separated extensions to scan (overrides defaults).
 *
 * Escape hatch: add a comment containing `sce-allow` to the offending line
 * (a CSS block comment, // comment, or HTML comment all work). `sce-allow`
 * alone suppresses every rule on that line; `sce-allow rule-a,rule-b` only those.
 *
 * Exit codes: 0 = clean (within thresholds), 1 = violations, 2 = bad invocation.
 */

import fs from "node:fs"
import path from "node:path"
import { fileURLToPath } from "node:url"

// ============================================================================
// Token set (self-contained — bundled with the skill)
// ============================================================================

const FALLBACK = {
  fontFamilyName: "Open Sans",
  typeScalePx: [12, 14, 16, 18, 20, 24, 32, 40],
  spacingBasePx: 4,
  radiusPx: [4, 8, 16, 32],
  hexToToken: {},
}

function loadTokens() {
  try {
    const p = fileURLToPath(new URL("../reference/tokens.json", import.meta.url))
    return { ...FALLBACK, ...JSON.parse(fs.readFileSync(p, "utf8")) }
  } catch {
    return FALLBACK
  }
}

const T = loadTokens()
const TYPE = new Set(T.typeScalePx)
const RADIUS = new Set(T.radiusPx)
const BASE = T.spacingBasePx || 4
const FONT = T.fontFamilyName || "Open Sans"
const HEX2TOKEN = T.hexToToken || {}

// Suggest the token whose value equals a literal hex (shorthand expanded).
// Stack-neutral: names the web variable and the mobile token shape.
function suggestForHex(hex) {
  let h = hex.toLowerCase()
  if (/^#[0-9a-f]{3}$/.test(h)) h = "#" + [...h.slice(1)].map((c) => c + c).join("")
  const tok = HEX2TOKEN[h]
  return tok
    ? `Use the token for this color: ${tok.split(" / ")[0]} (var(--sce-…) / SceColor.* / SceColors.*)`
    : "Use a design token (var(--sce-…) / SceColor.* / SceColors.*) — never a raw color"
}

// Normalize a Flutter/Compose `0xAARRGGBB` or `0xRRGGBB` literal to `#rrggbb`.
function hexFromColorLiteral(digits) {
  const d = digits.length === 8 ? digits.slice(2) : digits.padStart(6, "0").slice(-6)
  return "#" + d.toLowerCase()
}

// ============================================================================
// Rules — each scans one comment-stripped line → [{ col, message, fix }]
// ============================================================================

const HEX = /#[0-9a-fA-F]{3,8}\b/g
const RAW_FN = /\b(rgba?|hsla?)\(\s*-?[0-9.]/g // rgb(255,..) but not hsl(var(--x))
const HALF_STEP =
  /(?:^|[\s"'`(])-?(p|px|py|pt|pb|pl|pr|m|mx|my|mt|mb|ml|mr|gap|gap-x|gap-y|space-x|space-y)-(0\.5|1\.5|2\.5|3\.5)\b/g
// Tailwind / utility arbitrary values
const ARB_TYPE = /\b(?:text|leading)-\[(-?[\d.]+)px\]/g
const ARB_SPACE =
  /\b(p[xytblr]?|m[xytblr]?|gap(?:-[xy])?|space-[xy]|inset|top|left|right|bottom)-\[(-?[\d.]+)px\]/g
const ARB_RADIUS = /\brounded(?:-[a-z]+)?-\[(-?[\d.]+)px\]/g
const ARB_FONT = /\bfont-\[['"]?([^\]'"]+)/g
// CSS declarations
const CSS_FONTSIZE = /font-size\s*:\s*([\d.]+)px/gi
const CSS_SPACING = /\b(margin|padding|gap|row-gap|column-gap|inset)(?:-[a-z]+)?\s*:\s*([^;{}]+)/gi
const CSS_RADIUS = /border-radius\s*:\s*([^;{}]+)/gi
const CSS_FONTFAMILY = /font-family\s*:\s*([^;{}]+)/gi
// Webfont loaded via CSS @import or an HTML <link> to a font service — capture
// the requested family so a non-brand typeface can't slip in this way.
const WEBFONT_IMPORT =
  /@import\s+(?:url\(\s*)?["']?[^"')]*(?:fonts\.googleapis\.com|fonts\.bunny\.net|use\.typekit|fontshare\.com)[^"')]*[?&]family=([^&"')]+)/gi
const WEBFONT_LINK =
  /<link\b[^>]*href=["'][^"']*(?:fonts\.googleapis\.com|fonts\.bunny\.net|use\.typekit|fontshare\.com)[^"']*[?&]family=([^&"'>]+)/gi
const PX = /(-?[\d.]+)px/g

// --- Mobile (native / cross-platform) -------------------------------------
// Color literals that bake in a raw color outside web CSS.
const FLUTTER_COLOR = /\bColor\(\s*0x([0-9a-fA-F]{6,8})\b/g // Flutter & Jetpack Compose
const SWIFT_RGB_COLOR = /\b(?:UI)?Color\(\s*(?:\.\w+\s*,\s*)?red:\s*[\d.]/g // SwiftUI / UIKit literal channels
// Type (unitless RN numbers, Compose `.sp`, SwiftUI .system(size:)).
const JS_FONTSIZE = /\bfontSize\s*:\s*['"]?(\d+(?:\.\d+)?)(?![\d.a-z%])/g
const SP_TYPE = /\bfontSize\s*=\s*(\d+(?:\.\d+)?)\.sp\b/g
const SWIFT_FONTSIZE = /\.system\(\s*size:\s*(\d+(?:\.\d+)?)/g
// Spacing (unitless RN numbers, Compose `.dp` in padding, SwiftUI .padding()).
const JS_SPACE =
  /\b(padding|margin)(?:Top|Bottom|Left|Right|Horizontal|Vertical|Start|End)?\s*:\s*['"]?(\d+(?:\.\d+)?)(?![\d.a-z%])/g
const JS_GAP = /\b(gap|rowGap|columnGap)\s*:\s*['"]?(\d+(?:\.\d+)?)(?![\d.a-z%])/g
const COMPOSE_SPACE =
  /\b(padding|PaddingValues|spacedBy)\s*\(\s*(?:[a-zA-Z]+\s*=\s*)?(\d+(?:\.\d+)?)\.dp/g
const SWIFT_SPACE = /\.padding\(\s*(?:\.[a-zA-Z]+\s*,\s*)?(\d+(?:\.\d+)?)\s*\)/g
const FLUTTER_SPACE = /\bEdgeInsets\.\w+\(([^)]*)\)/g // Flutter — scan every number in the args
const NUMLIT = /(\d+(?:\.\d+)?)/g
// Radius (unitless RN numbers, Compose RoundedCornerShape, SwiftUI cornerRadius, Flutter circular).
const JS_RADIUS = /\bborder[A-Za-z]*Radius\s*:\s*['"]?(\d+(?:\.\d+)?)(?![\d.a-z%])/g
const COMPOSE_RADIUS = /\bRoundedCornerShape\(\s*(\d+(?:\.\d+)?)\.dp/g
const SWIFT_RADIUS = /\bcornerRadius\s*[(:]\s*(\d+(?:\.\d+)?)/g
const FLUTTER_RADIUS = /\b(?:BorderRadius|Radius)\.circular\(\s*(\d+(?:\.\d+)?)/g

function pxList(value) {
  const out = []
  let m
  PX.lastIndex = 0
  while ((m = PX.exec(value))) out.push({ n: parseFloat(m[1]), at: m.index })
  return out
}

const rules = [
  {
    id: "no-hardcoded-color",
    severity: "error",
    scan(line) {
      const out = []
      let m
      HEX.lastIndex = 0
      while ((m = HEX.exec(line))) {
        out.push({
          col: m.index + 1,
          message: `Hardcoded color "${m[0]}"`,
          fix: suggestForHex(m[0]),
        })
      }
      RAW_FN.lastIndex = 0
      while ((m = RAW_FN.exec(line))) {
        out.push({
          col: m.index + 1,
          message: `Hardcoded ${m[1]}() color`,
          fix: "Use a design token from tokens.css (e.g. var(--sce-...)) or hsl(var(--token)); not literal channels",
        })
      }
      FLUTTER_COLOR.lastIndex = 0
      while ((m = FLUTTER_COLOR.exec(line))) {
        out.push({
          col: m.index + 1,
          message: `Hardcoded Color(0x${m[1]})`,
          fix: suggestForHex(hexFromColorLiteral(m[1])),
        })
      }
      SWIFT_RGB_COLOR.lastIndex = 0
      while ((m = SWIFT_RGB_COLOR.exec(line))) {
        out.push({
          col: m.index + 1,
          message: "Hardcoded Color(red:green:blue:) channels",
          fix: "Use a token (SceColor.* from Tokens.swift) — never literal RGB channels",
        })
      }
      return out
    },
  },
  {
    id: "off-scale-type",
    severity: "error",
    scan(line) {
      const out = []
      let m
      ARB_TYPE.lastIndex = 0
      while ((m = ARB_TYPE.exec(line))) {
        const n = parseFloat(m[1])
        if (!TYPE.has(n))
          out.push({
            col: m.index + 1,
            message: `Font size ${n}px is off the type scale`,
            fix: typeFix(),
          })
      }
      CSS_FONTSIZE.lastIndex = 0
      while ((m = CSS_FONTSIZE.exec(line))) {
        const n = parseFloat(m[1])
        if (!TYPE.has(n))
          out.push({
            col: m.index + 1,
            message: `font-size: ${n}px is off the type scale`,
            fix: typeFix(),
          })
      }
      for (const re of [JS_FONTSIZE, SP_TYPE, SWIFT_FONTSIZE]) {
        re.lastIndex = 0
        while ((m = re.exec(line))) {
          const n = parseFloat(m[1])
          if (!TYPE.has(n))
            out.push({
              col: m.index + 1,
              message: `Font size ${n} is off the type scale`,
              fix: typeFix(),
            })
        }
      }
      return out
    },
  },
  {
    id: "off-grid-spacing",
    severity: "warning",
    scan(line) {
      const out = []
      let m
      HALF_STEP.lastIndex = 0
      while ((m = HALF_STEP.exec(line))) {
        out.push({
          col: m.index + 1,
          message: `"${m[1]}-${m[2]}" is off the ${BASE}px grid (resolves to ${{ 0.5: 2, 1.5: 6, 2.5: 10, 3.5: 14 }[m[2]]}px)`,
          fix: gridFix(),
        })
      }
      ARB_SPACE.lastIndex = 0
      while ((m = ARB_SPACE.exec(line))) {
        const n = parseFloat(m[2])
        if (n % BASE !== 0)
          out.push({
            col: m.index + 1,
            message: `"${m[1]}-[${m[2]}px]" is off the ${BASE}px grid`,
            fix: gridFix(),
          })
      }
      CSS_SPACING.lastIndex = 0
      while ((m = CSS_SPACING.exec(line))) {
        const valStart = m.index + m[0].length - m[2].length
        for (const { n, at } of pxList(m[2])) {
          if (n !== 0 && n % BASE !== 0)
            out.push({
              col: valStart + at + 1,
              message: `${m[1]} value ${n}px is off the ${BASE}px grid`,
              fix: gridFix(),
            })
        }
      }
      // Mobile: unitless RN values, Compose `.dp`, SwiftUI .padding().
      for (const re of [JS_SPACE, JS_GAP, COMPOSE_SPACE]) {
        re.lastIndex = 0
        while ((m = re.exec(line))) {
          const n = parseFloat(m[2])
          if (n !== 0 && n % BASE !== 0)
            out.push({
              col: m.index + 1,
              message: `${m[1]} value ${n} is off the ${BASE}px grid`,
              fix: gridFix(),
            })
        }
      }
      SWIFT_SPACE.lastIndex = 0
      while ((m = SWIFT_SPACE.exec(line))) {
        const n = parseFloat(m[1])
        if (n !== 0 && n % BASE !== 0)
          out.push({
            col: m.index + 1,
            message: `padding value ${n} is off the ${BASE}px grid`,
            fix: gridFix(),
          })
      }
      FLUTTER_SPACE.lastIndex = 0
      while ((m = FLUTTER_SPACE.exec(line))) {
        const argsAt = m.index + m[0].indexOf(m[1])
        NUMLIT.lastIndex = 0
        let nm
        while ((nm = NUMLIT.exec(m[1]))) {
          const n = parseFloat(nm[1])
          if (n !== 0 && n % BASE !== 0)
            out.push({
              col: argsAt + nm.index + 1,
              message: `EdgeInsets value ${n} is off the ${BASE}px grid`,
              fix: gridFix(),
            })
        }
      }
      return out
    },
  },
  {
    id: "off-token-radius",
    severity: "warning",
    scan(line) {
      const out = []
      let m
      ARB_RADIUS.lastIndex = 0
      while ((m = ARB_RADIUS.exec(line))) {
        const n = parseFloat(m[1])
        if (!allowedRadius(n))
          out.push({
            col: m.index + 1,
            message: `Border radius ${n}px is not a token`,
            fix: radiusFix(),
          })
      }
      CSS_RADIUS.lastIndex = 0
      while ((m = CSS_RADIUS.exec(line))) {
        const valStart = m.index + m[0].length - m[1].length
        for (const { n, at } of pxList(m[1])) {
          if (!allowedRadius(n))
            out.push({
              col: valStart + at + 1,
              message: `border-radius ${n}px is not a token`,
              fix: radiusFix(),
            })
        }
      }
      for (const re of [JS_RADIUS, COMPOSE_RADIUS, SWIFT_RADIUS, FLUTTER_RADIUS]) {
        re.lastIndex = 0
        while ((m = re.exec(line))) {
          const n = parseFloat(m[1])
          if (!allowedRadius(n))
            out.push({
              col: m.index + 1,
              message: `Border radius ${n} is not a token`,
              fix: radiusFix(),
            })
        }
      }
      return out
    },
  },
  {
    id: "off-brand-font",
    severity: "error",
    scan(line) {
      const out = []
      let m
      ARB_FONT.lastIndex = 0
      while ((m = ARB_FONT.exec(line))) {
        if (!isBrandFont(m[1]))
          out.push({ col: m.index + 1, message: `Custom font "${m[1]}"`, fix: fontFix() })
      }
      CSS_FONTFAMILY.lastIndex = 0
      while ((m = CSS_FONTFAMILY.exec(line))) {
        if (!isBrandFont(m[1]))
          out.push({
            col: m.index + 1,
            message: `font-family "${m[1].trim()}" is not the brand typeface`,
            fix: fontFix(),
          })
      }
      WEBFONT_IMPORT.lastIndex = 0
      while ((m = WEBFONT_IMPORT.exec(line))) {
        const fam = decodeURIComponent(m[1]).replace(/\+/g, " ").split(":")[0].trim()
        if (!isBrandFont(fam))
          out.push({
            col: m.index + 1,
            message: `Imports a non-brand webfont "${fam}"`,
            fix: fontFix(),
          })
      }
      WEBFONT_LINK.lastIndex = 0
      while ((m = WEBFONT_LINK.exec(line))) {
        const fam = decodeURIComponent(m[1]).replace(/\+/g, " ").split(":")[0].trim()
        if (!isBrandFont(fam))
          out.push({
            col: m.index + 1,
            message: `<link> loads a non-brand webfont "${fam}"`,
            fix: fontFix(),
          })
      }
      return out
    },
  },
  {
    id: "no-removed-focus",
    severity: "warning",
    scan(line) {
      const m = /\boutline-none\b|outline\s*:\s*(?:none|0)\b|outline-style\s*:\s*none/.exec(line)
      if (!m) return []
      if (/:focus|focus-visible|focus:|box-shadow|\bring\b|outline-offset/.test(line)) return []
      return [
        {
          col: m.index + 1,
          message: "Focus outline removed with no visible replacement",
          fix: "Provide a visible focus indicator (e.g. focus-visible ring / box-shadow). Never leave focus invisible (WCAG 2.4.7).",
        },
      ]
    },
  },
]

const typeFix = () =>
  `Use a type-scale size: ${T.typeScalePx.join(", ")} (var(--sce-font-size-*) / text-* / SceFontSize.*)`
const gridFix = () => `Snap to the ${BASE}px grid (var(--sce-spacing-*) / p-sce-* / SceSpacing.*)`
const radiusFix = () =>
  `Use a radius token: ${T.radiusPx.join(", ")} (var(--sce-radius-*) / rounded-sce-* / SceRadius.*)`
const fontFix = () =>
  `Use the brand typeface ${FONT} (var(--sce-font-sans) / font-sans). Don't override or import another family unless the user explicitly asks; then suppress with "sce-allow off-brand-font".`
const allowedRadius = (n) => n === 0 || n >= 9999 || RADIUS.has(n)
const isBrandFont = (v) =>
  v.toLowerCase().includes(FONT.toLowerCase()) ||
  v.includes("var(") ||
  /inherit|initial|unset/.test(v)

// ============================================================================
// Engine
// ============================================================================

function stripComments(line) {
  let s = line.replace(/\/\*.*?\*\//g, "")
  const i = s.search(/(^|[^:])\/\//) // keep // in URLs (http://)
  if (i !== -1) s = s.slice(0, s.indexOf("//", i === 0 ? 0 : i + 1))
  return s
}

function suppressions(rawLine) {
  const m = /sce-allow(?::?\s*([a-z0-9,\-\s]+))?/i.exec(rawLine)
  if (!m) return null
  if (!m[1] || !m[1].trim()) return "ALL"
  return new Set(
    m[1]
      .split(",")
      .map((s) => s.trim())
      .filter(Boolean)
  )
}

function checkFile(file) {
  const findings = []
  let src
  try {
    src = fs.readFileSync(file, "utf8")
  } catch {
    return findings
  }
  src.split(/\r?\n/).forEach((raw, idx) => {
    const allow = suppressions(raw)
    if (allow === "ALL") return
    const line = stripComments(raw)
    for (const rule of rules) {
      if (allow && allow.has(rule.id)) continue
      for (const hit of rule.scan(line)) {
        findings.push({
          file,
          line: idx + 1,
          col: hit.col,
          severity: rule.severity,
          ruleId: rule.id,
          message: hit.message,
          fix: hit.fix,
        })
      }
    }
  })
  return findings
}

// ============================================================================
// File discovery
// ============================================================================

// Note: .svg/.xml are excluded by default (icons/logos legitimately bake in
// brand colors). Opt in with `--ext svg` if you want to lint them.
const DEFAULT_EXTS = [
  "css",
  "scss",
  "sass",
  "less",
  "html",
  "htm",
  "tsx",
  "jsx",
  "ts",
  "js",
  "mjs",
  "cjs",
  "vue",
  "svelte",
  "astro",
  "php",
  "py",
  "rb",
  "erb",
  "ejs",
  "hbs",
  "handlebars",
  "mustache",
  "twig",
  "jinja",
  "jinja2",
  "j2",
  "blade",
  "dart",
  "swift",
  "kt",
  "kts", // mobile: Flutter, SwiftUI/UIKit, Jetpack Compose (React Native uses ts/tsx/js/jsx)
]
const IGNORE_DIRS = new Set([
  "node_modules",
  ".git",
  "dist",
  "build",
  ".next",
  "out",
  "coverage",
  ".turbo",
  ".cache",
  "vendor",
  "__pycache__",
  ".venv",
  "venv",
])
// Don't lint the token source files themselves (they legitimately hold literals).
const IGNORE_FILES = new Set([
  "tokens.css",
  "tokens.json",
  "tailwind.preset.js",
  "tailwind.preset.cjs",
  "tokens.ts",
  "tokens.dart",
  "Tokens.swift",
  "Tokens.kt", // generated mobile token files
])
const ignored = (file) => IGNORE_FILES.has(path.basename(file)) || file.includes("sce-design-ui")

function walk(dir, exts, acc) {
  let entries
  try {
    entries = fs.readdirSync(dir, { withFileTypes: true })
  } catch {
    return
  }
  for (const e of entries) {
    if (e.name.startsWith(".") && e.isDirectory()) continue
    if (e.isDirectory()) {
      if (!IGNORE_DIRS.has(e.name)) walk(path.join(dir, e.name), exts, acc)
    } else if (exts.some((x) => e.name.endsWith("." + x)) && !ignored(path.join(dir, e.name))) {
      acc.push(path.join(dir, e.name))
    }
  }
}

function globToRegExp(pattern) {
  let out = "^"
  for (let i = 0; i < pattern.length; i++) {
    const ch = pattern[i]
    if (ch === "*") {
      if (pattern[i + 1] === "*") {
        i++
        if (pattern[i + 1] === "/") i++
        out += "(?:.*/)?"
      } else out += "[^/]*"
    } else if (ch === "?") out += "[^/]"
    else if (".+^${}()|[]\\".includes(ch)) out += "\\" + ch
    else out += ch
  }
  return new RegExp(out + "$")
}

function expandGlob(pattern, exts) {
  const base = pattern.split(/[*?]/)[0]
  const root = base.includes(path.sep) ? base.slice(0, base.lastIndexOf(path.sep)) || "." : "."
  const rx = globToRegExp(pattern)
  const all = []
  walk(root, exts, all)
  return all.filter((f) => rx.test(f) || rx.test("./" + f))
}

function resolveInputs(inputs, exts) {
  const files = new Set()
  for (const input of inputs) {
    if (/[*?]/.test(input)) {
      expandGlob(input, exts).forEach((f) => files.add(f))
      continue
    }
    let stat
    try {
      stat = fs.statSync(input)
    } catch {
      process.stderr.write(`warning: path not found: ${input}\n`)
      continue
    }
    if (stat.isDirectory()) {
      const acc = []
      walk(input, exts, acc)
      acc.forEach((f) => files.add(f))
    } else if (!ignored(input)) {
      files.add(input)
    }
  }
  return [...files].sort()
}

// ============================================================================
// CLI
// ============================================================================

function parseArgs(argv) {
  const opts = {
    strict: false,
    json: false,
    quiet: false,
    maxWarnings: Infinity,
    exts: DEFAULT_EXTS,
    paths: [],
  }
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i]
    if (a === "--strict") opts.strict = true
    else if (a === "--json") opts.json = true
    else if (a === "--quiet") opts.quiet = true
    else if (a === "--max-warnings") opts.maxWarnings = Number(argv[++i])
    else if (a === "--ext") opts.exts = argv[++i].split(",").map((s) => s.trim().replace(/^\./, ""))
    else if (a === "--help" || a === "-h") opts.help = true
    else if (a.startsWith("--")) {
      process.stderr.write(`unknown option: ${a}\n`)
      process.exit(2)
    } else opts.paths.push(a)
  }
  return opts
}

const HELP = `SCE Design System 1.7 — Conformance Checker (stack-agnostic)

Usage: node check-sce-conformance.mjs [paths...] [options]

Options:
  --strict            Fail on warnings as well as errors
  --json              Output findings as JSON
  --quiet             Print only the summary line
  --max-warnings <n>  Fail if warnings exceed n
  --ext <list>        Extensions to scan (default: css,html,jsx,tsx,vue,py,...)
  -h, --help          Show this help

Suppress a line with a comment containing: sce-allow <ruleId>`

const COLOR = process.stdout.isTTY && !process.env.NO_COLOR
const c = (code, s) => (COLOR ? `\x1b[${code}m${s}\x1b[0m` : s)
const dim = (s) => c("2", s)
const bold = (s) => c("1", s)

function main() {
  const opts = parseArgs(process.argv.slice(2))
  if (opts.help) {
    process.stdout.write(HELP + "\n")
    return 0
  }
  const inputs = opts.paths.length ? opts.paths : ["."]
  const files = resolveInputs(inputs, opts.exts)
  const findings = files.flatMap(checkFile)
  const errors = findings.filter((f) => f.severity === "error")
  const warnings = findings.filter((f) => f.severity === "warning")

  if (opts.json) {
    process.stdout.write(
      JSON.stringify(
        { scanned: files.length, errors: errors.length, warnings: warnings.length, findings },
        null,
        2
      ) + "\n"
    )
  } else if (!opts.quiet) {
    const byFile = new Map()
    for (const f of findings) {
      if (!byFile.has(f.file)) byFile.set(f.file, [])
      byFile.get(f.file).push(f)
    }
    process.stdout.write(
      `\n${bold("SCE conformance check")} ${dim(`— ${files.length} file${files.length === 1 ? "" : "s"} scanned`)}\n`
    )
    for (const [file, items] of byFile) {
      process.stdout.write(`\n${bold(file)}\n`)
      for (const f of items.sort((a, b) => a.line - b.line || a.col - b.col)) {
        const loc = dim(`${f.line}:${f.col}`.padEnd(7))
        const sev = f.severity === "error" ? c("31", "error  ") : c("33", "warning")
        process.stdout.write(`  ${loc} ${sev} ${dim(f.ruleId.padEnd(20))} ${f.message}\n`)
        process.stdout.write(`  ${" ".repeat(7)} ${" ".repeat(8)} ${dim("-> " + f.fix)}\n`)
      }
    }
  }

  const fail =
    errors.length > 0 || (opts.strict && warnings.length > 0) || warnings.length > opts.maxWarnings
  if (!opts.json) {
    const parts = []
    if (errors.length)
      parts.push(c("31", `${errors.length} error${errors.length === 1 ? "" : "s"}`))
    if (warnings.length)
      parts.push(c("33", `${warnings.length} warning${warnings.length === 1 ? "" : "s"}`))
    if (!findings.length)
      process.stdout.write(
        `\n${c("32", "OK")} No conformance issues — matches SCE Design System 1.7.\n\n`
      )
    else {
      process.stdout.write(`\n${fail ? c("31", "FAIL") : c("33", "WARN")} ${parts.join(", ")}\n`)
      if (errors.length)
        process.stdout.write(dim("Errors must be fixed to match the SCE design system.\n"))
      process.stdout.write("\n")
    }
  }
  return fail ? 1 : 0
}

process.exit(main())
