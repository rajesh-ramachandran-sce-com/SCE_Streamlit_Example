# SCE Design System 1.7 — token quick-reference (Streamlit)

Every value here is exposed three ways by the bundled `assets/sce_theme.py`:

- **Python constant** — `from sce_theme import COLORS, SPACING, RADIUS, FONT_SIZES, SHADOWS, BRAND, TEXT_PRIMARY, …`
- **CSS variable** — `var(--sce-*)` inside any `st.markdown("<style>…</style>", unsafe_allow_html=True)` block (the variables are injected by `inject_sce_theme()`).
- **Streamlit native theme** — the matching keys in `.streamlit/config.toml` (see `assets/config.toml`).

Prefer the Python constants and CSS variables in your own code. Never paste a raw
`#hex`, `rgb()`, off-grid `px`, or non-brand font — the conformance checker flags it.

The machine-readable source of truth is [tokens.json](tokens.json).

---

## Color (most-used)

| Need…              | Python constant            | CSS variable                  | Hex       |
| ------------------ | -------------------------- | ----------------------------- | --------- |
| Brand fill         | `BRAND`                    | `var(--sce-brand)`            | `#FED141` |
| Brand foreground   | `BRAND_FOREGROUND`         | `var(--sce-brand-foreground)`| `#101820` |
| Primary text       | `TEXT_PRIMARY`             | `var(--sce-text-primary)`    | `#101820` |
| Secondary text     | `TEXT_SECONDARY`           | `var(--sce-text-secondary)`  | `#53565A` |
| Link               | `LINK`                     | `var(--sce-link)`            | `#1A76C5` |
| Surface (page)     | `SURFACE_SECONDARY`        | `var(--sce-surface-secondary)`| `#FAFAFA` |
| Surface (card)     | `SURFACE_PRIMARY`          | `var(--sce-surface-primary)` | `#FFFFFF` |
| Surface (sunken)   | `SURFACE_TERTIARY`         | `var(--sce-surface-tertiary)`| `#F2F2F2` |
| Success            | `COLORS["success"]["DEFAULT"]` | `var(--sce-success)`     | `#107E3E` |
| Danger             | `COLORS["danger"]["DEFAULT"]`  | `var(--sce-danger)`      | `#BB0000` |
| Warning            | `COLORS["warning"]["DEFAULT"]` | `var(--sce-warning)`     | `#DF6E0C` |
| Info               | `COLORS["info"]["DEFAULT"]`    | `var(--sce-info)`        | `#0057D2` |

Full palette (every family `50…900` + `DEFAULT`) lives in `COLORS` and in
`var(--sce-<family>-<step>)` (e.g. `var(--sce-pacific-600)`). Families: `edison-yellow`,
`edison-green`, `edison-gray`, `edison-black`, `edison-cool-gray`, `edison-light-gray`,
`edison-heather`, `edison-pewter`, `goldenrod`, `kiwi`, `leaf`, `margarita`, `pacific`,
`peacock`, `plum`, `sage`, `seaglass`, `sherbet`, `success`, `danger`, `warning`, `info`.

## Spacing — 4px grid

`SPACING[n]` → px. Allowed steps: `1·2·3·4·5·6·8·10·12·16` = `4·8·12·16·20·24·32·40·48·64 px`.
CSS: `var(--sce-spacing-<n>)`. **Never** use an off-grid value (13px, 0.5 steps).

## Type scale

`FONT_SIZES["body"]` → `16`. Sizes (px): `12 · 14 · 16 · 18 · 20 · 24 · 32 · 40`.
CSS: `var(--sce-font-size-<name>)` and `var(--sce-line-height-<name>)`.
Names: `xs/caption` 12 · `sm` 14 · `body/base` 16 · `subtitle/md/h4` 18 · `h3/lg` 20 ·
`h2/xl` 24 · `2xl` 32 · `h1` 40. **H1 is the only heading with letter-spacing (3px).**

## Radius

`RADIUS["md"]` → `8`. Allowed: `4 · 8 · 16 · 32 px` (`sm/md/lg/xl`).
CSS: `var(--sce-radius-<sm|md|lg|xl>)`.

## Shadow / elevation

`SHADOWS["xs"]`. Keys: `xxs · xs · sm · md · lg · xl · xxl`.
CSS: `var(--sce-shadow-<key>)`. Use for hierarchy (raised cards, popovers), not decoration.

## Font

`FONT_FAMILY` = `"Open Sans", system-ui, …`. The brand typeface is **Open Sans** —
loaded by `inject_sce_theme()` and set in `config.toml`. Never swap it unless the user
explicitly asks.
