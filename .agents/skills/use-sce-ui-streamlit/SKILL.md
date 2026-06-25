---
description: 'Build and verify pixel-perfect Streamlit apps that conform to SCE Design System 1.7. Self-contained: bundles the design tokens as a drop-in Python theme module (sce_theme.py), a Streamlit native-theme config.toml, token-only component helpers (hero, metric cards, badges, callouts, header, footer), and a guardrail conformance checker — no package install or external dependency. USE FOR: scaffolding or styling a Streamlit app to match SCE, applying design tokens (color/spacing/type/radius/shadow/font) via inject_sce_theme(), theming native Streamlit widgets (buttons, inputs, metrics, tabs), enforcing the 4px grid and type scale, catching hardcoded colors and off-token values in Streamlit Python source, and reviewing generated Streamlit UI for design-system conformance. Invoke whenever building or reviewing a Streamlit app that must match the SCE design system.'
license: Proprietary
metadata:
    github-repo: https://github.com/EdisonInternational/sce-ui
    github-ref: refs/heads/main
name: sce-streamlit-ui
---
# Pixel-Perfect Streamlit — SCE Design System 1.7

Build **Streamlit** apps that match **SCE Design System 1.7 exactly**, and prove
it with the bundled guardrail checker.

This skill is **self-contained**: every design token and tool ships inside this
folder. There is **nothing to install** (beyond `streamlit` itself) and no
dependency on any external repo or package. The heart of the skill is one
drop-in file, **`assets/sce_theme.py`**, that carries every token, injects the
design system as CSS so native Streamlit widgets adopt the SCE look, and exposes
token-only component helpers.

> **One exception — the Open Sans font.** `sce_theme.py` and `config.toml` pull
> Open Sans from Google Fonts at runtime. That's the single external dependency.
> To be fully offline, self-host the Open Sans woff2 and point the `@import` /
> `fontFaces` at it. The family must stay Open Sans either way.

## What's in this skill

| File                                | Purpose                                                                                                       |
| ----------------------------------- | ------------------------------------------------------------------------------------------------------------ |
| `assets/sce_theme.py`               | **The drop-in theme.** Tokens as Python constants + `inject_sce_theme()` CSS injection + component helpers.   |
| `assets/config.toml`                | **Streamlit native theme** — copy to `.streamlit/config.toml`. Primary color, base font, radius, surfaces.   |
| `assets/brand/`                     | **Brand SVGs** — logos (primary/light/dark), tagline lockup, avatar placeholder, divider.                    |
| `assets/icons/`                     | **UI icon set** (bolt, users, clock, map-pin, search, user, alert-triangle, crosshair) — `currentColor`.     |
| `reference/tokens.json`             | Machine-readable tokens — the single source of truth for the checker.                                        |
| `reference/tokens.md`               | Human lookup: design intent → Python constant / CSS variable / config key.                                   |
| `reference/patterns.md`             | **Component recipes** — header, hero, metric cards, badges, callouts, icons, logos, custom cards.            |
| `examples/outage_center_app.py`     | **Runnable example** — a full Outage Center page built with the helpers.                                      |
| `scripts/check_sce_conformance.py`  | Guardrail checker — lints Streamlit Python (and any web) source for off-token values.                        |

Everything the skill references lives inside this folder. `sce_theme.py` is a
single file with **no imports beyond the standard library and `streamlit`** — a
user can copy just that one file into their project and it works.

---

## The loop (do this every time)

1. **Set up the theme once** — copy `sce_theme.py` into the project (and the
   `assets/brand/` + `assets/icons/` folders next to it if you want logos/icons),
   copy `config.toml` to `.streamlit/config.toml`, and call `inject_sce_theme()`
   at the top of the app (right after `st.set_page_config`).
2. **Build with tokens only.** Use the component helpers (`sce_hero`,
   `sce_metric_row`, `sce_badge`, `sce_callout`, `sce_icon`, `sce_logo`, …),
   native Streamlit widgets (already themed), and — for any custom CSS —
   `var(--sce-*)` variables or the Python constants (`BRAND`, `SPACING[4]`,
   `RADIUS["md"]`). Never type a raw `#hex`, `rgb()`, off-scale `px`, or a
   non-brand font.
3. **Run the checker** on the files you changed (mandatory — see below).
4. **Fix every error.** Re-run until clean. Fix warnings too, or suppress them
   with a one-line justification.
5. Only then is the UI "done."

> **Guardrail rule: never report Streamlit UI work as complete until the
> conformance checker passes with zero errors on the files you changed.**

---

## Step 0 — Set up the theme (do this first)

```python
import streamlit as st
from sce_theme import inject_sce_theme, sce_hero, sce_metric_row, sce_badge, sce_callout

st.set_page_config(page_title="My SCE App", layout="wide")
inject_sce_theme()          # ONCE, before anything renders
```

And copy `assets/config.toml` to `.streamlit/config.toml` so Streamlit's native
chrome (primary color, base font, radius) matches before custom CSS even loads.
Use **both** — `config.toml` covers what CSS can't reach reliably;
`inject_sce_theme()` covers everything else (component classes, widget overrides,
the full token set as CSS variables).

`inject_sce_theme()` themes the native widgets automatically — `st.button`
becomes the Edison-Yellow primary action, `st.text_input` / `st.selectbox` get
the SCE field style with 48px targets, `st.metric` becomes an SCE card, tab
underlines follow the lead accent, headings snap to the type scale.

---

## Step 0.5 — Pick the archetype: external-facing vs internal

**Both archetypes obey the same non-negotiable contract** (tokens, grid, type,
radius, font, focus); they differ only in **how much the composition and accent
may vary**. If unsure, ask.

|              | **External-facing** (customers, public)                      | **Internal** (employee tools, admin, dashboards)            |
| ------------ | ------------------------------------------------------------ | ----------------------------------------------------------- |
| Examples     | Outage reporting, billing lookup, enrollment                 | Ops console, analytics dashboard, support tooling           |
| Header       | `sce_header()` with brand + public nav                       | Free to adapt (sidebar nav, compact bar)                    |
| Lead accent  | **Brand yellow** — keep the default                          | May lead with another family: `inject_sce_theme("pacific")` |
| Layout       | Brand chrome + bundled helpers; composition still fits the app | Full layout freedom — `st.columns`, `st.tabs`, dense tables |
| Goal         | Looks unmistakably like public SCE                           | Purpose-built, but still reads as SCE                       |

> **External ≠ a clone of the example.** Keep the SCE header, primary logo,
> yellow lead accent, and footer so it's recognizably public-SCE — but compose
> the page (which sections, what order, table vs. cards) for *this* app.
>
> **Internal apps get real latitude.** Vary layout freely and lead with a
> different on-brand accent. The seven non-negotiable rules and the checker
> still apply unchanged.

---

## Accent themes (lead with a different on-brand family)

Pass an accent family to `inject_sce_theme()`; it re-leads the emphasis hooks
(tab underline, hero gradient wash, the rule before an H1) with no per-element
overrides. Defaults to brand yellow, so external apps look exactly as before.

```python
inject_sce_theme("pacific")   # ocean-blue lead accent for an internal tool
```

Presets: `brand` (default), `pacific`, `peacock`, `plum`, `seaglass`, `kiwi`,
`goldenrod`. **What never re-themes:** status colors (success/danger/warning/info
stay semantic) and the **primary button** (stays Edison-Yellow — the signature
SCE action). Re-theme the lead accent, not the alarm bells or the headline button.

---

## What's fixed vs. what's yours (design freedom)

The design system constrains the **look of the atoms**, not the **shape of the
page**. Conformance is about tokens and a handful of rules — it says nothing
about layout.

**Fixed — always (this is all the checker enforces):**

- **Color** comes from tokens (Python constants, `var(--sce-*)`, or helpers) — never a raw `#hex`/`rgb()`/`hsl()`.
- **Spacing** is on the 4px grid (`SPACING[n]` / `--sce-spacing-*`).
- **Type** uses the scale (12·14·16·18·20·24·32·40); **Open Sans only**; H1 is the only tracked heading.
- **Radius** ∈ {4, 8, 16, 32}; **elevation** from `SHADOWS` / `--sce-shadow-*`.
- **Focus** stays visible (WCAG 2.4.7); contrast meets AA.

**Yours — vary it for every app (the checker never touches these):**

- **Page layout** — single column, `st.columns` grids, `st.tabs`, `st.sidebar`
  nav, wizard via `st.session_state`, expanders, master-detail. Don't default to
  "hero → 4 metrics → form → footer" just because the example does.
- **Which components appear, in what order; table vs. cards vs. charts.**
- **Density & rhythm** — pick different (but on-grid) spacing per app.
- **Color emphasis** — lead with a different accent family per app.
- **Empty states, charts, micro-copy.**

---

## Use the tokens in Streamlit

Three interchangeable ways — all resolve to the same SCE values:

**1. Component helpers (preferred for common patterns)**

```python
sce_hero("Outage Center", "Real-time status across your service area")
sce_metric_row([
    {"label": "Active Outages", "value": "6", "sub": "Across your area", "icon": "bolt"},
    {"label": "Customers Affected", "value": "1,204", "icon": "users"},
])
sce_callout("Estimated restoration", "Power back by 4:30 PM.", kind="info")
st.markdown(f"Status: {sce_badge('Restoring', 'warning')}", unsafe_allow_html=True)
sce_header("Outage Center", logo="primary", nav=[("Home", "#"), ("Outages", "#", True)])
sce_footer()
```

**2. Native Streamlit widgets** — already themed by `inject_sce_theme()`. Just
use `st.button`, `st.text_input`, `st.selectbox`, `st.metric`, `st.tabs`, etc.
Mark a secondary button with `st.button("…", type="secondary")` to get the
outline style.

**3. Custom CSS / HTML** — when you need something bespoke, use
`st.markdown("<style>…</style>", unsafe_allow_html=True)` and reference
**`var(--sce-*)`** (injected by `inject_sce_theme()`), or build the value in
Python from a token constant:

```python
from sce_theme import SPACING, RADIUS, BRAND, TEXT_SECONDARY

st.markdown(
    "<style>.note{"
    "  background: var(--sce-surface-primary);"
    "  border: 1px solid var(--sce-edison-light-gray-300);"
    "  border-radius: var(--sce-radius-md);"
    "  padding: var(--sce-spacing-4);"
    "  color: var(--sce-text-secondary);"
    "}</style>",
    unsafe_allow_html=True,
)
```

> **Never** paste a raw `#hex`, `rgb()`, off-grid `px`, or a non-brand
> `font-family` into a `st.markdown`/`st.html` style block — the checker flags
> it. Pull from `var(--sce-*)` or a token constant instead.

See [reference/tokens.md](reference/tokens.md) for the full constant ↔ CSS
variable ↔ hex table, [reference/patterns.md](reference/patterns.md) for the
recipe behind every helper, and [reference/tokens.json](reference/tokens.json)
for the machine-readable source.

---

## Brand assets & icons

The skill bundles the SCE **brand SVGs** (`assets/brand/`) and the **UI icon set**
(`assets/icons/`) — the same assets the React skill ships. Copy these folders
next to `sce_theme.py` (or copy the whole `assets/` folder) so the helpers can
render them.

**Logos** — `sce_logo(variant, height)` returns inline SVG; `sce_header(..., logo=...)`
places it in the header. Pick the variant by the **background it sits on**, not by
app type, so the wordmark stays legible:

| Background                       | Variant     | File              |
| -------------------------------- | ----------- | ----------------- |
| Light surface (default)          | `primary`   | `logo.svg`        |
| Dark / colored / photo           | `light`     | `logo-light.svg`  |
| Flat single-color mark on light  | `dark`      | `logo-dark.svg`   |
| Splash / login lockup with room  | `tagline`   | `tagline.svg`     |

```python
sce_header("Outage Center", logo="primary", nav=[...])   # logo in the header
st.markdown(sce_logo("tagline", height=64), unsafe_allow_html=True)  # standalone
```

> External-facing apps lead with the **primary** logo in a standard SCE header;
> internal apps may use a compact variant but must still pick the one that
> contrasts with its surface.

**Icons** — `sce_icon(name, size, color_var)` returns an inline `currentColor`
SVG (so it tints to the surrounding text, or pass a token var). The 8 marks are
`bolt`, `alert-triangle`, `clock`, `crosshair`, `map-pin`, `search`, `user`,
`users` (also in `ICON_NAMES`). Icons are embedded inline in the module, so
`sce_icon()` works even without the `icons/` folder; `sce_metric_card(icon=...)`
and `sce_callout(icon=...)` use them too.

```python
st.markdown(sce_icon("search", size=24, color_var="var(--sce-link)"), unsafe_allow_html=True)
```

---

## Font (non-negotiable)

The typeface is **Open Sans**, and it must actually be loaded — not silently
falling back to a system font. `config.toml` declares it (`font` + `fontFaces`)
and `inject_sce_theme()` loads it via `@import` and applies it across the app.
You may swap the Google Fonts source for a self-hosted woff2, but the family
stays Open Sans. **Do not introduce a different typeface unless the user
explicitly requests it** — the checker flags any non-brand `font-family` or
imported webfont as an error.

---

## Running the guardrail checker

The checker reads the bundled `reference/tokens.json` and lints your Streamlit
Python (it scans `.py` plus any web source). It flags off-token values anywhere,
including inside `st.markdown` CSS strings. Standard library only (Python 3.8+).

```bash
python3 scripts/check_sce_conformance.py path/to/your/app.py
python3 scripts/check_sce_conformance.py .            # whole project
python3 scripts/check_sce_conformance.py app.py pages/ --strict --json
```

Pass files, directories, or globs. Exit code `0` = conformant, `1` = violations.

What it flags:

| Rule                 | Severity | Catches                                                                        |
| -------------------- | -------- | ------------------------------------------------------------------------------ |
| `no-hardcoded-color` | error    | `#hex`, `rgb()`, `hsl()` in any style string (suggests the token)              |
| `off-scale-type`     | error    | font sizes off the scale — `font-size:15px`                                     |
| `off-grid-spacing`   | warning  | spacing off the 4px grid — `padding:13px`                                       |
| `off-token-radius`   | warning  | radius not in `{4,8,16,32}` — `border-radius:13px`                              |
| `off-brand-font`     | error    | a `font-family` or `@import`/`<link>` webfont that isn't Open Sans              |
| `no-removed-focus`   | warning  | `outline:none` with no visible focus replacement                               |

> The bundled `sce_theme.py` defines the tokens (hex by design), so the checker
> skips it automatically — lint **your** app files, not the theme module.

**Escape hatch** (rare, with a reason) — add a comment containing `sce-allow` to
the line. `sce-allow` alone suppresses all rules on that line; `sce-allow rule-a`
suppresses only that one. A hardcoded brand color is never legitimate — fix it.

---

## Non-negotiable rules (the design contract)

1. **Color tokens only** — Python constant, `var(--sce-*)`, or a helper. No raw `#hex`/`rgb()`/`hsl()`.
2. **Stay on the 4px grid** — `SPACING[n]` / `--sce-spacing-*`.
3. **Use the type scale** — 12·14·16·18·20·24·32·40px. Only H1 carries letter-spacing (3px).
4. **Radius from tokens** — 4·8·16·32px. Don't mix rounded and sharp corners in one component.
5. **Open Sans only — and actually loaded.** Apply via the theme; never `@import`/`<link>` another webfont. Changing the typeface is allowed only when the user explicitly asks — then suppress with `sce-allow off-brand-font` and a reason.
6. **Elevation from tokens** — `SHADOWS` / `--sce-shadow-*` to convey hierarchy, not decoration.
7. **Keep focus visible** — never remove outlines without a visible replacement (WCAG 2.4.7).

> These seven are the **whole** contract. Anything not on this list — layout,
> page structure, navigation, which components appear and in what order, which
> accent family leads — is a **design choice you should vary per app.**

---

## Pixel-perfect review checklist

- [ ] `inject_sce_theme()` is called once, and `.streamlit/config.toml` is in place.
- [ ] Conformance checker passes with **0 errors** on changed files.
- [ ] Colors are tokens — no `#hex`/`rgb()`/`hsl()` anywhere in app code.
- [ ] All spacing on the 4px grid (no off-grid px, no `.5` steps).
- [ ] Type uses scale tokens; Open Sans is loaded and applied; H1 is the only tracked heading.
- [ ] Radius/shadow use tokens; corners aren't mixed rounded/sharp.
- [ ] Interactive elements keep a visible focus indicator; tap targets ≥ 48px.
- [ ] Color contrast meets WCAG AA (4.5:1 text, 3:1 large text).
- [ ] Layout uses `st.columns`/`st.tabs`/`st.sidebar` appropriately and reads as SCE.

---

## Optional: wire the checker into your project

**Makefile**

```make
lint-design:
	python3 skills/use-sce-ui-streamlit/scripts/check_sce_conformance.py app.py pages
```

**Pre-commit / CI** — run the checker on your app directories; it exits non-zero
on violations, failing the build. Add `--strict` to also fail on warnings.
