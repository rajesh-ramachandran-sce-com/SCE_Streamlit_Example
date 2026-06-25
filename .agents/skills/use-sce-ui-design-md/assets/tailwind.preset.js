/** @type {import('tailwindcss').Config} */

// =============================================================================
// SCE Design System 1.7 — Tailwind Preset
// Tokens sourced from Figma: SCE - Design System 1.7
// =============================================================================

const breakpoints = {
  xs: "0px",
  sm: "600px",
  md: "768px",
  lg: "1024px",
  xl: "1200px",
  "2xl": "1441px",
}

export default {
  darkMode: ["class"],
  theme: {
    screens: breakpoints,
    fontFamily: {
      // SCE Design System primary typeface: Open Sans
      sans: [
        '"Open Sans"',
        "system-ui",
        "-apple-system",
        "BlinkMacSystemFont",
        "Segoe UI",
        "Roboto",
        "sans-serif",
      ],
    },
    container: {
      center: true,
      padding: "2rem",
      screens: breakpoints,
    },
    // -------------------------------------------------------------------------
    // SCE Design System — Typography Scale (Desktop)
    // H1: 40/48 · H2: 24/32 · H3: 20/28 · H4: 18/26 · H5/H6: 16/24
    // Subtitle: 18/24 · Body/Link: 16/24 · Caption: 12/20
    // -------------------------------------------------------------------------
    fontSize: {
      xs: ["12px", { lineHeight: "20px" }],
      caption: ["12px", { lineHeight: "20px" }],
      sm: ["14px", { lineHeight: "20px" }],
      body: ["16px", { lineHeight: "24px" }], // Body / H5
      base: ["16px", { lineHeight: "24px" }], // alias
      subtitle: ["18px", { lineHeight: "24px" }], // Subtitle
      md: ["18px", { lineHeight: "26px" }], // H4 alias
      h3: ["20px", { lineHeight: "28px" }], // H3
      lg: ["20px", { lineHeight: "28px" }], // alias
      h4: ["18px", { lineHeight: "26px" }],
      h5: ["16px", { lineHeight: "24px" }],
      h6: ["16px", { lineHeight: "24px" }],
      h2: ["24px", { lineHeight: "32px" }], // H2
      xl: ["24px", { lineHeight: "32px" }], // alias
      "2xl": ["32px", { lineHeight: "40px" }],
      h1: ["40px", { lineHeight: "48px", letterSpacing: "3px" }], // H1
      "3xl": ["40px", { lineHeight: "48px" }], // alias
    },
    extend: {
      // -----------------------------------------------------------------------
      // SCE Design System — Spacing Scale (4px base unit)
      // x1=4 · x2=8 · x3=12 · x4=16 · x5=20 · x6=24 · x8=32 · x10=40
      // -----------------------------------------------------------------------
      spacing: {
        "sce-1": "4px", // spacing-x1
        "sce-2": "8px", // spacing-x2
        "sce-3": "12px", // spacing-x3
        "sce-4": "16px", // spacing-x4
        "sce-5": "20px", // spacing-x5
        "sce-6": "24px", // spacing-x6
        "sce-8": "32px", // spacing-x8
        "sce-10": "40px", // spacing-x10
        "sce-12": "48px", // spacing-x12
        "sce-16": "64px", // spacing-x16
      },
      colors: {
        border: "hsl(var(--border))",
        input: "hsl(var(--input))",
        ring: "hsl(var(--ring))",
        background: "hsl(var(--background))",
        foreground: "hsl(var(--foreground))",
        primary: {
          DEFAULT: "hsl(var(--primary))",
          foreground: "hsl(var(--primary-foreground))",
        },
        secondary: {
          DEFAULT: "hsl(var(--secondary))",
          foreground: "hsl(var(--secondary-foreground))",
        },
        destructive: {
          DEFAULT: "hsl(var(--destructive))",
          foreground: "hsl(var(--destructive-foreground))",
        },
        muted: {
          DEFAULT: "hsl(var(--muted))",
          foreground: "hsl(var(--muted-foreground))",
        },
        accent: {
          DEFAULT: "hsl(var(--accent))",
          foreground: "hsl(var(--accent-foreground))",
        },
        popover: {
          DEFAULT: "hsl(var(--popover))",
          foreground: "hsl(var(--popover-foreground))",
        },
        card: {
          DEFAULT: "hsl(var(--card))",
          foreground: "hsl(var(--card-foreground))",
        },
        // Semantic Label Colors for Status Badges
        "semantic-success": "var(--semantic-label-success)",
        "semantic-error": "var(--semantic-label-error)",
        "semantic-warn": "var(--semantic-label-warn)",
        "semantic-inform": "var(--semantic-label-inform)",
        "semantic-pewter": "var(--semantic-label-pewter)",
        // Light Background Colors for Badges
        "semantic-bg-success": "var(--semantic-bg-success)",
        "semantic-bg-error": "var(--semantic-bg-error)",
        "semantic-bg-warn": "var(--semantic-bg-warn)",
        "semantic-bg-inform": "var(--semantic-bg-inform)",
        "semantic-bg-pewter": "var(--semantic-bg-pewter)",
        // Table Component Colors
        "table-header": "var(--table-header-bg)",
        "table-header-text": "var(--table-header-text)",
        "table-row-border": "var(--table-row-border)",
        "table-row-text": "var(--table-row-text)",
        // Tooltip Component Colors
        "tooltip-bg": "var(--tooltip-bg)",
        "tooltip-text": "var(--tooltip-text)",
        "tooltip-link": "var(--tooltip-link)",
        sidebar: {
          DEFAULT: "hsl(var(--sidebar-background))",
          foreground: "hsl(var(--sidebar-foreground))",
          primary: "hsl(var(--sidebar-primary))",
          "primary-foreground": "hsl(var(--sidebar-primary-foreground))",
          accent: "hsl(var(--sidebar-accent))",
          "accent-foreground": "hsl(var(--sidebar-accent-foreground))",
          border: "hsl(var(--sidebar-border))",
          ring: "hsl(var(--sidebar-ring))",
        },

        // =====================================================================
        // SCE Design System 1.7 — Color Tokens (from Figma Color Scale page)
        // =====================================================================

        // --- Primary Color Scales ---
        "edison-yellow": {
          50: "#FFFAEC",
          100: "#FFF1C4",
          200: "#FFEAA8",
          300: "#FEE080",
          400: "#FEDA67",
          500: "#FED141",
          600: "#E7BE3B",
          700: "#B4942E",
          800: "#8C7324",
          900: "#6B581B",
          DEFAULT: "#FED141",
        },
        "edison-green": {
          50: "#E6F0ED",
          100: "#B0D0C8",
          200: "#8AB9AE",
          300: "#549889",
          400: "#338572",
          500: "#00664F",
          600: "#005D48",
          700: "#004838",
          800: "#00382B",
          900: "#002B21",
          DEFAULT: "#00664F",
        },
        "edison-gray": {
          50: "#F1F1F1",
          100: "#D3D4D3",
          200: "#BDBFBE",
          300: "#9FA1A1",
          400: "#8D8F8E",
          500: "#707372",
          600: "#666968",
          700: "#505251",
          800: "#3E3F3F",
          900: "#2F3030",
          DEFAULT: "#707372",
        },

        // --- Neutral Color Scales ---
        "edison-black": {
          50: "#E7E8E9",
          100: "#B5B7BA",
          200: "#919598",
          300: "#5F646A",
          400: "#40464D",
          500: "#101820",
          600: "#0F161D",
          700: "#0B1117",
          800: "#090D12",
          900: "#070A0D",
          DEFAULT: "#101820",
        },
        "edison-cool-gray": {
          50: "#F7F7F7",
          100: "#E7E7E7",
          200: "#DBDCDC",
          300: "#CBCCCC",
          400: "#C1C2C2",
          500: "#B1B3B3",
          600: "#A1A3A3",
          700: "#7E7F7F",
          800: "#616262",
          900: "#4A4B4B",
          DEFAULT: "#B1B3B3",
        },
        "edison-light-gray": {
          50: "#FBFBFB",
          100: "#F2F2F2",
          200: "#ECECEC",
          300: "#E3E3E3",
          400: "#DDDDDD",
          500: "#D5D5D5",
          600: "#C2C2C2",
          700: "#979797",
          800: "#757575",
          900: "#595959",
          DEFAULT: "#D5D5D5",
        },
        "edison-heather": {
          50: "#FEFEFE",
          100: "#FCFCFC",
          200: "#FAFAFA",
          300: "#F8F8F8",
          400: "#F7F7F7",
          500: "#F5F5F5",
          600: "#DFDFDF",
          700: "#AEAEAE",
          800: "#878787",
          900: "#676767",
          DEFAULT: "#F5F5F5",
        },
        "edison-pewter": {
          50: "#EEEEEF",
          100: "#CACBCC",
          200: "#B0B1B3",
          300: "#8C8E90",
          400: "#75787B",
          500: "#53565A",
          600: "#4C4E52",
          700: "#3B3D40",
          800: "#2E2F32",
          900: "#232426",
          DEFAULT: "#53565A",
        },

        // --- Accent Color Scales ---
        goldenrod: {
          50: "#FEF7E9",
          100: "#FAE7BB",
          200: "#F8DC9A",
          300: "#F5CC6C",
          400: "#F3C24F",
          500: "#F0B323",
          600: "#DAA320",
          700: "#AA7F19",
          800: "#846213",
          900: "#654B0F",
          DEFAULT: "#F0B323",
        },
        kiwi: {
          50: "#F2F9E9",
          100: "#D5EBBA",
          200: "#C1E198",
          300: "#A5D36A",
          400: "#93CB4D",
          500: "#78BE20",
          600: "#6DAD1D",
          700: "#558717",
          800: "#426912",
          900: "#32500D",
          DEFAULT: "#78BE20",
        },
        leaf: {
          50: "#F0F4E8",
          100: "#CFDCB8",
          200: "#B8CB96",
          300: "#98B366",
          400: "#84A449",
          500: "#658D1B",
          600: "#5C8019",
          700: "#486413",
          800: "#384E0F",
          900: "#2A3B0B",
          DEFAULT: "#658D1B",
        },
        margarita: {
          50: "#FBFCEC",
          100: "#F1F5C5",
          200: "#EBF0A9",
          300: "#E2EA82",
          400: "#DCE569",
          500: "#D3DF44",
          600: "#C0CB3E",
          700: "#969E30",
          800: "#747B25",
          900: "#595E1D",
          DEFAULT: "#D3DF44",
        },
        pacific: {
          50: "#E6F6FC",
          100: "#B0E4F5",
          200: "#8AD7F1",
          300: "#54C5EA",
          400: "#33BAE6",
          500: "#00A9E0",
          600: "#009ACC",
          700: "#00789F",
          800: "#005D7B",
          900: "#00475E",
          DEFAULT: "#00A9E0",
        },
        peacock: {
          50: "#E6EFF0",
          100: "#B0CED1",
          200: "#8AB7BA",
          300: "#54969B",
          400: "#338187",
          500: "#006269",
          600: "#005960",
          700: "#00464B",
          800: "#00363A",
          900: "#00292C",
          DEFAULT: "#006269",
        },
        plum: {
          50: "#F1E9EE",
          100: "#D3BACB",
          200: "#BE99B2",
          300: "#A16B8E",
          400: "#8E4E79",
          500: "#722257",
          600: "#681F4F",
          700: "#51183E",
          800: "#3F1330",
          900: "#300E25",
          DEFAULT: "#722257",
        },
        sage: {
          50: "#F6F8F8",
          100: "#E3E9EA",
          200: "#D6DEDF",
          300: "#C3CFD1",
          400: "#B7C5C8",
          500: "#A5B7BA",
          600: "#96A7A9",
          700: "#758284",
          800: "#5B6566",
          900: "#454D4E",
          DEFAULT: "#A5B7BA",
        },
        seaglass: {
          50: "#F0FAFA",
          100: "#D2EEEE",
          200: "#BCE6E6",
          300: "#9DDBDB",
          400: "#8AD4D4",
          500: "#6DC9C9",
          600: "#63B7B7",
          700: "#4D8F8F",
          800: "#3C6F6F",
          900: "#2E5454",
          DEFAULT: "#6DC9C9",
        },
        sherbet: {
          50: "#FFF7ED",
          100: "#FEE7C8",
          200: "#FDDBAD",
          300: "#FCCA87",
          400: "#FCC070",
          500: "#FBB04C",
          600: "#E4A045",
          700: "#B27D36",
          800: "#8A612A",
          900: "#694A20",
          DEFAULT: "#FBB04C",
        },

        // --- Alert Color Scales ---
        success: {
          50: "#E7F2EC",
          100: "#B5D7C3",
          200: "#91C4A6",
          300: "#5FA97E",
          400: "#409865",
          500: "#107E3E",
          600: "#0F7338",
          700: "#0B592C",
          800: "#094522",
          900: "#07351A",
          DEFAULT: "#107E3E",
        },
        danger: {
          50: "#F8E6E6",
          100: "#EAB0B0",
          200: "#E08A8A",
          300: "#D15454",
          400: "#C93333",
          500: "#BB0000",
          600: "#AA0000",
          700: "#850000",
          800: "#670000",
          900: "#4F0000",
          DEFAULT: "#BB0000",
        },
        warning: {
          50: "#FCF1E7",
          100: "#F5D2B4",
          200: "#F0BC8F",
          300: "#EA9E5C",
          400: "#E58B3D",
          500: "#DF6E0C",
          600: "#CB640B",
          700: "#9E4E09",
          800: "#7B3D07",
          900: "#5E2E05",
          DEFAULT: "#DF6E0C",
        },
        info: {
          50: "#E6EEFB",
          100: "#B0CBF1",
          200: "#8AB2EA",
          300: "#548EE1",
          400: "#3379DB",
          500: "#0057D2",
          600: "#004FBF",
          700: "#003E95",
          800: "#003074",
          900: "#002558",
          DEFAULT: "#0057D2",
        },

        // --- Brand alias (maps to Edison Yellow) ---
        brand: {
          DEFAULT: "#FED141",
          foreground: "#101820",
        },

        // --- Theme surface colors ---
        surface: {
          primary: "#FFFFFF", // Background Base = Theme/Primary
          secondary: "#FAFAFA", // Background Layer 1 = Theme/Secondary
          tertiary: "#F2F2F2", // Background Layer 2 = Theme/Tertiary
        },

        // --- Text colors ---
        "text-primary": "#101820", // text/primary (edison-black-500)
        "text-secondary": "#53565A", // text/secondary (edison-pewter-500)
        "text-black": "#070A0D", // text/black (edison-black-900)

        link: "#1A76C5",
      },

      // -----------------------------------------------------------------------
      // SCE Design System — Border Radius
      // -----------------------------------------------------------------------
      borderRadius: {
        "sce-sm": "4px",
        "sce-md": "8px", // spacing-x2
        "sce-lg": "16px", // radius-md
        "sce-xl": "32px", // spacing-x8
        lg: "var(--radius)",
        md: "calc(var(--radius) - 2px)",
        sm: "calc(var(--radius) - 4px)",
      },

      // -----------------------------------------------------------------------
      // SCE Design System — Box Shadows / Elevation
      // -----------------------------------------------------------------------
      boxShadow: {
        "sce-xxs": "0px 4px 4px 0px rgba(0, 0, 0, 0.25)", // XXSmall
        "sce-xs": "1px 2px 4px 0px rgba(0, 0, 0, 0.10)", // XSmall
        "sce-sm": "2px 3px 10px 2px rgba(0, 0, 0, 0.15)", // Small
        "sce-md": "0px 32px 64px -12px rgba(0, 0, 0, 0.14)", // Medium
        "sce-lg": "4px 24px 28px -4px rgba(0, 0, 0, 0.08)", // Large
        "sce-xl": "3px 27px 51px -12px rgba(0, 0, 0, 0.18)", // XLarge
        "sce-xxl": "0px 32px 64px -12px rgba(0, 0, 0, 0.14)", // XXLarge
      },

      keyframes: {
        "accordion-down": {
          from: { height: "0" },
          to: { height: "var(--radix-accordion-content-height)" },
        },
        "accordion-up": {
          from: { height: "var(--radix-accordion-content-height)" },
          to: { height: "0" },
        },
      },
      animation: {
        "accordion-down": "accordion-down 0.2s ease-out",
        "accordion-up": "accordion-up 0.2s ease-out",
      },
    },
  },
  // Self-contained: no external plugins. (The design system optionally used
  // 'tailwindcss-animate' for extra animation utilities; the accordion keyframes
  // above are defined inline, so the core tokens work without any plugin. If you
  // want those utilities, add: plugins: [require('tailwindcss-animate')].)
  plugins: [],
}
