"""
SCE Design System 1.7 — Streamlit theme & components (self-contained).
============================================================================
Drop this single file into a Streamlit project. It carries every SCE design
token, injects the design system as CSS (so native Streamlit widgets adopt the
SCE look), and ships token-only component helpers (hero, metric cards, badges,
callouts, header, footer).

Quick start
-----------
    import streamlit as st
    from sce_theme import inject_sce_theme, sce_hero, sce_metric_row, sce_badge

    st.set_page_config(page_title="My SCE App", layout="wide")
    inject_sce_theme()                      # call ONCE, before anything renders
    sce_hero("Outage Center", "Real-time status across your service area")
    sce_metric_row([
        {"label": "Active Outages", "value": "6", "sub": "Across your area"},
        {"label": "Customers Affected", "value": "1,204"},
    ])

Pair this with `.streamlit/config.toml` (see assets/config.toml in the skill)
so the native theme — primary color, fonts, radius — matches too.

Design contract (the conformance checker enforces it on YOUR files):
  * Color only from tokens (the constants / CSS vars below) — never a raw #hex.
  * Spacing on the 4px grid (SPACING / var(--sce-spacing-*)).
  * Type from the scale (FONT_SIZES / var(--sce-font-size-*)).
  * Radius in {4, 8, 16, 32} (RADIUS / var(--sce-radius-*)).
  * Open Sans only — loaded here and in config.toml.

This file defines the tokens (hex by design), so the checker skips it.
"""

from __future__ import annotations

import os
import re
from html import escape

try:
    import streamlit as st
except Exception:  # allow importing tokens without Streamlit installed
    st = None

# Where the bundled brand/ and icons/ SVG folders live (next to this file).
_ASSETS_DIR = os.path.dirname(os.path.abspath(__file__))


# ===========================================================================
# Token CSS (single source of truth for the constants below + the injected CSS)
# ===========================================================================

SCE_TOKENS_CSS = """
@import url("https://fonts.googleapis.com/css2?family=Open+Sans:ital,wght@0,300..800;1,300..800&display=swap");
:root {
  --sce-font-sans: "Open Sans", system-ui, -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, sans-serif;

  --sce-edison-yellow-50: #fffaec; --sce-edison-yellow-100: #fff1c4; --sce-edison-yellow-200: #ffeaa8;
  --sce-edison-yellow-300: #fee080; --sce-edison-yellow-400: #feda67; --sce-edison-yellow-500: #fed141;
  --sce-edison-yellow-600: #e7be3b; --sce-edison-yellow-700: #b4942e; --sce-edison-yellow-800: #8c7324;
  --sce-edison-yellow-900: #6b581b; --sce-edison-yellow: #fed141;
  --sce-edison-green-50: #e6f0ed; --sce-edison-green-100: #b0d0c8; --sce-edison-green-200: #8ab9ae;
  --sce-edison-green-300: #549889; --sce-edison-green-400: #338572; --sce-edison-green-500: #00664f;
  --sce-edison-green-600: #005d48; --sce-edison-green-700: #004838; --sce-edison-green-800: #00382b;
  --sce-edison-green-900: #002b21; --sce-edison-green: #00664f;
  --sce-edison-gray-50: #f1f1f1; --sce-edison-gray-100: #d3d4d3; --sce-edison-gray-200: #bdbfbe;
  --sce-edison-gray-300: #9fa1a1; --sce-edison-gray-400: #8d8f8e; --sce-edison-gray-500: #707372;
  --sce-edison-gray-600: #666968; --sce-edison-gray-700: #505251; --sce-edison-gray-800: #3e3f3f;
  --sce-edison-gray-900: #2f3030; --sce-edison-gray: #707372;
  --sce-edison-black-50: #e7e8e9; --sce-edison-black-100: #b5b7ba; --sce-edison-black-200: #919598;
  --sce-edison-black-300: #5f646a; --sce-edison-black-400: #40464d; --sce-edison-black-500: #101820;
  --sce-edison-black-600: #0f161d; --sce-edison-black-700: #0b1117; --sce-edison-black-800: #090d12;
  --sce-edison-black-900: #070a0d; --sce-edison-black: #101820;
  --sce-edison-cool-gray-50: #f7f7f7; --sce-edison-cool-gray-100: #e7e7e7; --sce-edison-cool-gray-200: #dbdcdc;
  --sce-edison-cool-gray-300: #cbcccc; --sce-edison-cool-gray-400: #c1c2c2; --sce-edison-cool-gray-500: #b1b3b3;
  --sce-edison-cool-gray-600: #a1a3a3; --sce-edison-cool-gray-700: #7e7f7f; --sce-edison-cool-gray-800: #616262;
  --sce-edison-cool-gray-900: #4a4b4b; --sce-edison-cool-gray: #b1b3b3;
  --sce-edison-light-gray-50: #fbfbfb; --sce-edison-light-gray-100: #f2f2f2; --sce-edison-light-gray-200: #ececec;
  --sce-edison-light-gray-300: #e3e3e3; --sce-edison-light-gray-400: #dddddd; --sce-edison-light-gray-500: #d5d5d5;
  --sce-edison-light-gray-600: #c2c2c2; --sce-edison-light-gray-700: #979797; --sce-edison-light-gray-800: #757575;
  --sce-edison-light-gray-900: #595959; --sce-edison-light-gray: #d5d5d5;
  --sce-edison-heather-50: #fefefe; --sce-edison-heather-100: #fcfcfc; --sce-edison-heather-200: #fafafa;
  --sce-edison-heather-300: #f8f8f8; --sce-edison-heather-400: #f7f7f7; --sce-edison-heather-500: #f5f5f5;
  --sce-edison-heather-600: #dfdfdf; --sce-edison-heather-700: #aeaeae; --sce-edison-heather-800: #878787;
  --sce-edison-heather-900: #676767; --sce-edison-heather: #f5f5f5;
  --sce-edison-pewter-50: #eeeeef; --sce-edison-pewter-100: #cacbcc; --sce-edison-pewter-200: #b0b1b3;
  --sce-edison-pewter-300: #8c8e90; --sce-edison-pewter-400: #75787b; --sce-edison-pewter-500: #53565a;
  --sce-edison-pewter-600: #4c4e52; --sce-edison-pewter-700: #3b3d40; --sce-edison-pewter-800: #2e2f32;
  --sce-edison-pewter-900: #232426; --sce-edison-pewter: #53565a;
  --sce-goldenrod-50: #fef7e9; --sce-goldenrod-100: #fae7bb; --sce-goldenrod-200: #f8dc9a;
  --sce-goldenrod-300: #f5cc6c; --sce-goldenrod-400: #f3c24f; --sce-goldenrod-500: #f0b323;
  --sce-goldenrod-600: #daa320; --sce-goldenrod-700: #aa7f19; --sce-goldenrod-800: #846213;
  --sce-goldenrod-900: #654b0f; --sce-goldenrod: #f0b323;
  --sce-kiwi-50: #f2f9e9; --sce-kiwi-100: #d5ebba; --sce-kiwi-200: #c1e198; --sce-kiwi-300: #a5d36a;
  --sce-kiwi-400: #93cb4d; --sce-kiwi-500: #78be20; --sce-kiwi-600: #6dad1d; --sce-kiwi-700: #558717;
  --sce-kiwi-800: #426912; --sce-kiwi-900: #32500d; --sce-kiwi: #78be20;
  --sce-leaf-50: #f0f4e8; --sce-leaf-100: #cfdcb8; --sce-leaf-200: #b8cb96; --sce-leaf-300: #98b366;
  --sce-leaf-400: #84a449; --sce-leaf-500: #658d1b; --sce-leaf-600: #5c8019; --sce-leaf-700: #486413;
  --sce-leaf-800: #384e0f; --sce-leaf-900: #2a3b0b; --sce-leaf: #658d1b;
  --sce-margarita-50: #fbfcec; --sce-margarita-100: #f1f5c5; --sce-margarita-200: #ebf0a9;
  --sce-margarita-300: #e2ea82; --sce-margarita-400: #dce569; --sce-margarita-500: #d3df44;
  --sce-margarita-600: #c0cb3e; --sce-margarita-700: #969e30; --sce-margarita-800: #747b25;
  --sce-margarita-900: #595e1d; --sce-margarita: #d3df44;
  --sce-pacific-50: #e6f6fc; --sce-pacific-100: #b0e4f5; --sce-pacific-200: #8ad7f1; --sce-pacific-300: #54c5ea;
  --sce-pacific-400: #33bae6; --sce-pacific-500: #00a9e0; --sce-pacific-600: #009acc; --sce-pacific-700: #00789f;
  --sce-pacific-800: #005d7b; --sce-pacific-900: #00475e; --sce-pacific: #00a9e0;
  --sce-peacock-50: #e6eff0; --sce-peacock-100: #b0ced1; --sce-peacock-200: #8ab7ba; --sce-peacock-300: #54969b;
  --sce-peacock-400: #338187; --sce-peacock-500: #006269; --sce-peacock-600: #005960; --sce-peacock-700: #00464b;
  --sce-peacock-800: #00363a; --sce-peacock-900: #00292c; --sce-peacock: #006269;
  --sce-plum-50: #f1e9ee; --sce-plum-100: #d3bacb; --sce-plum-200: #be99b2; --sce-plum-300: #a16b8e;
  --sce-plum-400: #8e4e79; --sce-plum-500: #722257; --sce-plum-600: #681f4f; --sce-plum-700: #51183e;
  --sce-plum-800: #3f1330; --sce-plum-900: #300e25; --sce-plum: #722257;
  --sce-sage-50: #f6f8f8; --sce-sage-100: #e3e9ea; --sce-sage-200: #d6dedf; --sce-sage-300: #c3cfd1;
  --sce-sage-400: #b7c5c8; --sce-sage-500: #a5b7ba; --sce-sage-600: #96a7a9; --sce-sage-700: #758284;
  --sce-sage-800: #5b6566; --sce-sage-900: #454d4e; --sce-sage: #a5b7ba;
  --sce-seaglass-50: #f0fafa; --sce-seaglass-100: #d2eeee; --sce-seaglass-200: #bce6e6; --sce-seaglass-300: #9ddbdb;
  --sce-seaglass-400: #8ad4d4; --sce-seaglass-500: #6dc9c9; --sce-seaglass-600: #63b7b7; --sce-seaglass-700: #4d8f8f;
  --sce-seaglass-800: #3c6f6f; --sce-seaglass-900: #2e5454; --sce-seaglass: #6dc9c9;
  --sce-sherbet-50: #fff7ed; --sce-sherbet-100: #fee7c8; --sce-sherbet-200: #fddbad; --sce-sherbet-300: #fcca87;
  --sce-sherbet-400: #fcc070; --sce-sherbet-500: #fbb04c; --sce-sherbet-600: #e4a045; --sce-sherbet-700: #b27d36;
  --sce-sherbet-800: #8a612a; --sce-sherbet-900: #694a20; --sce-sherbet: #fbb04c;
  --sce-success-50: #e7f2ec; --sce-success-100: #b5d7c3; --sce-success-200: #91c4a6; --sce-success-300: #5fa97e;
  --sce-success-400: #409865; --sce-success-500: #107e3e; --sce-success-600: #0f7338; --sce-success-700: #0b592c;
  --sce-success-800: #094522; --sce-success-900: #07351a; --sce-success: #107e3e;
  --sce-danger-50: #f8e6e6; --sce-danger-100: #eab0b0; --sce-danger-200: #e08a8a; --sce-danger-300: #d15454;
  --sce-danger-400: #c93333; --sce-danger-500: #bb0000; --sce-danger-600: #aa0000; --sce-danger-700: #850000;
  --sce-danger-800: #670000; --sce-danger-900: #4f0000; --sce-danger: #bb0000;
  --sce-warning-50: #fcf1e7; --sce-warning-100: #f5d2b4; --sce-warning-200: #f0bc8f; --sce-warning-300: #ea9e5c;
  --sce-warning-400: #e58b3d; --sce-warning-500: #df6e0c; --sce-warning-600: #cb640b; --sce-warning-700: #9e4e09;
  --sce-warning-800: #7b3d07; --sce-warning-900: #5e2e05; --sce-warning: #df6e0c;
  --sce-info-50: #e6eefb; --sce-info-100: #b0cbf1; --sce-info-200: #8ab2ea; --sce-info-300: #548ee1;
  --sce-info-400: #3379db; --sce-info-500: #0057d2; --sce-info-600: #004fbf; --sce-info-700: #003e95;
  --sce-info-800: #003074; --sce-info-900: #002558; --sce-info: #0057d2;
  --sce-brand: #fed141; --sce-brand-foreground: #101820;
  --sce-surface-primary: #ffffff; --sce-surface-secondary: #fafafa; --sce-surface-tertiary: #f2f2f2;
  --sce-text-primary: #101820; --sce-text-secondary: #53565a; --sce-text-black: #070a0d; --sce-link: #1a76c5;

  --sce-spacing-1: 4px; --sce-spacing-2: 8px; --sce-spacing-3: 12px; --sce-spacing-4: 16px;
  --sce-spacing-5: 20px; --sce-spacing-6: 24px; --sce-spacing-8: 32px; --sce-spacing-10: 40px;
  --sce-spacing-12: 48px; --sce-spacing-16: 64px;

  --sce-radius-sm: 4px; --sce-radius-md: 8px; --sce-radius-lg: 16px; --sce-radius-xl: 32px;

  --sce-shadow-xxs: 0px 4px 4px 0px rgba(0, 0, 0, 0.25);
  --sce-shadow-xs: 1px 2px 4px 0px rgba(0, 0, 0, 0.1);
  --sce-shadow-sm: 2px 3px 10px 2px rgba(0, 0, 0, 0.15);
  --sce-shadow-md: 0px 32px 64px -12px rgba(0, 0, 0, 0.14);
  --sce-shadow-lg: 4px 24px 28px -4px rgba(0, 0, 0, 0.08);
  --sce-shadow-xl: 3px 27px 51px -12px rgba(0, 0, 0, 0.18);
  --sce-shadow-xxl: 0px 32px 64px -12px rgba(0, 0, 0, 0.14);

  --sce-font-size-xs: 12px; --sce-line-height-xs: 20px;
  --sce-font-size-caption: 12px; --sce-line-height-caption: 20px;
  --sce-font-size-sm: 14px; --sce-line-height-sm: 20px;
  --sce-font-size-body: 16px; --sce-line-height-body: 24px;
  --sce-font-size-base: 16px; --sce-line-height-base: 24px;
  --sce-font-size-subtitle: 18px; --sce-line-height-subtitle: 24px;
  --sce-font-size-md: 18px; --sce-line-height-md: 26px;
  --sce-font-size-h3: 20px; --sce-line-height-h3: 28px;
  --sce-font-size-lg: 20px; --sce-line-height-lg: 28px;
  --sce-font-size-h4: 18px; --sce-line-height-h4: 26px;
  --sce-font-size-h5: 16px; --sce-line-height-h5: 24px;
  --sce-font-size-h6: 16px; --sce-line-height-h6: 24px;
  --sce-font-size-h2: 24px; --sce-line-height-h2: 32px;
  --sce-font-size-xl: 24px; --sce-line-height-xl: 32px;
  --sce-font-size-2xl: 32px; --sce-line-height-2xl: 40px;
  --sce-font-size-h1: 40px; --sce-line-height-h1: 48px;
  --sce-font-size-3xl: 40px; --sce-line-height-3xl: 48px;

  /* Lead accent hook — defaults to brand yellow. Internal apps may re-lead it
     by passing accent="pacific" (etc.) to inject_sce_theme(). */
  --sce-accent: var(--sce-brand);
  --sce-accent-strong: var(--sce-edison-yellow-600);
  --sce-accent-soft: var(--sce-edison-yellow-100);
}
"""


# Internal-app accent presets (lead with a different on-brand family).
_ACCENT_PRESETS = {
    "brand": ("--sce-brand", "--sce-edison-yellow-600", "--sce-edison-yellow-100"),
    "pacific": ("--sce-pacific-600", "--sce-pacific-700", "--sce-pacific-50"),
    "peacock": ("--sce-peacock-600", "--sce-peacock-700", "--sce-peacock-50"),
    "plum": ("--sce-plum-600", "--sce-plum-700", "--sce-plum-50"),
    "seaglass": ("--sce-seaglass-700", "--sce-seaglass-800", "--sce-seaglass-50"),
    "kiwi": ("--sce-kiwi-600", "--sce-kiwi-700", "--sce-kiwi-50"),
    "goldenrod": ("--sce-goldenrod-600", "--sce-goldenrod-700", "--sce-goldenrod-50"),
}


# ===========================================================================
# Parse the token CSS into Python constants (so apps never hardcode a value)
# ===========================================================================

_VARS = dict(re.findall(r"--sce-([a-z0-9-]+)\s*:\s*([^;]+);", SCE_TOKENS_CSS))


def _build_colors():
    families: dict[str, dict[str, str]] = {}
    for name, val in _VARS.items():
        val = val.strip()
        if not val.startswith("#"):
            continue
        m = re.match(r"^([a-z-]+?)-(\d{2,3})$", name)
        if m:
            fam, step = m.group(1), m.group(2)
            families.setdefault(fam, {})[step] = val.upper()
        else:  # bare family name = DEFAULT
            families.setdefault(name, {})["DEFAULT"] = val.upper()
    return families


COLORS = _build_colors()
"""Nested palette: COLORS['pacific']['600'], COLORS['danger']['DEFAULT'], ..."""

FONT_FAMILY = _VARS["font-sans"].strip()

# Semantic shortcuts (most-used values).
BRAND = COLORS["brand"]["DEFAULT"]
BRAND_FOREGROUND = COLORS["brand-foreground"]["DEFAULT"]
TEXT_PRIMARY = COLORS["text-primary"]["DEFAULT"]
TEXT_SECONDARY = COLORS["text-secondary"]["DEFAULT"]
TEXT_BLACK = COLORS["text-black"]["DEFAULT"]
LINK = COLORS["link"]["DEFAULT"]
SURFACE_PRIMARY = COLORS["surface-primary"]["DEFAULT"]
SURFACE_SECONDARY = COLORS["surface-secondary"]["DEFAULT"]
SURFACE_TERTIARY = COLORS["surface-tertiary"]["DEFAULT"]
SUCCESS = COLORS["success"]["DEFAULT"]
DANGER = COLORS["danger"]["DEFAULT"]
WARNING = COLORS["warning"]["DEFAULT"]
INFO = COLORS["info"]["DEFAULT"]

SPACING = {int(k.split("-")[1]): int(v.strip().rstrip("px"))
           for k, v in _VARS.items() if k.startswith("spacing-")}
RADIUS = {k.split("-")[1]: int(v.strip().rstrip("px"))
          for k, v in _VARS.items() if k.startswith("radius-")}
SHADOWS = {k.split("shadow-")[1]: v.strip()
           for k, v in _VARS.items() if k.startswith("shadow-")}
FONT_SIZES = {k.split("font-size-")[1]: int(v.strip().rstrip("px"))
              for k, v in _VARS.items() if k.startswith("font-size-")}


def color(family: str, step: str = "DEFAULT") -> str:
    """Return a token hex, e.g. color('pacific', '600'). Use instead of literals."""
    return COLORS[family][step]


# ===========================================================================
# Icons — the SCE UI icon set, embedded inline (stroke = currentColor, so they
# tint to whatever text color is in scope). Same 8 marks the React skill ships.
# ===========================================================================

# Inner SVG markup for each icon (24x24 viewBox, 2px stroke, currentColor).
_ICONS = {
    "bolt": '<polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/>',
    "alert-triangle": '<path d="M10.29 3.86 1.82 18a2 2 0 0 0 1.71 3h16.94a2 2 0 0 0 1.71-3L13.71 3.86a2 2 0 0 0-3.42 0z"/><line x1="12" y1="9" x2="12" y2="13"/><line x1="12" y1="17" x2="12.01" y2="17"/>',
    "clock": '<circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/>',
    "crosshair": '<circle cx="12" cy="12" r="10"/><line x1="22" y1="12" x2="18" y2="12"/><line x1="6" y1="12" x2="2" y2="12"/><line x1="12" y1="6" x2="12" y2="2"/><line x1="12" y1="22" x2="12" y2="18"/>',
    "map-pin": '<path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/>',
    "search": '<circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/>',
    "user": '<path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/>',
    "users": '<path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/>',
}

ICON_NAMES = tuple(_ICONS)

# Sensible default icon per status (used by callouts / cards when none is given).
_STATUS_ICON = {"info": "bolt", "success": "clock", "warning": "alert-triangle", "danger": "alert-triangle"}

# Brand SVG files (loaded from the bundled assets/brand/ folder at render time).
_BRAND_FILES = {
    "primary": "logo.svg",        # default, on light surfaces
    "light": "logo-light.svg",    # on dark / colored / photo backgrounds
    "dark": "logo-dark.svg",      # flat single-color mark on light surfaces
    "tagline": "tagline.svg",     # logo + tagline lockup (splash / login)
    "avatar": "avatar-placeholder.svg",
    "divider": "divider.svg",
}


def sce_icon(name: str, size: int = 20, color_var: str = "currentColor") -> str:
    """Return inline SVG HTML for an SCE UI icon (tints via currentColor).

    name:      one of ICON_NAMES (bolt, alert-triangle, clock, crosshair,
               map-pin, search, user, users).
    size:      square px size (kept off the grid intentionally — icons are
               sized 16/20/24 per context; pass a value from the type scale).
    color_var: a CSS color — pass a token var like "var(--sce-link)" to tint;
               defaults to currentColor (inherits the surrounding text color).
    """
    if name not in _ICONS:
        raise ValueError(f"Unknown icon '{name}'. Choose one of: {', '.join(ICON_NAMES)}.")
    return (
        f'<span class="sce-icon" style="display:inline-flex;width:{int(size)}px;'
        f'height:{int(size)}px;color:{color_var}">'
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="{int(size)}" '
        f'height="{int(size)}" fill="none" stroke="currentColor" stroke-width="2" '
        f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{_ICONS[name]}</svg>'
        f"</span>"
    )


def _read_brand_svg(variant: str) -> str | None:
    """Read a bundled brand SVG so it can be inlined into custom HTML."""
    fname = _BRAND_FILES.get(variant)
    if not fname:
        return None
    path = os.path.join(_ASSETS_DIR, "brand", fname)
    try:
        with open(path, encoding="utf-8") as f:
            return f.read()
    except OSError:
        return None


def sce_logo(variant: str = "primary", height: int = 40) -> str:
    """Return inline SVG markup for an SCE brand logo, sized to `height` px.

    variant: 'primary' (default, light backgrounds), 'light' (dark/photo bg),
             'dark' (flat mark on light), 'tagline' (lockup), 'avatar', 'divider'.
    Pick by the background it sits on, not by app type — the wordmark must stay
    legible. Returns an empty string if the brand folder wasn't copied alongside
    this module (copy assets/brand/ too, or use st.image with the SVG path).
    """
    svg = _read_brand_svg(variant)
    if not svg:
        return ""
    # Constrain height while preserving aspect ratio; strip the root width/height
    # and let the svg scale to the container via a style attribute.
    svg = re.sub(r'\s(width|height)="[^"]*"', "", svg, count=2)
    svg = svg.replace("<svg ", '<svg style="height:100%;width:auto;display:block" ', 1)
    return f'<span class="sce-logo" style="display:inline-flex;height:{int(height)}px">{svg.strip()}</span>'


# ===========================================================================
# App CSS — component classes + native-Streamlit-widget overrides (token-only)
# ===========================================================================

SCE_APP_CSS = """
/* ---- Base: brand font + surfaces on the Streamlit shell ---- */
html, body, [data-testid="stAppViewContainer"], [data-testid="stHeader"],
.stApp, .stMarkdown, .stApp p, .stApp li, .stApp label,
.stApp input, .stApp textarea, .stApp select, .stApp button {
  font-family: var(--sce-font-sans);
}
.stApp { background: var(--sce-surface-secondary); color: var(--sce-text-primary); }
[data-testid="stAppViewContainer"] .main .block-container { padding-top: var(--sce-spacing-8); }

/* ---- Headings on the type scale (H1 is the only tracked heading) ---- */
.stApp h1 { font-size: var(--sce-font-size-h1); line-height: var(--sce-line-height-h1);
  letter-spacing: 3px; font-weight: 700; color: var(--sce-text-primary); }
.stApp h2 { font-size: var(--sce-font-size-h2); line-height: var(--sce-line-height-h2);
  font-weight: 700; color: var(--sce-text-primary); }
.stApp h3 { font-size: var(--sce-font-size-h3); line-height: var(--sce-line-height-h3);
  font-weight: 700; color: var(--sce-text-primary); }
.stApp h4 { font-size: var(--sce-font-size-h4); line-height: var(--sce-line-height-h4);
  font-weight: 700; color: var(--sce-text-primary); }
.stApp a { color: var(--sce-link); }

/* ---- Buttons → SCE primary (Edison Yellow, black, uppercase, 48px target) ---- */
.stButton > button, .stFormSubmitButton > button, .stDownloadButton > button {
  min-height: 48px;
  padding: var(--sce-spacing-3) var(--sce-spacing-5);
  border-radius: var(--sce-radius-md);
  border: 1px solid transparent;
  background: var(--sce-brand);
  color: var(--sce-brand-foreground);
  font-family: var(--sce-font-sans);
  font-size: var(--sce-font-size-sm);
  font-weight: 700;
  text-transform: uppercase;
  transition: background-color 150ms ease-out, border-color 150ms ease-out;
}
.stButton > button:hover, .stFormSubmitButton > button:hover, .stDownloadButton > button:hover {
  background: var(--sce-edison-yellow-600);
  color: var(--sce-brand-foreground);
  border-color: transparent;
}
/* Secondary buttons → outline (white field, link-blue label) */
.stButton > button[kind="secondary"], .stButton > button[data-testid="baseButton-secondary"] {
  background: var(--sce-surface-primary);
  border-color: var(--sce-edison-light-gray-500);
  color: var(--sce-link);
}
.stButton > button[kind="secondary"]:hover {
  background: var(--sce-info-50);
  border-color: var(--sce-link);
  color: var(--sce-link);
}
.stButton > button:focus-visible, .stFormSubmitButton > button:focus-visible {
  outline: 2px solid var(--sce-link); outline-offset: 2px;
}

/* ---- Inputs → SCE field style (48px target, token border + radius) ---- */
.stTextInput input, .stNumberInput input, .stDateInput input, .stTimeInput input,
.stTextArea textarea, [data-baseweb="select"] > div {
  min-height: 48px;
  border-radius: var(--sce-radius-md);
  border: 1px solid var(--sce-edison-light-gray-500);
  background: var(--sce-surface-primary);
  font-family: var(--sce-font-sans);
  font-size: var(--sce-font-size-body);
  color: var(--sce-text-primary);
}
.stTextInput input:focus, .stNumberInput input:focus, .stTextArea textarea:focus {
  border-color: var(--sce-link);
  box-shadow: 0 0 0 1px var(--sce-link);
}

/* ---- Native metric → SCE card ---- */
[data-testid="stMetric"] {
  background: var(--sce-surface-primary);
  border: 1px solid var(--sce-edison-light-gray-300);
  border-radius: var(--sce-radius-lg);
  box-shadow: var(--sce-shadow-xs);
  padding: var(--sce-spacing-6);
}
[data-testid="stMetricLabel"] { color: var(--sce-text-secondary); font-weight: 600; }
[data-testid="stMetricValue"] { color: var(--sce-text-primary); }

/* ---- Tabs: active underline follows the lead accent ---- */
.stTabs [data-baseweb="tab-highlight"] { background-color: var(--sce-accent); }
.stTabs [data-baseweb="tab-list"] button[aria-selected="true"] { color: var(--sce-text-primary); }

/* ---- Alerts → semantic surfaces ---- */
[data-testid="stAlert"] { border-radius: var(--sce-radius-md); }

/* =====================================================================
   SCE component classes (used by the helper functions below)
   ===================================================================== */
.sce-header {
  display: flex; align-items: center; justify-content: space-between; gap: var(--sce-spacing-6);
  min-height: 72px; padding: 0 var(--sce-spacing-2);
  background: var(--sce-surface-primary);
  border-bottom: 1px solid var(--sce-edison-light-gray-300);
  border-radius: var(--sce-radius-md);
  margin-bottom: var(--sce-spacing-6);
}
.sce-header__brand { display: inline-flex; align-items: center; gap: var(--sce-spacing-3);
  padding: var(--sce-spacing-3) var(--sce-spacing-4); }
.sce-header__brand img { height: 40px; display: block; }
.sce-header__title { font-size: var(--sce-font-size-h4); font-weight: 700; color: var(--sce-text-primary); }
.sce-header__nav { display: flex; gap: var(--sce-spacing-8); padding-right: var(--sce-spacing-4); }
.sce-header__nav a { font-size: var(--sce-font-size-body); font-weight: 700; color: var(--sce-text-primary);
  text-decoration: none; padding: var(--sce-spacing-2) 0; border-bottom: 3px solid transparent; }
.sce-header__nav a.is-active { border-bottom-color: var(--sce-accent); }
.sce-header__nav a:hover { color: var(--sce-link); }

.sce-hero {
  background: linear-gradient(90deg, var(--sce-accent-soft), var(--sce-surface-secondary));
  border-radius: var(--sce-radius-lg);
  padding: var(--sce-spacing-8) var(--sce-spacing-10);
  margin-bottom: var(--sce-spacing-6);
}
.sce-hero__title {
  display: flex; align-items: center; gap: var(--sce-spacing-4); margin: 0;
  font-size: var(--sce-font-size-h1); line-height: var(--sce-line-height-h1);
  letter-spacing: 3px; font-weight: 700; color: var(--sce-text-primary);
}
.sce-hero__title::before { content: ""; width: 6px; align-self: stretch;
  background: var(--sce-accent); border-radius: var(--sce-radius-sm); }
.sce-hero__subtitle { margin: var(--sce-spacing-3) 0 0; font-size: var(--sce-font-size-body);
  line-height: var(--sce-line-height-body); color: var(--sce-text-secondary); }

.sce-card {
  background: var(--sce-surface-primary);
  border: 1px solid var(--sce-edison-light-gray-300);
  border-radius: var(--sce-radius-lg);
  box-shadow: var(--sce-shadow-xs);
  padding: var(--sce-spacing-6);
}
.sce-stat-card { display: flex; flex-direction: column; gap: var(--sce-spacing-3); }
.sce-stat-card__head { display: flex; align-items: center; gap: var(--sce-spacing-2); }
.sce-stat-card__icon { display: inline-flex; width: 20px; height: 20px; color: var(--sce-edison-gray); }
.sce-stat-card__label { font-size: var(--sce-font-size-body); font-weight: 600; color: var(--sce-text-primary); }
.sce-stat-card__value { font-size: var(--sce-font-size-h1); line-height: var(--sce-line-height-h1);
  font-weight: 700; color: var(--sce-text-primary); }
.sce-stat-card__sub { font-size: var(--sce-font-size-sm); color: var(--sce-text-secondary); }

.sce-badge {
  display: inline-flex; align-items: center; gap: var(--sce-spacing-1);
  padding: var(--sce-spacing-1) var(--sce-spacing-3); border-radius: var(--sce-radius-xl);
  font-size: var(--sce-font-size-caption); line-height: var(--sce-line-height-caption); font-weight: 700;
}
.sce-badge--success { background: var(--sce-success-50); color: var(--sce-success); border: 1px solid var(--sce-success-200); }
.sce-badge--warning { background: var(--sce-warning-50); color: var(--sce-warning); border: 1px solid var(--sce-warning-200); }
.sce-badge--danger  { background: var(--sce-danger-50);  color: var(--sce-danger);  border: 1px solid var(--sce-danger-200); }
.sce-badge--info    { background: var(--sce-info-50);    color: var(--sce-info);    border: 1px solid var(--sce-info-200); }

.sce-callout {
  display: flex; gap: var(--sce-spacing-3); padding: var(--sce-spacing-4);
  border: 1px solid var(--sce-edison-light-gray-300); border-left-width: 4px;
  border-radius: var(--sce-radius-md); background: var(--sce-surface-primary);
  margin-bottom: var(--sce-spacing-4);
}
.sce-callout--info    { border-left-color: var(--sce-info); }
.sce-callout--success { border-left-color: var(--sce-success); }
.sce-callout--warning { border-left-color: var(--sce-warning); }
.sce-callout--danger  { border-left-color: var(--sce-danger); }
.sce-callout__icon { flex: none; width: 20px; height: 20px; }
.sce-callout--info    .sce-callout__icon { color: var(--sce-info); }
.sce-callout--success .sce-callout__icon { color: var(--sce-success); }
.sce-callout--warning .sce-callout__icon { color: var(--sce-warning); }
.sce-callout--danger  .sce-callout__icon { color: var(--sce-danger); }
.sce-callout__title { font-size: var(--sce-font-size-body); font-weight: 700; color: var(--sce-text-primary);
  margin: 0 0 var(--sce-spacing-1); }
.sce-callout__body { font-size: var(--sce-font-size-sm); line-height: var(--sce-line-height-sm);
  color: var(--sce-text-secondary); margin: 0; }

.sce-footer {
  margin-top: var(--sce-spacing-10); padding: var(--sce-spacing-6) var(--sce-spacing-2);
  border-top: 1px solid var(--sce-edison-light-gray-300);
  font-size: var(--sce-font-size-caption); color: var(--sce-text-secondary);
}
"""


# ===========================================================================
# Public API
# ===========================================================================

_STATUS = ("info", "success", "warning", "danger")


def _require_st():
    if st is None:
        raise RuntimeError("Streamlit is not installed. `pip install streamlit`.")


def _accent_overrides(accent: str) -> str:
    if accent == "brand":
        return ""
    if accent not in _ACCENT_PRESETS:
        valid = ", ".join(sorted(_ACCENT_PRESETS))
        raise ValueError(f"Unknown accent '{accent}'. Choose one of: {valid}.")
    a, strong, soft = _ACCENT_PRESETS[accent]
    return (":root{"
            f"--sce-accent:var({a});"
            f"--sce-accent-strong:var({strong});"
            f"--sce-accent-soft:var({soft});}}")


def inject_sce_theme(accent: str = "brand") -> None:
    """Inject the SCE design system into the Streamlit app. Call ONCE, first.

    accent: lead-accent family for emphasis (tab underline, hero wash, the rule
            before an H1). Default 'brand' (Edison Yellow). Internal apps may
            pass 'pacific', 'peacock', 'plum', 'seaglass', 'kiwi', 'goldenrod'.
            Status colors and the primary button never re-theme.
    """
    _require_st()
    css = SCE_TOKENS_CSS + SCE_APP_CSS + _accent_overrides(accent)
    st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)


def sce_header(title: str, nav: list | None = None, logo: str | None = "primary",
               logo_url: str | None = None) -> None:
    """Render the SCE app header (brand on the left, optional nav on the right).

    logo:     bundled brand variant to inline ('primary', 'light', 'dark',
              'tagline'); set to None to show the title text instead. Requires
              the assets/brand/ folder to sit next to this module.
    logo_url: an explicit image URL/path to use instead of the bundled logo.
    nav:      list of (label, href) tuples or label strings; mark the active
              item by passing a 3-tuple (label, href, True).
    """
    _require_st()
    logo_svg = sce_logo(logo) if (logo and not logo_url) else ""
    if logo_url:
        inner = f'<img src="{escape(logo_url)}" alt="Southern California Edison" />'
    elif logo_svg:
        inner = logo_svg
    else:
        inner = f'<span class="sce-header__title">{escape(title)}</span>'
    brand = f'<span class="sce-header__brand">{inner}</span>'
    links = ""
    if nav:
        items = []
        for item in nav:
            if isinstance(item, (list, tuple)):
                label = item[0]
                href = item[1] if len(item) > 1 else "#"
                active = len(item) > 2 and item[2]
            else:
                label, href, active = item, "#", False
            cls = ' class="is-active"' if active else ""
            items.append(f'<a href="{escape(str(href))}"{cls}>{escape(str(label))}</a>')
        links = f'<nav class="sce-header__nav">{"".join(items)}</nav>'
    st.markdown(f'<header class="sce-header">{brand}{links}</header>', unsafe_allow_html=True)


def sce_hero(title: str, subtitle: str | None = None) -> None:
    """Render the SCE page hero (brand-accent rule + H1 + optional subtitle)."""
    _require_st()
    sub = f'<p class="sce-hero__subtitle">{escape(subtitle)}</p>' if subtitle else ""
    st.markdown(
        f'<section class="sce-hero"><h1 class="sce-hero__title">{escape(title)}</h1>{sub}</section>',
        unsafe_allow_html=True,
    )


def sce_metric_card(label: str, value: str, sub: str | None = None,
                    icon: str | None = None) -> None:
    """Render a single SCE metric/stat card.

    icon: optional SCE icon name (see ICON_NAMES) shown beside the label.
    """
    _require_st()
    if icon:
        icon_html = f'<span class="sce-stat-card__icon">{sce_icon(icon)}</span>'
        head = f'<span class="sce-stat-card__head">{icon_html}<span class="sce-stat-card__label">{escape(label)}</span></span>'
    else:
        head = f'<span class="sce-stat-card__label">{escape(label)}</span>'
    sub_html = f'<span class="sce-stat-card__sub">{escape(sub)}</span>' if sub else ""
    st.markdown(
        f'<div class="sce-card sce-stat-card">{head}'
        f'<span class="sce-stat-card__value">{escape(value)}</span>{sub_html}</div>',
        unsafe_allow_html=True,
    )


def sce_metric_row(metrics: list[dict]) -> None:
    """Render a responsive row of SCE metric cards.

    metrics: list of dicts with keys 'label', 'value', and optional 'sub'/'icon'.
    """
    _require_st()
    cols = st.columns(len(metrics))
    for col, m in zip(cols, metrics):
        with col:
            sce_metric_card(m["label"], m["value"], m.get("sub"), m.get("icon"))


def sce_badge(text: str, status: str = "info") -> str:
    """Return the HTML for an SCE status badge (info/success/warning/danger).

    Returns a string so it can be embedded inline; render with
    st.markdown(sce_badge(...), unsafe_allow_html=True).
    """
    if status not in _STATUS:
        raise ValueError(f"status must be one of {_STATUS}")
    return f'<span class="sce-badge sce-badge--{status}">{escape(text)}</span>'


def sce_callout(title: str, body: str = "", kind: str = "info",
                icon: str | None = None) -> None:
    """Render an SCE callout/notice (info/success/warning/danger).

    icon: optional SCE icon name; defaults to a sensible mark for the kind.
          Pass icon="" (empty string) to omit the icon entirely.
    """
    _require_st()
    if kind not in _STATUS:
        raise ValueError(f"kind must be one of {_STATUS}")
    icon_name = _STATUS_ICON[kind] if icon is None else icon
    icon_html = f'<span class="sce-callout__icon">{sce_icon(icon_name)}</span>' if icon_name else ""
    body_html = f'<p class="sce-callout__body">{escape(body)}</p>' if body else ""
    st.markdown(
        f'<div class="sce-callout sce-callout--{kind}">{icon_html}<div>'
        f'<p class="sce-callout__title">{escape(title)}</p>{body_html}</div></div>',
        unsafe_allow_html=True,
    )


def sce_footer(text: str = "© Southern California Edison. All rights reserved.") -> None:
    """Render the SCE footer."""
    _require_st()
    st.markdown(f'<footer class="sce-footer">{escape(text)}</footer>', unsafe_allow_html=True)
