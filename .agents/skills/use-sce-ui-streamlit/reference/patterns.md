# SCE component recipes — Streamlit

Every recipe below uses only the bundled `sce_theme.py` helpers and tokens — no
raw colors, off-grid spacing, or non-brand fonts. Call `inject_sce_theme()` once
at the top of the app first.

See [examples/outage_center_app.py](../examples/outage_center_app.py) for a full
assembled page using these parts. Treat it as **one** way to compose them, not a
required layout.

---

## Header (brand + nav)

```python
from sce_theme import sce_header

sce_header(
    "Outage Center",
    logo="primary",                       # inline the bundled SCE logo
    nav=[("Home", "#"), ("Outages", "#", True), ("Report", "#")],  # 3rd = active
)
```

- `logo`: `"primary"` (light bg, default), `"light"` (dark/photo bg), `"dark"`
  (flat mark on light), `"tagline"` (lockup), or `None` to show the title text.
- `logo_url`: pass an explicit image URL/path instead of the bundled logo.

## Hero

```python
from sce_theme import sce_hero

sce_hero("Outage Center", "Real-time status across your service area.")
```

## Metric / stat cards

```python
from sce_theme import sce_metric_row, sce_metric_card

sce_metric_row([
    {"label": "Active Outages", "value": "6", "sub": "Across your area", "icon": "bolt"},
    {"label": "Customers Affected", "value": "1,204", "icon": "users"},
])

# single card
sce_metric_card("Avg. Restore Time", "2.4h", sub="Last 24 hours", icon="clock")
```

`icon` is optional — any name from `ICON_NAMES`.

## Badges (inline status pills)

```python
import streamlit as st
from sce_theme import sce_badge

st.markdown(f"Status: {sce_badge('Restoring', 'warning')}", unsafe_allow_html=True)
```

`sce_badge` returns HTML so it can sit inline in other markup. Status:
`info` · `success` · `warning` · `danger`.

## Callouts / notices

```python
from sce_theme import sce_callout

sce_callout("Estimated restoration", "Power back by 4:30 PM.", kind="info")
sce_callout("Safety first", "Stay 30 ft from downed lines.", kind="warning")
```

Each kind shows a leading status icon by default (override with `icon="map-pin"`,
or `icon=""` to omit). Kinds: `info` · `success` · `warning` · `danger`.

## Icons

```python
import streamlit as st
from sce_theme import sce_icon, ICON_NAMES

# tint with a token color var; size from the type scale (16/20/24)
st.markdown(sce_icon("search", size=24, color_var="var(--sce-link)"), unsafe_allow_html=True)
```

Available: `bolt`, `alert-triangle`, `clock`, `crosshair`, `map-pin`, `search`,
`user`, `users`. All stroke `currentColor`, so they inherit text color unless
you pass `color_var`.

## Brand logo (standalone)

```python
import streamlit as st
from sce_theme import sce_logo

st.markdown(sce_logo("tagline", height=64), unsafe_allow_html=True)  # splash lockup
```

Pick the variant by the **background it sits on**, not by app type:

| Background                          | Variant     |
| ----------------------------------- | ----------- |
| Light surface (default)             | `primary`   |
| Dark / colored / photo              | `light`     |
| Flat single-color mark on light     | `dark`      |
| Splash / login lockup with room     | `tagline`   |

> Logos and icons require the bundled `assets/brand/` and `assets/icons/` folders
> to sit next to `sce_theme.py`. Icons are also embedded inline in the module, so
> `sce_icon()` works even if `icons/` isn't copied; `sce_logo()` reads the SVG
> files, so copy `assets/brand/` (or the whole `assets/` folder) into your project.

## Footer

```python
from sce_theme import sce_footer

sce_footer()   # or sce_footer("© 2026 Southern California Edison")
```

## Custom card / bespoke block (tokens only)

When a helper doesn't cover it, write custom HTML/CSS with `var(--sce-*)`:

```python
import streamlit as st

st.markdown(
    '<div class="sce-card">'
    '  <p style="font-size:var(--sce-font-size-h4);font-weight:700;'
    '            color:var(--sce-text-primary);margin:0 0 var(--sce-spacing-3)">Crew status</p>'
    '  <p style="font-size:var(--sce-font-size-body);color:var(--sce-text-secondary);margin:0">'
    '    9 crews dispatched across 4 ZIP codes.</p>'
    '</div>',
    unsafe_allow_html=True,
)
```

`.sce-card`, `.sce-badge--*`, `.sce-callout--*`, `.sce-hero`, `.sce-header` and the
`--sce-*` variables are all available after `inject_sce_theme()`.
