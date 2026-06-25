---
description: 'Build and verify pixel-perfect UI that conforms to SCE Design System 1.7 — on the WEB (React, Next, Vue, Svelte, plain HTML/CSS, Django/Jinja, Rails, etc.) AND in MOBILE APPS (React Native, Flutter, SwiftUI/UIKit, Jetpack Compose). Self-contained: bundles the design tokens (web CSS + native token files) and a guardrail checker; no package install or external dependency. USE FOR: applying SCE design tokens (color/spacing/type/radius/shadow/font), enforcing the 4px grid and type scale, mobile touch-target/safe-area rules, catching hardcoded colors and off-token values across web and native source, and reviewing generated UI for design-system conformance. Invoke whenever building or reviewing web or mobile UI that must match the SCE design system.'
license: Proprietary
metadata:
    github-path: skills/use-sce-ui-design-md
    github-ref: refs/heads/main
    github-repo: https://github.com/EdisonInternational/sce-ui
    github-tree-sha: 04fa7e3f2a4d442a24aa54ea741bab844359eb49
name: sce-design-ui
---
# Pixel-Perfect UI — SCE Design System 1.7

Build UI that matches **SCE Design System 1.7 exactly**, in **any technology
stack**, and prove it with the bundled guardrail checker.

This skill is **self-contained**: every design token and tool ships inside this
folder. There is **nothing to install**, no package to import, and no dependency
on any external repo or file. Copy this folder into any project — **web** (React,
Next.js, Vue, Svelte, Astro, plain HTML/CSS, Django/Jinja, Rails, PHP) or
**mobile** (React Native, Flutter, SwiftUI/UIKit, Jetpack Compose) — and it works.

> **One exception — the Open Sans font is not bundled.** `tokens.css` pulls
> Open Sans from Google Fonts via an `@import` by default, so the font (and only
> the font) is fetched from the network at runtime. This is the single external
> dependency. To be fully offline/self-contained, self-host Open Sans with a
> local `@font-face` (or bundle the font files in a mobile app) and drop the
> Google Fonts `@import`. The family must stay Open Sans either way.

## What's in this skill

| File                                | Purpose                                                                                                                  |
| ----------------------------------- | ------------------------------------------------------------------------------------------------------------------------ |
| `assets/tokens.css`                 | **Every token as CSS variables** (`--sce-*`). Web / any CSS stack.                                                       |
| `assets/components.css`             | **Reusable, token-only component classes** (header, hero, cards, buttons, badges, form, callouts). Framework-free.       |
| `assets/tailwind.preset.js`         | Optional Tailwind preset (named utilities like `bg-brand`).                                                              |
| `assets/tokens.ts`                  | **Mobile tokens for React Native** (and any JS/TS mobile stack).                                                         |
| `assets/tokens.dart`                | **Mobile tokens for Flutter** (`SceColors`, `SceSpacing`, …).                                                            |
| `assets/Tokens.swift`               | **Mobile tokens for SwiftUI / UIKit** (`SceColor`, `SceSpacing`, …).                                                     |
| `assets/Tokens.kt`                  | **Mobile tokens for Jetpack Compose** (`SceColor`, `SceSpacing`, …).                                                     |
| `assets/brand/`                     | **Brand SVGs** — logos, tagline, avatar placeholder, divider.                                                            |
| `assets/icons/`                     | **UI icon set** (bolt, users, clock, map-pin, search, user, alert-triangle, crosshair) — `currentColor`, inline + tint.  |
| `reference/tokens.json`             | Machine-readable tokens — the single source of truth.                                                                    |
| `reference/tokens.md`               | Human lookup: design intent → CSS variable / utility / native token.                                                     |
| `reference/patterns.md`             | **Component recipes** — HTML for header, hero, stat cards, buttons, badges, forms, callouts, plus a full assembled page. |
| `examples/outage-center.html`       | **Runnable example** — the full Outage Center page; open it in a browser as-is.                                          |
| `scripts/check-sce-conformance.mjs` | Guardrail checker (Node) — lints web **and** mobile source.                                                              |
| `scripts/check_sce_conformance.py`  | Same checker (Python). Use whichever runtime you have.                                                                   |
| `scripts/gen-mobile-tokens.mjs`     | Regenerates the four native token files from `tokens.json`.                                                              |

The native token files are **generated from `tokens.json`**, so they always
carry the exact same values as the web tokens. If you ever edit `tokens.json`,
run `node scripts/gen-mobile-tokens.mjs` to refresh them.

Everything the skill references lives inside this folder — including the brand
images. Nothing is fetched at runtime (the one exception is the optional Google
Fonts `@import` for Open Sans in `tokens.css`, which you can self-host).

---

## The loop (do this every time)

1. **Plan** the screen against the tokens — pick the exact color, spacing, type,
   radius, and shadow tokens for every element before writing markup.
2. **Build with tokens only.** Every color, space, font size, radius, shadow, and
   font comes from a token (see [reference/tokens.md](reference/tokens.md)). Never
   type a raw `#hex`, `rgb()`, `hsl()`, or off-scale `px`.
3. **Run the checker** on the files you changed (mandatory — see below).
4. **Fix every error.** Re-run until clean. Fix warnings too, or suppress them
   with a one-line justification.
5. Only then is the UI "done."

> **Guardrail rule: never report UI work as complete until the conformance
> checker passes with zero errors on the files you changed.**

---

## Step 0 — Pick the archetype: external-facing vs internal

Before planning a screen, decide which kind of app you're building. **Both
archetypes obey the same non-negotiable contract** (tokens, grid, type, radius,
focus — see below); they differ only in **how much the composition and accent
may vary**. If you're unsure which it is, ask — don't assume internal.

|              | **External-facing** (customers, public, partners)                                                                           | **Internal** (employee tools, admin, ops dashboards)                    |
| ------------ | --------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------- |
| Examples     | Outage Center, billing portal, enrollment, marketing                                                                        | Field-ops console, internal admin, analytics dashboard, support tooling |
| Header / nav | **Standard SCE header**, primary logo, public nav pattern                                                                   | Free to adapt (left rail, compact top bar, app-specific nav)            |
| Logo         | **Primary `logo.svg`** (or `logo-light.svg` on dark) — always present                                                       | Any approved logo variant; may be a compact mark in a dense chrome      |
| Lead accent  | **Brand yellow** (`--sce-accent` default) — don't re-theme                                                                  | May lead with another on-brand family via a `.sce-theme--*` class       |
| Layout       | Use the bundled components + brand chrome; **composition still adapts to the app's job** (not a forced Outage-Center clone) | Full layout freedom — dashboards, master-detail, dense tables, wizards  |
| Footer       | Standard SCE legal/footer treatment                                                                                         | Optional / app-appropriate                                              |
| Goal         | **Brand consistency** — looks unmistakably like public SCE                                                                  | **Purpose-built** — varied, as long as it still reads as SCE            |

> **External ≠ pixel-clone of the example.** External apps must keep the SCE
> header, primary logo, yellow lead accent, and footer so they're recognizably
> public-SCE — but the page composition (which sections, what order, table vs.
> cards, etc.) still fits _this_ app. Reach for the [examples/outage-center.html](examples/outage-center.html)
> structure as a strong starting point, not a mandate.
>
> **Internal apps get real design latitude.** Vary layout freely and lead with a
> different accent family (Pacific, Peacock, Plum, Seaglass…) — see
> [Accent themes](#accent-themes-lead-with-a-different-on-brand-family). The
> brand guardrails (the seven non-negotiable rules) and the conformance checker
> still apply unchanged. Freedom is in _composition and accent_, never in
> breaking a token rule.

---

## Accent themes (lead with a different on-brand family)

The components lead their emphasis (active-nav underline, hero gradient wash,
the rule before an H1) with a single hook, **`--sce-accent`**, which defaults to
**brand yellow**. So external apps and anything that doesn't opt in look exactly
as before.

**Internal apps** may lead with a different on-brand accent by adding one class
to the `.sce-app` element — no per-element overrides needed:

```html
<body class="sce-app sce-theme--pacific">
  …
</body>
<!-- ocean blue lead accent -->
```

Bundled presets (in `assets/components.css`): `sce-theme--pacific`,
`sce-theme--peacock`, `sce-theme--plum`, `sce-theme--seaglass`. Need another
family? Set the three vars on your own scope to any accent scale from
`tokens.css` — they still resolve to tokens, so the checker stays green:

```css
.sce-app {
  /* lead with kiwi */
  --sce-accent: var(--sce-kiwi-600);
  --sce-accent-strong: var(--sce-kiwi-700);
  --sce-accent-soft: var(--sce-kiwi-50);
}
```

> **What never re-themes:** status colors (success/danger/warning/info stay
> semantic) and the **primary CTA** (`.sce-btn--primary` stays Edison-Yellow —
> the signature SCE action). Re-theme the _lead accent_, not the alarm bells or
> the headline button.

---

## What's fixed vs. what's yours (design freedom)

The design system constrains the **look of the atoms**, not the **shape of the
page**. Conformance is about tokens and a handful of rules — it says nothing
about layout. So every screen should look like it belongs to SCE, but **no two
screens have to look the same**. Vary the composition freely; keep the contract.

**Fixed — always (this is all the checker enforces):**

- **Color** comes from tokens (`var(--sce-*)`) — never a raw `#hex`/`rgb()`/`hsl()`.
- **Spacing** is on the 4px grid (`--sce-spacing-*`).
- **Type** uses the scale (12·14·16·18·20·24·32·40); **Open Sans only — loaded and applied** (don't import another webfont); H1 is the only tracked heading.
- **Radius** ∈ {4, 8, 16, 32}; **elevation** from `--sce-shadow-*`.
- **Focus** stays visible (WCAG 2.4.7); contrast meets AA.

**Yours — vary it for every app (the checker never touches these):**

- **Page layout & structure** — single column, sidebar-left, sidebar-right,
  centered narrow form, dashboard grid, split-screen, wizard/stepper, tabs,
  accordion, master–detail. Don't default to "hero → 4 stat cards → 2-col form →
  table → footer" just because the example does.
- **Hero / header treatment** — full-bleed banner, compact title bar, image or
  gradient background, breadcrumb + title, or no hero at all.
- **Navigation** — top nav, left rail, bottom tab bar (mobile), segmented
  controls, stepper.
- **Composition** — how many cards, what order, card vs. plain section vs.
  list vs. table; whether data is a table, cards, a timeline, or a map.
- **Density & rhythm** — pick different (but on-grid) spacing steps and section
  sizes per app so a dense admin tool and an airy public form feel distinct.
- **Color emphasis** — the palette is wide (pacific, peacock, plum, kiwi,
  goldenrod, sherbet, seaglass…). Lead with a different accent family per app
  for an on-brand-but-distinct feel — brand yellow need not be the hero of
  every page. (Keep status colors semantic.)
- **Motion, empty states, micro-interactions, illustration** — all yours.

> Rule of thumb: if a choice isn't one of the five fixed items above, you're
> free to design it. Reach for a layout that fits **this** app's job — then
> express it with tokens.

---

## Use the tokens in a web stack

On the web the tokens are plain **CSS custom properties**. Load
`assets/tokens.css` once, then reference `var(--sce-*)`. (Building a mobile app?
Jump to [Use the tokens in a mobile app](#use-the-tokens-in-a-mobile-app).)

**Plain CSS / SCSS / LESS**

```css
@import "tokens.css";
.cta {
  background: var(--sce-brand);
  color: var(--sce-edison-black-500);
  padding: var(--sce-spacing-4); /* 16px */
  border-radius: var(--sce-radius-md); /* 8px */
  font-size: var(--sce-font-size-body);
  box-shadow: var(--sce-shadow-xs);
}
```

**React / Next / Vue / Svelte (inline or CSS modules)**

```jsx
<button style={{ background: "var(--sce-brand)", padding: "var(--sce-spacing-4)" }}>Pay</button>
```

**Server-rendered templates (Django / Jinja / ERB / Blade / Handlebars)**

```html
<link rel="stylesheet" href="/static/tokens.css" />
<div style="color: var(--sce-text-primary); padding: var(--sce-spacing-6)">…</div>
```

**Tailwind projects (optional convenience).** Use the bundled preset for named
utilities (`bg-brand`, `text-edison-black`, `p-sce-4`, `rounded-sce-md`,
`shadow-sce-xs`, `text-h1`). Point your Tailwind config at
`assets/tailwind.preset.js` and load `assets/tokens.css` for the CSS variables
the preset references.

**Any other language.** Read `reference/tokens.json` to get every value
programmatically (color scales, spacing, type scale, radii, shadows).

> **Font (non-negotiable):** the typeface is **Open Sans**, and it must be
> _loaded_ so text actually renders in it — not silently falling back to a
> system font. `tokens.css` loads it from Google Fonts by default; you may swap
> that for a self-hosted `@font-face` or an HTML `<link>`, but the family stays
> Open Sans. Apply it everywhere via `var(--sce-font-sans)`. **Do not introduce
> a different typeface unless the user explicitly requests it** — the checker
> flags any non-brand `font-family` or imported webfont as an error. The tokens
> themselves don't depend on the network.

---

## Build pages from components (web)

Don't hand-roll each element from raw tokens — compose pages from the bundled
**component classes** in `assets/components.css`. They're framework-free (plain
class names on `var(--sce-*)`), so they drop into HTML, Django/Jinja, Rails, PHP,
or any JS framework. Load them after the tokens:

```html
<link rel="stylesheet" href="tokens.css" />
<link rel="stylesheet" href="components.css" />
<body class="sce-app">
  …
</body>
```

> **The components are building blocks, not a fixed template.** Treat the
> `examples/outage-center.html` page and the recipes in `patterns.md` as **one**
> way to assemble them — not the way. Use the parts you need, in the order and
> layout **this** app calls for, and skip the ones you don't. It's expected (and
> encouraged) to:
>
> - **Recompose** — rearrange, drop, or repeat blocks; a page needn't have a
>   hero, four stat cards, and a table just because the example does.
> - **Restyle within tokens** — give a component a different accent, surface,
>   border, or shadow by swapping which `var(--sce-*)` it uses.
> - **Add new component classes** to `components.css` for patterns the set
>   doesn't cover (tables, footers, tabs, steppers, option cards, chips…) —
>   built only on `var(--sce-*)` so they pass the checker by construction.
>
> The goal is variety within the system: each app should feel purpose-built,
> while every color/space/type value still traces back to a token.

The set covers the common building blocks — app header + nav (active-tab
underline, avatar with notification count), page hero, metric/stat cards,
primary/outline buttons, status badges, form fields (required markers, helper
text), and info/caution callouts:

```html
<article class="sce-card sce-stat-card">
  <div class="sce-stat-card__head">
    <span class="sce-stat-card__icon"><!-- inline svg --></span>
    <span class="sce-stat-card__label">Active Outages</span>
  </div>
  <div class="sce-stat-card__value">6</div>
  <p class="sce-stat-card__sub">Across your service area</p>
  <a class="sce-btn sce-btn--outline sce-btn--block" href="/outages">View details</a>
</article>
```

**[reference/patterns.md](reference/patterns.md)** has the recipe for every
component — plus one complete assembled **Outage Center** page (header → hero →
stat-card row → report form + sidebar callouts) as **a worked example, not a
required layout**. Copy it to learn the parts, then recompose into whatever
structure fits the app you're building. The same page ships runnable at
**[examples/outage-center.html](examples/outage-center.html)** — open it in a
browser to see the components in action. Because the classes only reference
tokens, pages built this way pass the conformance checker by construction.
Extend the system by adding new `var(--sce-*)`-only rules to `components.css` —
never reach for a raw value.

---

## Use the tokens in a mobile app

Mobile apps don't have CSS variables, so the same tokens ship as **native
constants** — one file per platform, all generated from the same `tokens.json`.
Copy the file your app needs into the project and import it. Spacing, radius, and
type values are plain numbers in **density-independent units** (dp on Android,
pt on iOS); the platform scales them per device, so use the raw numbers.

**React Native** — `assets/tokens.ts`

```tsx
import { SceColor, SceSpacing, SceRadius, SceFontSize, SceShadow } from "./tokens"

;<Pressable
  style={{
    backgroundColor: SceColor.brand,
    paddingVertical: SceSpacing[3], // 12
    paddingHorizontal: SceSpacing[4], // 16
    borderRadius: SceRadius.md, // 8
    minHeight: 48, // SceTouchTarget.min
    ...SceShadow.xs, // iOS shadow + Android elevation
  }}
>
  <Text style={{ color: SceColor.brandForeground, fontSize: SceFontSize.body }}>Pay</Text>
</Pressable>
```

**Flutter** — `assets/tokens.dart`

```dart
Container(
  padding: const EdgeInsets.symmetric(horizontal: SceSpacing.s4, vertical: SceSpacing.s3),
  decoration: BoxDecoration(
    color: SceColors.brand,
    borderRadius: BorderRadius.circular(SceRadius.md),
  ),
  child: const Text('Pay', style: TextStyle(fontSize: SceFontSize.body, fontFamily: sceFontFamily)),
)
```

**SwiftUI** — `assets/Tokens.swift`

```swift
Text("Pay")
  .font(.system(size: SceFontSize.body))
  .padding(.vertical, SceSpacing.s3)
  .padding(.horizontal, SceSpacing.s4)
  .frame(minHeight: SceTouchTarget.min)            // 48
  .background(SceColor.brand)
  .cornerRadius(SceRadius.md)
```

**Jetpack Compose** — `assets/Tokens.kt`

```kotlin
Box(
  Modifier
    .background(SceColor.Brand, RoundedCornerShape(SceRadius.Md))
    .padding(horizontal = SceSpacing.S4, vertical = SceSpacing.S3)
    .heightIn(min = SceTouchTarget.Min)            // 48.dp
) { Text("Pay", fontSize = SceFontSize.Body, color = SceColor.BrandForeground) }
```

**Native iOS / Android (non-cross-platform).** The same files work in UIKit
(`Tokens.swift`) and any Kotlin/Compose Android module (`Tokens.kt`). For Kotlin
XML themes or other languages, read `reference/tokens.json` for the raw values.

> **Mobile must-dos** (beyond the shared token rules):
>
> - **Touch targets ≥ 48dp/pt** (iOS HIG 44pt, Android Material 48dp — use `SceTouchTarget.min` = 48). Don't ship taps smaller than this.
> - **Respect safe areas / notches** — use `SafeAreaView` (RN), `SafeArea` (Flutter), `.safeAreaInset`/safe-area layout (SwiftUI), `WindowInsets` (Compose). Never hardcode status-bar or home-indicator offsets.
> - **Bundle Open Sans** as a font asset (link it in `Info.plist` / `pubspec.yaml` / `res/font` / native font linking) — the token files name the family but the font files must ship with the app.
> - **Dynamic Type / font scaling** — let OS text scaling apply; size from `SceFontSize.*`, don't lock font sizes against accessibility scaling.

---

## Brand assets

The brand images ship inside the skill at `assets/brand/` — all self-contained
SVGs (no external links). Copy them into your project's static/public folder and
reference by path; they work in any stack (`<img>`, CSS `background`, React/Vue
`<img src>`, template includes, etc.).

| File                     | Use                                                                                |
| ------------------------ | ---------------------------------------------------------------------------------- |
| `logo.svg`               | **Primary SCE logo** — default, on light backgrounds.                              |
| `logo-light.svg`         | Light/white logo — on dark, colored, or photo backgrounds.                         |
| `logo-dark.svg`          | Dark monochrome logo — on light backgrounds that need a flat, single-color mark.   |
| `tagline.svg`            | Logo lockup with tagline — splash / login / marketing headers, where there's room. |
| `avatar-placeholder.svg` | Default user avatar.                                                               |
| `divider.svg`            | Decorative divider mark.                                                           |

**Which logo — pick by the background it sits on, not by app type:**

- **Light surface** (`--sce-surface-*`, white/near-white header) → `logo.svg` (primary). This is the default.
- **Dark / colored / photographic background** (a dark app bar, a hero photo, a colored top rail) → `logo-light.svg`. Never place the primary logo on a dark or busy background.
- **Need a flat single-color mark** on a light surface (dense chrome, print, watermark) → `logo-dark.svg`.
- **Splash / login / marketing lockup** with breathing room → `tagline.svg`.

> The choice is driven by **contrast against the background**, so the wordmark
> always stays legible — that's a brand guardrail. External-facing apps lead
> with the **primary** logo in a standard SCE header; internal apps may use a
> compact variant but must still pick the one that contrasts with its surface.

```html
<!-- light header (default) -->
<img src="/static/brand/logo.svg" alt="Southern California Edison" height="40" />
<!-- dark app bar / photo hero -->
<img src="/static/brand/logo-light.svg" alt="Southern California Edison" height="40" />
```

Because they're SVGs, they scale crisply and inherit/keep brand colors. The
conformance checker skips `.svg` by default (icons/logos legitimately bake in
brand colors); lint them explicitly with `--ext svg` if you ever need to.

---

## Running the guardrail checker

The checker is **stack-agnostic** — it lints web source (CSS, HTML, JSX/TSX, Vue,
Svelte, Astro, PHP, Python, Ruby/ERB, templates) **and mobile source**: React
Native (`.tsx/.jsx/.ts/.js`), Flutter (`.dart`), SwiftUI/UIKit (`.swift`), and
Jetpack Compose (`.kt/.kts`). It reads the bundled `reference/tokens.json`, so it
always checks against the real token set. Use **either** runtime:

```bash
# Node (no dependencies)
node scripts/check-sce-conformance.mjs path/to/your/ui

# Python (standard library only)
python3 scripts/check_sce_conformance.py path/to/your/ui
```

Pass files, directories, or globs. Exit code `0` = conformant, `1` = violations.

```bash
node scripts/check-sce-conformance.mjs "src/**/*.{css,tsx,vue}"
python3 scripts/check_sce_conformance.py templates/ --strict --json
```

What it flags (same rules in both runtimes; web **and** mobile syntax):

| Rule                 | Severity | Catches (web + mobile)                                                                                                                                                       |
| -------------------- | -------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `no-hardcoded-color` | error    | `#hex`, `rgb()`, `hsl()`, Flutter/Compose `Color(0x…)`, SwiftUI `Color(red:…)` (suggests the token)                                                                          |
| `off-scale-type`     | error    | font sizes off scale — `font-size:15px`, `text-[15px]`, RN `fontSize: 15`, Compose `fontSize = 15.sp`, SwiftUI `.system(size: 15)`                                           |
| `off-grid-spacing`   | warning  | spacing off the 4px grid — `padding:13px`, `gap-1.5`, RN `padding: 13`, Flutter `EdgeInsets.all(13)`, Compose `padding(13.dp)`, SwiftUI `.padding(13)`                       |
| `off-token-radius`   | warning  | radius not in `{4,8,16,32}` — `rounded-[13px]`, RN `borderRadius: 13`, Flutter `BorderRadius.circular(13)`, Compose `RoundedCornerShape(13.dp)`, SwiftUI `.cornerRadius(13)` |
| `off-brand-font`     | error    | a `font-family`, `font-[...]` utility, or `@import`/`<link>` webfont that isn't the brand typeface (Open Sans)                                                               |
| `no-removed-focus`   | warning  | `outline:none` / `outline-none` with no visible focus replacement                                                                                                            |

> Mobile spacing/type/radius checks target **unitless** RN numbers and native
> `.dp`/`.sp`/`pt` values on the relevant properties (padding, margin, gap,
> fontSize, borderRadius) — arbitrary `width`/`height`/positioning numbers are
> intentionally left alone.

**Escape hatch** (rare, with a reason) — add a comment containing `sce-allow` to
the line. Works as a CSS `/* */`, JS `//`, or HTML `<!-- -->` comment:

```css
.hero {
  min-height: 640px;
} /* sce-allow off-grid-spacing — full-bleed hero */
```

`sce-allow` alone suppresses all rules on the line; `sce-allow rule-a,rule-b`
suppresses only those. A hardcoded brand color is never legitimate — fix it.

---

## Non-negotiable rules (the design contract)

1. **Color tokens only.** Every color is a token (`var(--sce-*)` or a utility).
   No raw `#hex`/`rgb()`/`hsl()` — even if the literal happens to equal a token.
2. **Stay on the 4px grid.** All spacing is a `--sce-spacing-*` multiple of 4px.
3. **Use the type scale.** Sizes are 12 · 14 · 16 · 18 · 20 · 24 · 32 · 40 px
   (`--sce-font-size-*`). Only H1 carries letter-spacing (3px).
4. **Radius from tokens.** 4 · 8 · 16 · 32 px. Don't mix rounded and sharp
   corners in one component.
5. **Open Sans only — and it must actually be loaded.** The brand typeface is
   **Open Sans**; load it (the bundled `tokens.css` `@import`, a self-hosted
   `@font-face`, or an HTML `<link>`) and apply it via `var(--sce-font-sans)`.
   Never override the family, and never `@import`/`<link>` a different webfont.
   **Changing the typeface is allowed only when the user explicitly asks for it**
   — then suppress the rule on that line with `sce-allow off-brand-font` and a
   one-line reason. Don't swap fonts on your own initiative.
6. **Elevation from tokens.** Use `--sce-shadow-*` to convey hierarchy
   (popovers, raised cards) — not as decoration.
7. **Keep focus visible.** Always provide a `focus-visible` indicator; never
   remove outlines without replacing them (WCAG 2.4.7).

> These seven are the **whole** contract. Anything not on this list — layout,
> page structure, navigation pattern, which components appear and in what order,
> which accent family leads — is a **design choice you should vary per app**
> (see [What's fixed vs. what's yours](#whats-fixed-vs-whats-yours-design-freedom)).
> Same system, different screens.

---

## Token quick-reference

Most-used values. Full palette (CSS variable + Tailwind utility + hex) is in
[reference/tokens.md](reference/tokens.md); every value lives in
[assets/tokens.css](assets/tokens.css).

| Need…              | CSS variable                                    | Value                  |
| ------------------ | ----------------------------------------------- | ---------------------- |
| Brand fill         | `var(--sce-brand)`                              | `#FED141`              |
| Primary text       | `var(--sce-text-primary)`                       | `#101820`              |
| Secondary text     | `var(--sce-text-secondary)`                     | `#53565A`              |
| Link               | `var(--sce-link)`                               | `#1A76C5`              |
| Surfaces           | `var(--sce-surface-primary/secondary/tertiary)` | `#FFF/#FAFAFA/#F2F2F2` |
| Status             | `var(--sce-success/danger/warning/info)`        | —                      |
| Spacing (4px grid) | `var(--sce-spacing-2/4/6/8)`                    | `8/16/24/32px`         |
| Type               | `var(--sce-font-size-h1…caption)`               | `40…12px`              |
| Radius             | `var(--sce-radius-md)`                          | `8px`                  |
| Shadow             | `var(--sce-shadow-xs/sm)`                       | —                      |
| Font               | `var(--sce-font-sans)`                          | Open Sans              |

---

## Pixel-perfect review checklist

Before declaring a screen done, confirm:

- [ ] Conformance checker passes with **0 errors** on changed files.
- [ ] Colors are tokens — no `#hex`/`rgb()`/`hsl()` anywhere.
- [ ] All spacing on the 4px grid via `--sce-spacing-*` (no off-grid px, no `.5` steps).
- [ ] Type uses scale tokens; Open Sans family; H1 is the only tracked heading.
- [ ] Radius/shadow use tokens; corners aren't mixed rounded/sharp.
- [ ] Every interactive element keeps a visible focus indicator.
- [ ] Color contrast meets WCAG AA (4.5:1 text, 3:1 large text).
- [ ] Layout is responsive (mobile-first; breakpoints 600/768/1024/1200/1441).

**Mobile apps — also confirm:**

- [ ] Spacing/type/radius come from the native token files (`SceSpacing`, `SceFontSize`, `SceRadius`) — no raw numbers or `Color(0x…)` literals.
- [ ] Tappable controls are **≥ 48dp/pt** (`SceTouchTarget.min`).
- [ ] Content respects **safe areas / notches** (SafeAreaView, SafeArea, safe-area insets, WindowInsets) — no hardcoded status-bar offsets.
- [ ] Open Sans is bundled and applied; text honors OS Dynamic Type / font scaling.
- [ ] Layout adapts across phone ↔ tablet (and orientation), not a single fixed width.

---

## Optional: wire the checker into your project

Make the guardrail run automatically — pick what fits your stack (all examples
use only files inside this skill, nothing external):

**npm script** (JS/TS projects)

```json
{ "scripts": { "lint:design": "node skills/sce-design-ui/scripts/check-sce-conformance.mjs src" } }
```

**Mobile** (point it at your native source)

```bash
# Flutter
python3 skills/sce-design-ui/scripts/check_sce_conformance.py lib
# React Native
node skills/sce-design-ui/scripts/check-sce-conformance.mjs src App.tsx
# iOS / Android
python3 skills/sce-design-ui/scripts/check_sce_conformance.py ios/MyApp app/src/main
```

**Makefile** (any project)

```make
lint-design:
	python3 skills/sce-design-ui/scripts/check_sce_conformance.py src templates lib
```

**Pre-commit / CI** — run the checker on your UI directories; it exits non-zero
on violations, failing the build. Add `--strict` to also fail on warnings.
