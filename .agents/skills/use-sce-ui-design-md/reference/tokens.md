# SCE Design System 1.7 — Token Reference

Stack-agnostic lookup: **design intent → token**. Every token is available
several ways, all defined in this skill (no external dependency):

- **CSS variable** — `var(--sce-…)` from [../assets/tokens.css](../assets/tokens.css). Web / any CSS stack.
- **Tailwind utility** — e.g. `bg-brand`, only if you use [../assets/tailwind.preset.js](../assets/tailwind.preset.js).
- **Mobile constant** — `SceColor.*`, `SceSpacing.*`, `SceRadius.*`, `SceFontSize.*` from the native token files: [../assets/tokens.ts](../assets/tokens.ts) (React Native), [../assets/tokens.dart](../assets/tokens.dart) (Flutter), [../assets/Tokens.swift](../assets/Tokens.swift) (SwiftUI/UIKit), [../assets/Tokens.kt](../assets/Tokens.kt) (Jetpack Compose).
- **Raw value** — for tooling, read [tokens.json](tokens.json) (the single source of truth all of the above are generated from).

> Golden rule: never type a raw `#hex`, `px`, `rem`, `rgb()`, or `hsl()` in app
> code. Reference a token instead. The only acceptable literal is inside the
> token files themselves.

---

## Color

CSS variables follow `--sce-<scale>-<step>` (e.g. `--sce-edison-yellow-500`),
with `--sce-<scale>` for the base/DEFAULT. Tailwind exposes the same scales to
every color utility (`bg-`, `text-`, `border-`, `ring-`, `fill-`, `stroke-`,
`from-`/`via-`/`to-`).

### Brand & key semantics (use these first)

| Intent                  | CSS variable                  | Tailwind              | Hex       |
| ----------------------- | ----------------------------- | --------------------- | --------- |
| Primary brand / yellow  | `var(--sce-brand)`            | `bg-brand`            | `#FED141` |
| Text on yellow          | `var(--sce-edison-black-500)` | `text-edison-black`   | `#101820` |
| Secondary brand / green | `var(--sce-edison-green)`     | `text-edison-green`   | `#00664F` |
| Tertiary brand / gray   | `var(--sce-edison-gray)`      | `text-edison-gray`    | `#707372` |
| Primary text            | `var(--sce-text-primary)`     | `text-text-primary`   | `#101820` |
| Secondary text          | `var(--sce-text-secondary)`   | `text-text-secondary` | `#53565A` |
| High-contrast text      | `var(--sce-text-black)`       | `text-text-black`     | `#070A0D` |
| Link                    | `var(--sce-link)`             | `text-link`           | `#1A76C5` |

### Surfaces & neutrals

| Intent                 | CSS variable                       | Hex       |
| ---------------------- | ---------------------------------- | --------- |
| Page background (base) | `var(--sce-surface-primary)`       | `#FFFFFF` |
| Layer 1                | `var(--sce-surface-secondary)`     | `#FAFAFA` |
| Layer 2                | `var(--sce-surface-tertiary)`      | `#F2F2F2` |
| Card / subtle fill     | `var(--sce-edison-heather)`        | `#F5F5F5` |
| Border / divider       | `var(--sce-edison-cool-gray)`      | `#B1B3B3` |
| Input border           | `var(--sce-edison-light-gray-500)` | `#D5D5D5` |

### Alert / status (each is a full `-50`…`-900` scale)

| Intent  | CSS variable         | Tailwind       | Hex (`-500`) |
| ------- | -------------------- | -------------- | ------------ |
| Success | `var(--sce-success)` | `text-success` | `#107E3E`    |
| Error   | `var(--sce-danger)`  | `text-danger`  | `#BB0000`    |
| Warning | `var(--sce-warning)` | `text-warning` | `#DF6E0C`    |
| Info    | `var(--sce-info)`    | `text-info`    | `#0057D2`    |

### Full scales (`-50` lightest → `-900` darkest; base = no suffix)

Primary: `edison-yellow`, `edison-green`, `edison-gray`.
Neutral: `edison-black`, `edison-cool-gray`, `edison-light-gray`,
`edison-heather`, `edison-pewter`.
Accent: `goldenrod`, `kiwi`, `leaf`, `margarita`, `pacific`, `peacock`, `plum`,
`sage`, `seaglass`, `sherbet`.
Alert: `success`, `danger`, `warning`, `info`.

(For component-internal theming, the bundled `tokens.css` also defines
shadcn-style semantic variables — `--background`, `--foreground`, `--primary`,
`--border`, `--ring`, etc. — used by the Tailwind preset.)

---

## Spacing — 4px base grid

Every margin/padding/gap must land on the 4px grid. Never use off-grid values
(`13px`) or half-steps (`p-1.5` = 6px).

| Token | CSS variable            | Tailwind   | Value |
| ----- | ----------------------- | ---------- | ----- |
| 1     | `var(--sce-spacing-1)`  | `p-sce-1`  | 4px   |
| 2     | `var(--sce-spacing-2)`  | `p-sce-2`  | 8px   |
| 3     | `var(--sce-spacing-3)`  | `p-sce-3`  | 12px  |
| 4     | `var(--sce-spacing-4)`  | `p-sce-4`  | 16px  |
| 5     | `var(--sce-spacing-5)`  | `p-sce-5`  | 20px  |
| 6     | `var(--sce-spacing-6)`  | `p-sce-6`  | 24px  |
| 8     | `var(--sce-spacing-8)`  | `p-sce-8`  | 32px  |
| 10    | `var(--sce-spacing-10)` | `p-sce-10` | 40px  |
| 12    | `var(--sce-spacing-12)` | `p-sce-12` | 48px  |
| 16    | `var(--sce-spacing-16)` | `p-sce-16` | 64px  |

---

## Typography

Family is **Open Sans** (`var(--sce-font-sans)` / `font-sans`). Never override it.
Use the named sizes; never an arbitrary font size.

| Style    | CSS variable                    | Tailwind        | Size / line-height   | Weight  |
| -------- | ------------------------------- | --------------- | -------------------- | ------- |
| H1       | `var(--sce-font-size-h1)`       | `text-h1`       | 40 / 48 (+3px track) | 700     |
| H2       | `var(--sce-font-size-h2)`       | `text-h2`       | 24 / 32              | 700     |
| H3       | `var(--sce-font-size-h3)`       | `text-h3`       | 20 / 28              | 600     |
| H4       | `var(--sce-font-size-h4)`       | `text-h4`       | 18 / 26              | 600     |
| H5       | `var(--sce-font-size-h5)`       | `text-h5`       | 16 / 24              | 600     |
| Subtitle | `var(--sce-font-size-subtitle)` | `text-subtitle` | 18 / 24              | 400/600 |
| Body     | `var(--sce-font-size-body)`     | `text-body`     | 16 / 24              | 400     |
| Small    | `var(--sce-font-size-sm)`       | `text-sm`       | 14 / 20              | 400     |
| Caption  | `var(--sce-font-size-caption)`  | `text-caption`  | 12 / 20              | 400     |

Scale (px): 12 → 14 → 16 → 18 → 20 → 24 → 32 → 40.

---

## Border radius

| Token | CSS variable           | Tailwind         | Value                        |
| ----- | ---------------------- | ---------------- | ---------------------------- |
| sm    | `var(--sce-radius-sm)` | `rounded-sce-sm` | 4px                          |
| md    | `var(--sce-radius-md)` | `rounded-sce-md` | 8px (buttons, inputs, cards) |
| lg    | `var(--sce-radius-lg)` | `rounded-sce-lg` | 16px                         |
| xl    | `var(--sce-radius-xl)` | `rounded-sce-xl` | 32px                         |

Don't mix rounded and sharp corners in the same component.

---

## Elevation / shadow

Use elevation to convey hierarchy (popovers, dropdowns, raised cards) — not as
decoration. Surfaces are flat by default.

| Token | CSS variable            | Tailwind         | Value                                 |
| ----- | ----------------------- | ---------------- | ------------------------------------- |
| xxs   | `var(--sce-shadow-xxs)` | `shadow-sce-xxs` | `0 4px 4px rgba(0,0,0,.25)`           |
| xs    | `var(--sce-shadow-xs)`  | `shadow-sce-xs`  | `1px 2px 4px rgba(0,0,0,.10)`         |
| sm    | `var(--sce-shadow-sm)`  | `shadow-sce-sm`  | `2px 3px 10px 2px rgba(0,0,0,.15)`    |
| md    | `var(--sce-shadow-md)`  | `shadow-sce-md`  | `0 32px 64px -12px rgba(0,0,0,.14)`   |
| lg    | `var(--sce-shadow-lg)`  | `shadow-sce-lg`  | `4px 24px 28px -4px rgba(0,0,0,.08)`  |
| xl    | `var(--sce-shadow-xl)`  | `shadow-sce-xl`  | `3px 27px 51px -12px rgba(0,0,0,.18)` |

---

## Breakpoints

Mobile-first. Override upward at each breakpoint.

| Token | Min width |
| ----- | --------- |
| sm    | 600px     |
| md    | 768px     |
| lg    | 1024px    |
| xl    | 1200px    |
| 2xl   | 1441px    |

On mobile these double as adaptive thresholds (`SceBreakpoint` in `tokens.ts`):
treat ≥ `md` (768) as tablet/large layout, below as phone.

---

## Mobile (native apps)

The spacing, radius, and type scales are **identical** on mobile — the numbers are
density-independent units (**dp** on Android, **pt** on iOS, unitless in React
Native). `SceSpacing[4]` / `SceSpacing.s4` / `SceSpacing.S4` all equal 16. Colors
ship as platform color constants (`SceColor.brand`, `Color(0xFFFED141)`, etc.).

| Concern      | Rule                                                                                                                                           |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------- |
| Touch target | Minimum tappable size **48dp/pt** (`SceTouchTarget.min`; iOS HIG 44, Android 48).                                                              |
| Safe areas   | Inset content from notches / home indicator / status bar — never hardcode offsets.                                                             |
| Font         | Bundle **Open Sans** as a font asset; reference `SceFont.family` / `sceFontFamily`.                                                            |
| Font scaling | Honor OS Dynamic Type / font scale; size from `SceFontSize.*`, don't lock sizes.                                                               |
| Elevation    | RN: spread `SceShadow.*` (iOS shadow props + Android `elevation`). Native: use the platform elevation/shadow equivalents of the shadow tokens. |
| Adaptivity   | Lay out fluidly for phone ↔ tablet and orientation changes; don't assume one width.                                                            |

The conformance checker lints `.dart`, `.swift`, `.kt/.kts`, and React Native
`.ts/.tsx` for the same color/spacing/type/radius violations as on the web.

---

## Motion

- Default transition: 200ms ease-out.
- Micro-interactions (hover/focus): 150ms.
- Respect `prefers-reduced-motion`; don't animate elements conveying critical info.

---

## Component color cues (for matching patterns you build by hand)

If you're recreating these patterns without prebuilt components, match these
exact values (all present as variables in `tokens.css`):

- **Table** header background `#00789F` (Pacific-700) with white text; row borders `#758284` (Sage-700).
- **Tooltip** background `#FFF7ED` (Sherbet-50, warm — not white).
- **Primary button** Edison-Yellow with black, bold, uppercase label.
- **Footer legal bar** background `var(--sce-text-black)` `#070A0D`, white text.
