# SCE Design System 1.7 — Component patterns

Token-built **recipes** for the components you compose pages from — the header,
hero, metric cards, buttons, badges, forms, and callouts that make up a screen
like the **Outage Center**. Every recipe uses the reusable classes in
[../assets/components.css](../assets/components.css), which are themselves built
only on `var(--sce-*)` from [../assets/tokens.css](../assets/tokens.css). No raw
colors, no off-grid spacing — they pass the conformance checker as-is.

## Setup

Load the variables first, then the components, then your page markup:

```html
<link rel="stylesheet" href="tokens.css" />
<link rel="stylesheet" href="components.css" />
<body class="sce-app">
  …
</body>
```

**External-facing vs internal app?** Decide first — it sets how much you vary.
External apps keep the standard SCE header, primary logo, and **brand-yellow**
lead accent (the default `.sce-app`). Internal apps may lead with another
on-brand family by adding a theme class — the same recipes below pick it up with
no markup change:

```html
<body class="sce-app sce-theme--pacific">
  …
</body>
<!-- or peacock / plum / seaglass -->
```

This re-leads only the _accent_ (active-nav underline, hero wash, the H1 rule).
Status colors and the primary CTA stay fixed. See **Step 0** and **Accent
themes** in [../SKILL.md](../SKILL.md).

## Icons

A small UI icon set ships in [../assets/icons/](../assets/icons/): `bolt`,
`users`, `clock`, `map-pin`, `search`, `user`, `alert-triangle`, `crosshair`.
Each is `stroke="currentColor"`, so **inline** it into a slot and it takes the
slot's color. Tint a stat/callout icon with a `.sce-ico--*` class
(`brand` = goldenrod, `info`, `success`, `danger`, `warning`, `muted`):

```html
<span class="sce-stat-card__icon sce-ico--info">
  <svg
    xmlns="http://www.w3.org/2000/svg"
    viewBox="0 0 24 24"
    fill="none"
    stroke="currentColor"
    stroke-width="2"
    stroke-linecap="round"
    stroke-linejoin="round"
    aria-hidden="true"
  >
    <path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2" />
    <circle cx="9" cy="7" r="4" />
    <path d="M23 21v-2a4 4 0 0 0-3-3.87" />
    <path d="M16 3.13a4 4 0 0 1 0 7.75" />
  </svg>
</span>
```

> Inline SVG (not `<img src>`) is what lets the icon inherit `currentColor`. If
> you reference the file via `<img>`, it renders in its own color and the tint
> classes won't apply. Brand logos live in [../assets/brand/](../assets/brand/).

---

## Header + navigation

Brand logo, primary nav with an active-tab underline, search, and an avatar with
a notification count.

```html
<header class="sce-header">
  <div class="sce-container sce-header__inner">
    <a class="sce-header__brand" href="/"
      ><img src="brand/logo.svg" alt="Southern California Edison"
    /></a>
    <nav class="sce-nav">
      <a class="sce-nav-link" href="/residential">Residential</a>
      <a class="sce-nav-link" href="/business">Business</a>
      <a class="sce-nav-link is-active" href="/outage" aria-current="page">Outage Center</a>
    </nav>
    <div class="sce-header__actions">
      <button class="sce-icon-btn" aria-label="Search"><!-- svg --></button>
      <span class="sce-avatar"><!-- svg --><span class="sce-avatar__badge">2</span></span>
    </div>
  </div>
</header>
```

- Active tab is the only one with the yellow underline (`.is-active`).
- Nav labels are **bold body** text; the underline is `--sce-brand`.

---

## Page hero

A soft brand gradient with the yellow accent bar before the H1. H1 is the only
heading that carries letter-spacing (3px) — already baked into `.sce-hero__title`.

```html
<section class="sce-hero">
  <h1 class="sce-hero__title">Report a Power Outage</h1>
  <p class="sce-hero__subtitle">
    Let us know if your power is out. Sharing your location and a photo helps our crews respond
    faster.
  </p>
</section>
```

---

## Metric / stat cards

A responsive row of cards (`.sce-card-grid`), each with an icon + label, a big
value, supporting text, and an action button.

```html
<div class="sce-card-grid">
  <article class="sce-card sce-stat-card">
    <div class="sce-stat-card__head">
      <span class="sce-stat-card__icon sce-ico--brand"
        ><svg
          viewBox="0 0 24 24"
          fill="none"
          stroke="currentColor"
          stroke-width="2"
          stroke-linecap="round"
          stroke-linejoin="round"
        >
          <polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2" /></svg
      ></span>
      <span class="sce-stat-card__label">Active Outages</span>
    </div>
    <div class="sce-stat-card__value">6</div>
    <p class="sce-stat-card__sub">Across your service area</p>
    <a class="sce-btn sce-btn--outline sce-btn--block" href="/outages">View details</a>
  </article>
  <!-- repeat for Customers Affected (users, --info), Avg. Restoration (clock, --success), My Service (map-pin, --danger) -->
</div>
```

The **My Service** card swaps the value for a status badge and a primary action:

```html
<article class="sce-card sce-stat-card">
  <div class="sce-stat-card__head">
    <span class="sce-stat-card__icon"><!-- svg --></span>
    <span class="sce-stat-card__label">My Service</span>
  </div>
  <span class="sce-badge sce-badge--success">Power On</span>
  <p class="sce-stat-card__sub">No outages reported at your address.</p>
  <a class="sce-btn sce-btn--primary sce-btn--block" href="/report">Report an outage</a>
</article>
```

---

## Buttons

| Class                      | Use                                                       |
| -------------------------- | --------------------------------------------------------- |
| `sce-btn sce-btn--primary` | Main action. Edison-Yellow, black, **bold, uppercase**.   |
| `sce-btn sce-btn--outline` | Secondary action. White field, link-blue uppercase label. |
| add `sce-btn--block`       | Full-width (fills a card footer).                         |

```html
<button class="sce-btn sce-btn--primary">Report an outage</button>
<a class="sce-btn sce-btn--outline" href="#">Track status</a>
```

All buttons are ≥48px tall (touch target) and keep a visible focus ring.

---

## Status badges

```html
<span class="sce-badge sce-badge--success">Power On</span>
<span class="sce-badge sce-badge--danger">Outage</span>
<span class="sce-badge sce-badge--warning">Investigating</span>
<span class="sce-badge sce-badge--info">Scheduled</span>
```

Badges use the design-system semantic alert pairs (tinted background + matching
text). The red **count** bubble on the avatar is `.sce-avatar__badge`.

---

## Form (with required markers + inline caution)

```html
<section class="sce-card">
  <h2 class="sce-section-title">Report an Outage</h2>
  <p class="sce-form__intro">
    Tell us what's happening. Fields marked with <span class="sce-required">*</span> are required.
  </p>

  <div
    class="sce-callout sce-callout--warning"
    role="alert"
    style="margin-top: var(--sce-spacing-5)"
  >
    <span class="sce-callout__icon"><!-- warning svg --></span>
    <p class="sce-callout__body">
      If you see a downed power line or smell gas, leave the area immediately and call 911.
    </p>
  </div>

  <form class="sce-form" style="margin-top: var(--sce-spacing-5)">
    <div class="sce-form__grid">
      <div class="sce-field">
        <label class="sce-label" for="addr"
          >Address or location <span class="sce-required">*</span></label
        >
        <input class="sce-input" id="addr" placeholder="123 Main St, Irvine, CA" required />
      </div>
      <button class="sce-btn sce-btn--outline" type="button">Use my location</button>
      <div class="sce-field">
        <label class="sce-label" for="zip">ZIP code <span class="sce-required">*</span></label>
        <input class="sce-input" id="zip" placeholder="92604" inputmode="numeric" required />
      </div>
    </div>
    <div class="sce-field">
      <label class="sce-label" for="type"
        >What are you experiencing? <span class="sce-required">*</span></label
      >
      <select class="sce-select" id="type" required>
        <option value="" disabled selected>Select an outage type</option>
        <option>Full outage</option>
        <option>Partial outage</option>
        <option>Flickering lights</option>
      </select>
    </div>
    <button class="sce-btn sce-btn--primary" type="submit">Submit report</button>
  </form>
</section>
```

- The red asterisk is `.sce-required` (`--sce-danger`).
- `.sce-help` under a field renders caption-sized helper text.

---

## Callouts (info / caution)

```html
<!-- Neutral info card with a checklist -->
<aside class="sce-card">
  <h2 class="sce-card__title">Before you report</h2>
  <ul class="sce-list">
    <li>Check your circuit breakers and main panel first.</li>
    <li>Have your account number or service address handy.</li>
    <li>Never touch or approach a downed power line.</li>
    <li>Sign up for text alerts to track restoration progress.</li>
  </ul>
</aside>

<!-- Informational (medical baseline) -->
<aside class="sce-callout sce-callout--info">
  <div>
    <h3 class="sce-callout__title">Medical baseline customer?</h3>
    <p class="sce-callout__body">
      If you rely on electricity for medical equipment, call our priority line at
      <a class="sce-link" href="tel:18006554555">1-800-655-4555</a> for immediate assistance.
    </p>
  </div>
</aside>
```

Use `--warning` for caution (downed line / 911), `--info` for helpful context.

---

## Putting it together — the Outage Center page (one example layout)

One screen assembled from the recipes above — **a worked example, not a required
layout**. It happens to go header → hero → stat-card row → 2-column form →
footer, but that order is a choice, not a rule: recompose, drop, repeat, or
re-style blocks to fit the app you're building (see _What's fixed vs. what's
yours_ in the SKILL). This markup is conformant (token-only) — run the checker
on it to confirm. It also ships runnable at
[../examples/outage-center.html](../examples/outage-center.html) (open in a
browser as-is).

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>Outage Center — SCE</title>
    <link rel="stylesheet" href="tokens.css" />
    <link rel="stylesheet" href="components.css" />
  </head>
  <body class="sce-app">
    <header class="sce-header">
      <div class="sce-container sce-header__inner">
        <a class="sce-header__brand" href="/"
          ><img src="brand/logo.svg" alt="Southern California Edison"
        /></a>
        <nav class="sce-nav">
          <a class="sce-nav-link" href="/residential">Residential</a>
          <a class="sce-nav-link" href="/business">Business</a>
          <a class="sce-nav-link is-active" href="/outage" aria-current="page">Outage Center</a>
        </nav>
        <div class="sce-header__actions">
          <button class="sce-icon-btn" aria-label="Search">
            <svg
              viewBox="0 0 24 24"
              fill="none"
              stroke="currentColor"
              stroke-width="2"
              stroke-linecap="round"
              stroke-linejoin="round"
            >
              <circle cx="11" cy="11" r="8" />
              <line x1="21" y1="21" x2="16.65" y2="16.65" />
            </svg>
          </button>
          <span class="sce-avatar"
            ><svg
              viewBox="0 0 24 24"
              fill="none"
              stroke="currentColor"
              stroke-width="2"
              stroke-linecap="round"
              stroke-linejoin="round"
            >
              <path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2" />
              <circle cx="12" cy="7" r="4" /></svg
            ><span class="sce-avatar__badge">2</span></span
          >
        </div>
      </div>
    </header>

    <main class="sce-container sce-stack sce-section">
      <section class="sce-hero">
        <h1 class="sce-hero__title">Report a Power Outage</h1>
        <p class="sce-hero__subtitle">
          Let us know if your power is out. Sharing your location and a photo helps our crews
          respond faster.
        </p>
      </section>

      <div class="sce-card-grid">
        <article class="sce-card sce-stat-card">
          <div class="sce-stat-card__head">
            <span class="sce-stat-card__icon sce-ico--brand"
              ><svg
                viewBox="0 0 24 24"
                fill="none"
                stroke="currentColor"
                stroke-width="2"
                stroke-linecap="round"
                stroke-linejoin="round"
              >
                <polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2" /></svg></span
            ><span class="sce-stat-card__label">Active Outages</span>
          </div>
          <div class="sce-stat-card__value">6</div>
          <p class="sce-stat-card__sub">Across your service area</p>
          <a class="sce-btn sce-btn--outline sce-btn--block" href="#">View details</a>
        </article>
        <article class="sce-card sce-stat-card">
          <div class="sce-stat-card__head">
            <span class="sce-stat-card__icon sce-ico--info"
              ><svg
                viewBox="0 0 24 24"
                fill="none"
                stroke="currentColor"
                stroke-width="2"
                stroke-linecap="round"
                stroke-linejoin="round"
              >
                <path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2" />
                <circle cx="9" cy="7" r="4" />
                <path d="M23 21v-2a4 4 0 0 0-3-3.87" />
                <path d="M16 3.13a4 4 0 0 1 0 7.75" /></svg></span
            ><span class="sce-stat-card__label">Customers Affected</span>
          </div>
          <div class="sce-stat-card__value">3,207</div>
          <p class="sce-stat-card__sub">Currently without power</p>
          <a class="sce-btn sce-btn--outline sce-btn--block" href="#">Get alerts</a>
        </article>
        <article class="sce-card sce-stat-card">
          <div class="sce-stat-card__head">
            <span class="sce-stat-card__icon sce-ico--success"
              ><svg
                viewBox="0 0 24 24"
                fill="none"
                stroke="currentColor"
                stroke-width="2"
                stroke-linecap="round"
                stroke-linejoin="round"
              >
                <circle cx="12" cy="12" r="10" />
                <polyline points="12 6 12 12 16 14" /></svg></span
            ><span class="sce-stat-card__label">Avg. Restoration</span>
          </div>
          <div class="sce-stat-card__value">2h 45m</div>
          <p class="sce-stat-card__sub">Estimated time to restore</p>
          <a class="sce-btn sce-btn--outline sce-btn--block" href="#">Track status</a>
        </article>
        <article class="sce-card sce-stat-card">
          <div class="sce-stat-card__head">
            <span class="sce-stat-card__icon sce-ico--danger"
              ><svg
                viewBox="0 0 24 24"
                fill="none"
                stroke="currentColor"
                stroke-width="2"
                stroke-linecap="round"
                stroke-linejoin="round"
              >
                <path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z" />
                <circle cx="12" cy="10" r="3" /></svg></span
            ><span class="sce-stat-card__label">My Service</span>
          </div>
          <span class="sce-badge sce-badge--success">Power On</span>
          <p class="sce-stat-card__sub">No outages reported at your address.</p>
          <a class="sce-btn sce-btn--primary sce-btn--block" href="#">Report an outage</a>
        </article>
      </div>

      <div class="sce-two-col">
        <section class="sce-card">
          <h2 class="sce-section-title">Report an Outage</h2>
          <p class="sce-form__intro">
            Tell us what's happening. Fields marked with <span class="sce-required">*</span> are
            required.
          </p>
          <div
            class="sce-callout sce-callout--warning"
            role="alert"
            style="margin-top: var(--sce-spacing-5)"
          >
            <span class="sce-callout__icon"
              ><svg
                viewBox="0 0 24 24"
                fill="none"
                stroke="currentColor"
                stroke-width="2"
                stroke-linecap="round"
                stroke-linejoin="round"
              >
                <path
                  d="M10.29 3.86 1.82 18a2 2 0 0 0 1.71 3h16.94a2 2 0 0 0 1.71-3L13.71 3.86a2 2 0 0 0-3.42 0z"
                />
                <line x1="12" y1="9" x2="12" y2="13" />
                <line x1="12" y1="17" x2="12.01" y2="17" /></svg
            ></span>
            <p class="sce-callout__body">
              If you see a downed power line or smell gas, leave the area immediately and call 911.
            </p>
          </div>
          <form class="sce-form" style="margin-top: var(--sce-spacing-5)">
            <div class="sce-form__grid">
              <div class="sce-field">
                <label class="sce-label" for="addr"
                  >Address or location <span class="sce-required">*</span></label
                >
                <input class="sce-input" id="addr" placeholder="123 Main St, Irvine, CA" required />
              </div>
              <button class="sce-btn sce-btn--outline" type="button">
                <svg
                  viewBox="0 0 24 24"
                  fill="none"
                  stroke="currentColor"
                  stroke-width="2"
                  stroke-linecap="round"
                  stroke-linejoin="round"
                  width="16"
                  height="16"
                >
                  <circle cx="12" cy="12" r="10" />
                  <line x1="22" y1="12" x2="18" y2="12" />
                  <line x1="6" y1="12" x2="2" y2="12" />
                  <line x1="12" y1="6" x2="12" y2="2" />
                  <line x1="12" y1="22" x2="12" y2="18" /></svg
                >Use my location
              </button>
              <div class="sce-field">
                <label class="sce-label" for="zip"
                  >ZIP code <span class="sce-required">*</span></label
                >
                <input
                  class="sce-input"
                  id="zip"
                  placeholder="92604"
                  inputmode="numeric"
                  required
                />
              </div>
            </div>
            <div class="sce-field">
              <label class="sce-label" for="type"
                >What are you experiencing? <span class="sce-required">*</span></label
              >
              <select class="sce-select" id="type" required>
                <option value="" disabled selected>Select an outage type</option>
                <option>Full outage</option>
                <option>Partial outage</option>
                <option>Flickering lights</option>
              </select>
            </div>
            <button class="sce-btn sce-btn--primary" type="submit">Submit report</button>
          </form>
        </section>

        <div class="sce-stack">
          <aside class="sce-card">
            <h2 class="sce-card__title">Before you report</h2>
            <ul class="sce-list">
              <li>Check your circuit breakers and main panel first.</li>
              <li>Have your account number or service address handy.</li>
              <li>Never touch or approach a downed power line.</li>
              <li>Sign up for text alerts to track restoration progress.</li>
            </ul>
          </aside>
          <aside class="sce-callout sce-callout--info">
            <div>
              <h3 class="sce-callout__title">Medical baseline customer?</h3>
              <p class="sce-callout__body">
                If you rely on electricity for medical equipment, call our priority line at
                <a class="sce-link" href="tel:18006554555">1-800-655-4555</a> for immediate
                assistance.
              </p>
            </div>
          </aside>
        </div>
      </div>
    </main>
  </body>
</html>
```

> Run the checker on your page to keep it conformant:
> `node scripts/check-sce-conformance.mjs outage-center.html`
