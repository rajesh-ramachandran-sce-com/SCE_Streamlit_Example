---
description: 'Install and configure @EdisonInternational/sce-ui in a React + Tailwind project. USE FOR: first-time setup, auth, .npmrc, Tailwind preset, and style imports. Automatically invoked when the user asks to install sce-ui or set up the SCE design system.'
license: Proprietary
metadata:
    github-path: skills/install-sce-ui
    github-ref: refs/tags/v0.4.4
    github-repo: https://github.com/EdisonInternational/sce-ui
    github-tree-sha: 0a0baa888cdf18aff956d2e030018edd72888abe
name: install-sce-ui
---
# Install sce-ui via npm (GitHub Packages)

This skill installs `@EdisonInternational/sce-ui` from GitHub Packages using `gh` CLI authentication. No manual PAT creation needed.

## 1. Authenticate with GitHub Packages

Tell the user to run these commands **themselves in their terminal** — do NOT run them programmatically or extract tokens:

> Run this in your terminal to add the `read:packages` scope to your GitHub CLI login:
>
> ```bash
> gh auth refresh --scopes read:packages
> ```
>
> This opens a browser window to re-authorize. Once approved, your `gh` CLI can read GitHub Packages.

If the user doesn't have `gh` CLI installed, tell them to install it first:

- **macOS**: `brew install gh` then `gh auth login`
- **Windows**: `winget install GitHub.cli` then `gh auth login`

## 2. Store the Token in Shell Environment

Tell the user to add a line to their shell config so npm can find the token automatically.

**macOS / Linux** (`~/.zshrc` or `~/.bashrc`):

```bash
export GITHUB_PACKAGES_TOKEN=$(gh auth token)
```

Then reload: `source ~/.zshrc`

**Windows** (PowerShell profile at `$PROFILE`):

```powershell
$env:GITHUB_PACKAGES_TOKEN = (gh auth token)
```

Or set it permanently via System Settings → Environment Variables.

> **Tip**: Using `$(gh auth token)` means the token stays fresh — when `gh auth` refreshes, npm picks it up automatically. No manual PAT rotation needed.

**Important**: The env var name is `GITHUB_PACKAGES_TOKEN` — not `GITHUB_TOKEN` (which has special meaning in GitHub Actions and could leak).

## 3. Create .npmrc

Create `.npmrc` in the project root:

```
@EdisonInternational:registry=https://npm.pkg.github.com
//npm.pkg.github.com/:_authToken=${GITHUB_PACKAGES_TOKEN}
```

This references the env var — **no plaintext token in the file**. The `.npmrc` is safe to commit so the team shares the registry config.

## 4. Install the Package

```bash
npm install @EdisonInternational/sce-ui
```

This auto-installs peer dependencies: `tailwindcss@3`, `postcss`, and `autoprefixer`.

> **Important:** If you already have `tailwindcss@4` or `@tailwindcss/vite` installed, remove them first: `npm uninstall tailwindcss @tailwindcss/vite`

## 5. Configure PostCSS

Create `postcss.config.cjs` in the project root:

```js
module.exports = {
  plugins: {
    tailwindcss: {},
    autoprefixer: {},
  },
}
```

> **Note:** Use `.cjs` (not `.js`) because Vite projects set `"type": "module"` in `package.json`, which makes `.js` files ESM. These configs use `module.exports` (CommonJS), so they need the `.cjs` extension.

## 6. Configure Tailwind CSS

Create `tailwind.config.cjs` in the project root:

```js
const sceUIPreset = require("@EdisonInternational/sce-ui/tailwind.preset")

/** @type {import('tailwindcss').Config} */
module.exports = {
  presets: [sceUIPreset],
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
    "./node_modules/@EdisonInternational/sce-ui/dist/**/*.js",
  ],
  theme: {
    extend: {},
  },
}
```

> **Note:** Use `require()` (CommonJS) — not `import`. Tailwind v3 configs are loaded via CJS by PostCSS.

## 7. Import Styles

In the app's main CSS file (e.g. `src/index.css`):

```css
@import "@EdisonInternational/sce-ui/styles.css";

@tailwind base;
@tailwind components;
@tailwind utilities;
```

The `@import` must come **before** the `@tailwind` directives.

## 8. Use Components

```tsx
import { Button, Card, CardHeader, CardTitle, CardContent } from "@EdisonInternational/sce-ui"

export function MyPage() {
  return (
    <Card>
      <CardHeader>
        <CardTitle>Hello SCE</CardTitle>
      </CardHeader>
      <CardContent>
        <Button>Get Started</Button>
      </CardContent>
    </Card>
  )
}
```

## Security Rules

- **NEVER** run `gh auth token`, `gh auth refresh`, or read tokens programmatically — the user does this themselves.
- **NEVER** write a plaintext token into any file. Always use `${GITHUB_PACKAGES_TOKEN}` env var reference in `.npmrc`.
- **NEVER** echo, print, or log tokens in terminal output.
- If the user accidentally pastes a token in chat, warn them to revoke it immediately at https://github.com/settings/tokens.

## Troubleshooting

| Problem                                          | Solution                                                                                                                                        |
| ------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------- |
| `403 Forbidden` during npm install               | Token lacks `read:packages` scope. User should run `gh auth refresh --scopes read:packages` and reload their shell.                             |
| `401 Unauthorized` during npm install            | Token missing or expired. User should check `echo $GITHUB_PACKAGES_TOKEN` is non-empty. If empty, reload shell or re-run `gh auth login`.       |
| `Module not found` after install                 | Check `.npmrc` exists in project root with the `@EdisonInternational` registry line.                                                            |
| Tailwind classes not applied                     | Check that `content` in tailwind config includes `node_modules/@EdisonInternational/sce-ui/dist/**/*.js`.                                       |
| Missing CSS variables                            | Ensure `@import "@EdisonInternational/sce-ui/styles.css"` is at the top of the CSS file, before `@tailwind` directives.                         |
| Using Tailwind v4 / `@tailwindcss/vite`          | Not supported. Uninstall v4 packages and let sce-ui's peer deps pull in tailwindcss@3.                                                          |
| `Cannot use import statement` in tailwind.config | Use `require()` (CommonJS), not `import`. Tailwind v3 config is loaded via CJS.                                                                 |
| `module is not defined in ES module scope`       | Rename config files to `.cjs` extension (`postcss.config.cjs`, `tailwind.config.cjs`). This happens when `package.json` has `"type": "module"`. |
