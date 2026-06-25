#!/usr/bin/env node
/**
 * Generate the mobile token files from the single source of truth
 * (reference/tokens.json) so React Native, Flutter, SwiftUI, and Jetpack
 * Compose all read the exact same SCE Design System 1.7 values.
 *
 * Emits into assets/:
 *   tokens.ts      — React Native / any JS-TS mobile stack
 *   tokens.dart    — Flutter
 *   Tokens.swift   — SwiftUI / UIKit
 *   Tokens.kt      — Jetpack Compose
 *
 * Run after editing tokens.json:  node scripts/gen-mobile-tokens.mjs
 * Zero dependencies — Node 18+.
 */

import fs from "node:fs"
import path from "node:path"
import { fileURLToPath } from "node:url"

const here = path.dirname(fileURLToPath(import.meta.url))
const T = JSON.parse(fs.readFileSync(path.join(here, "..", "reference", "tokens.json"), "utf8"))
const ASSETS = path.join(here, "..", "assets")

// ---- naming helpers --------------------------------------------------------
const camel = (s) => s.replace(/-([a-z0-9])/g, (_, c) => c.toUpperCase())
const pascal = (s) => {
  const c = camel(s)
  return c.charAt(0).toUpperCase() + c.slice(1)
}
const hex6 = (hex) => hex.replace("#", "").toUpperCase().slice(0, 6).padStart(6, "0")
const stepName = (k) => (k === "DEFAULT" ? "DEFAULT" : k)

// Flatten colors into [{ group, leaf, hex }] where leaf is the sub-key
// (scale step, "DEFAULT", "primary", "foreground", or "" for a flat color).
const colorEntries = []
for (const [name, val] of Object.entries(T.colors)) {
  if (typeof val === "string") {
    colorEntries.push({ group: name, leaf: "", hex: val })
  } else {
    for (const [k, hex] of Object.entries(val))
      colorEntries.push({ group: name, leaf: stepName(k), hex })
  }
}
const groups = [...new Set(colorEntries.map((e) => e.group))]
const banner = (lang) =>
  `${lang} SCE Design System 1.7 — mobile tokens.\n${lang} Auto-generated from reference/tokens.json by scripts/gen-mobile-tokens.mjs.\n${lang} Do not edit by hand: change tokens.json and regenerate.`

// ---- spacing / radius / type scales ---------------------------------------
const spacing = Object.entries(T.spacing).map(([k, v]) => [k.replace("sce-", ""), parseFloat(v)])
const radius = Object.entries(T.radius).map(([k, v]) => [k.replace("sce-", ""), parseFloat(v)])
const fontSizes = Object.entries(T.fontSizes).map(([k, v]) => [
  k,
  parseFloat(v.size),
  parseFloat(v.lineHeight),
])
// dedupe font-size keys to the named roles devs reach for
const TYPE_ROLES = ["caption", "sm", "body", "subtitle", "h5", "h4", "h3", "h2", "h1"]
const typeRoles = TYPE_ROLES.map((r) => {
  const fs2 = T.fontSizes[r]
  return [r, parseFloat(fs2.size), parseFloat(fs2.lineHeight)]
})

// ============================================================================
// React Native (tokens.ts)
// ============================================================================
function genTS() {
  const L = []
  L.push(
    `/**\n * SCE Design System 1.7 — tokens for React Native (and any JS/TS mobile stack).\n * Auto-generated from reference/tokens.json — do not edit by hand.\n *\n * Numbers are density-independent units (dp on Android, pt on iOS). React\n * Native scales them per device, so pass the raw numbers straight to styles.\n * Bundle the "Open Sans" font and reference SceFont.family.\n */\n`
  )
  // colors
  L.push("export const SceColor = {")
  for (const g of groups) {
    const items = colorEntries.filter((e) => e.group === g)
    if (items.length === 1 && items[0].leaf === "") {
      L.push(`  ${camel(g)}: "${items[0].hex}",`)
    } else {
      L.push(`  ${camel(g)}: {`)
      for (const it of items) {
        const key =
          it.leaf === "DEFAULT" ? "DEFAULT" : /^\d+$/.test(it.leaf) ? it.leaf : camel(it.leaf)
        L.push(`    ${/^\d+$/.test(key) ? key : `"${key}"`}: "${it.hex}",`)
      }
      L.push("  },")
    }
  }
  L.push("} as const\n")
  // spacing
  L.push("/** 4px base grid. Use these for padding / margin / gap. */")
  L.push("export const SceSpacing = {")
  for (const [k, v] of spacing) L.push(`  "${k}": ${v},`)
  L.push("} as const\n")
  L.push("export const SceRadius = {")
  for (const [k, v] of radius) L.push(`  ${k}: ${v},`)
  L.push("} as const\n")
  L.push("/** Type scale — fontSize + matching lineHeight. */")
  L.push("export const SceFontSize = {")
  for (const [k, s] of typeRoles) L.push(`  ${k}: ${s},`)
  L.push("} as const\n")
  L.push("export const SceLineHeight = {")
  for (const [k, , lh] of typeRoles) L.push(`  ${k}: ${lh},`)
  L.push("} as const\n")
  L.push("export const SceFont = {")
  L.push(`  family: "${T.fontFamilyName}",`)
  L.push(`  weight: { regular: "400", semibold: "600", bold: "700" },`)
  L.push("} as const\n")
  // shadows — RN needs iOS (shadow*) + Android (elevation)
  L.push(
    "/** Elevation presets. RN renders shadowColor/Offset/Opacity/Radius on iOS\n *  and `elevation` on Android — both are provided. */"
  )
  L.push("export const SceShadow = {")
  const shadowEl = {
    "sce-xxs": 3,
    "sce-xs": 2,
    "sce-sm": 4,
    "sce-md": 12,
    "sce-lg": 10,
    "sce-xl": 14,
    "sce-xxl": 12,
  }
  for (const [k, v] of Object.entries(T.shadow)) {
    const m = v.match(
      /(-?\d+)px\s+(-?\d+)px\s+(-?\d+)px(?:\s+-?\d+px)?\s+rgba\([^)]*?,\s*([\d.]+)\)/
    )
    const x = m ? +m[1] : 0,
      y = m ? +m[2] : 2,
      blur = m ? +m[3] : 4,
      op = m ? +m[4] : 0.1
    L.push(
      `  "${k.replace("sce-", "")}": { shadowColor: "#000000", shadowOffset: { width: ${x}, height: ${y} }, shadowOpacity: ${op}, shadowRadius: ${blur}, elevation: ${shadowEl[k] ?? 2} },`
    )
  }
  L.push("} as const\n")
  L.push(
    "/** Minimum tappable size. iOS HIG: 44pt. Android Material: 48dp. Use 48 to satisfy both. */"
  )
  L.push("export const SceTouchTarget = { min: 48, ios: 44, android: 48 } as const\n")
  L.push("export const SceBreakpoint = {")
  for (const [k, v] of Object.entries(T.breakpoints)) L.push(`  "${k}": ${parseFloat(v)},`)
  L.push("} as const")
  return L.join("\n") + "\n"
}

// ============================================================================
// Flutter (tokens.dart)
// ============================================================================
function genDart() {
  const L = []
  L.push(`// SCE Design System 1.7 — tokens for Flutter.`)
  L.push(`// Auto-generated from reference/tokens.json — do not edit by hand.`)
  L.push(`// Register "Open Sans" in pubspec.yaml and set it as the app fontFamily.\n`)
  L.push(`import 'package:flutter/widgets.dart';\n`)
  const dartColor = (hex) => `Color(0xFF${hex6(hex)})`
  L.push("/// Brand, semantic, and full-scale colors.")
  L.push("class SceColors {")
  L.push("  SceColors._();")
  for (const e of colorEntries) {
    const n =
      e.leaf === ""
        ? camel(e.group)
        : e.leaf === "DEFAULT"
          ? camel(e.group)
          : camel(e.group) + (/^\d+$/.test(e.leaf) ? e.leaf : pascal(e.leaf))
    L.push(`  static const ${n} = ${dartColor(e.hex)};`)
  }
  L.push("}\n")
  L.push("/// 4px base grid — padding / margin / gap.")
  L.push("class SceSpacing {")
  L.push("  SceSpacing._();")
  for (const [k, v] of spacing) L.push(`  static const s${k} = ${v.toFixed(1)};`)
  L.push("}\n")
  L.push("class SceRadius {")
  L.push("  SceRadius._();")
  for (const [k, v] of radius) L.push(`  static const ${k} = ${v.toFixed(1)};`)
  L.push("}\n")
  L.push("class SceFontSize {")
  L.push("  SceFontSize._();")
  for (const [k, s] of typeRoles) L.push(`  static const ${k} = ${s.toFixed(1)};`)
  L.push("}\n")
  L.push("class SceLineHeight {")
  L.push("  SceLineHeight._();")
  for (const [k, , lh] of typeRoles) L.push(`  static const ${k} = ${lh.toFixed(1)};`)
  L.push("}\n")
  L.push(`const sceFontFamily = '${T.fontFamilyName}';\n`)
  L.push("/// Minimum tappable size (logical px). iOS 44, Android 48 — use 48.")
  L.push("class SceTouchTarget {")
  L.push("  SceTouchTarget._();")
  L.push("  static const min = 48.0;")
  L.push("  static const ios = 44.0;")
  L.push("  static const android = 48.0;")
  L.push("}")
  return L.join("\n") + "\n"
}

// ============================================================================
// SwiftUI (Tokens.swift)
// ============================================================================
function genSwift() {
  const L = []
  L.push(`// SCE Design System 1.7 — tokens for SwiftUI / UIKit.`)
  L.push(`// Auto-generated from reference/tokens.json — do not edit by hand.`)
  L.push(`// Add the Open Sans font files to the bundle + Info.plist, then use SceFont.\n`)
  L.push(`import SwiftUI\n`)
  L.push(`public extension Color {`)
  L.push(`  /// Hex initializer, e.g. Color(hex: 0xFED141).`)
  L.push(`  init(hex: UInt32) {`)
  L.push(`    self.init(`)
  L.push(`      .sRGB,`)
  L.push(`      red: Double((hex >> 16) & 0xFF) / 255,`)
  L.push(`      green: Double((hex >> 8) & 0xFF) / 255,`)
  L.push(`      blue: Double(hex & 0xFF) / 255,`)
  L.push(`      opacity: 1`)
  L.push(`    )`)
  L.push(`  }`)
  L.push(`}\n`)
  L.push(`public enum SceColor {`)
  for (const e of colorEntries) {
    const n =
      e.leaf === ""
        ? camel(e.group)
        : e.leaf === "DEFAULT"
          ? camel(e.group)
          : camel(e.group) + (/^\d+$/.test(e.leaf) ? e.leaf : pascal(e.leaf))
    L.push(`  public static let ${n} = Color(hex: 0x${hex6(e.hex)})`)
  }
  L.push(`}\n`)
  L.push(`public enum SceSpacing {`)
  for (const [k, v] of spacing) L.push(`  public static let s${k}: CGFloat = ${v}`)
  L.push(`}\n`)
  L.push(`public enum SceRadius {`)
  for (const [k, v] of radius) L.push(`  public static let ${k}: CGFloat = ${v}`)
  L.push(`}\n`)
  L.push(`public enum SceFontSize {`)
  for (const [k, s] of typeRoles) L.push(`  public static let ${k}: CGFloat = ${s}`)
  L.push(`}\n`)
  L.push(`public enum SceFont {`)
  L.push(`  public static let family = "${T.fontFamilyName}"`)
  L.push(`}\n`)
  L.push(`/// Minimum tappable size. iOS HIG: 44pt. Android Material: 48dp.`)
  L.push(`public enum SceTouchTarget {`)
  L.push(`  public static let min: CGFloat = 48`)
  L.push(`  public static let ios: CGFloat = 44`)
  L.push(`  public static let android: CGFloat = 48`)
  L.push(`}`)
  return L.join("\n") + "\n"
}

// ============================================================================
// Jetpack Compose (Tokens.kt)
// ============================================================================
function genKotlin() {
  const L = []
  L.push(`// SCE Design System 1.7 — tokens for Jetpack Compose.`)
  L.push(`// Auto-generated from reference/tokens.json — do not edit by hand.`)
  L.push(`// Add Open Sans to res/font and reference SceType.fontFamily.\n`)
  L.push(`import androidx.compose.ui.graphics.Color`)
  L.push(`import androidx.compose.ui.unit.dp`)
  L.push(`import androidx.compose.ui.unit.sp\n`)
  L.push(`object SceColor {`)
  for (const e of colorEntries) {
    const n =
      e.leaf === ""
        ? pascal(e.group)
        : e.leaf === "DEFAULT"
          ? pascal(e.group)
          : pascal(e.group) + (/^\d+$/.test(e.leaf) ? e.leaf : pascal(e.leaf))
    L.push(`  val ${n} = Color(0xFF${hex6(e.hex)})`)
  }
  L.push(`}\n`)
  L.push(`object SceSpacing {`)
  for (const [k, v] of spacing) L.push(`  val S${k} = ${v}.dp`)
  L.push(`}\n`)
  L.push(`object SceRadius {`)
  for (const [k, v] of radius) L.push(`  val ${pascal(k)} = ${v}.dp`)
  L.push(`}\n`)
  L.push(`object SceFontSize {`)
  for (const [k, s] of typeRoles) L.push(`  val ${pascal(k)} = ${s}.sp`)
  L.push(`}\n`)
  L.push(`object SceLineHeight {`)
  for (const [k, , lh] of typeRoles) L.push(`  val ${pascal(k)} = ${lh}.sp`)
  L.push(`}\n`)
  L.push(`const val SceFontFamilyName = "${T.fontFamilyName}"\n`)
  L.push(`/** Minimum tappable size. iOS 44, Android Material 48 — use 48. */`)
  L.push(`object SceTouchTarget {`)
  L.push(`  val Min = 48.dp`)
  L.push(`  val Android = 48.dp`)
  L.push(`  val Ios = 44.dp`)
  L.push(`}`)
  return L.join("\n") + "\n"
}

const outputs = {
  "tokens.ts": genTS(),
  "tokens.dart": genDart(),
  "Tokens.swift": genSwift(),
  "Tokens.kt": genKotlin(),
}
for (const [file, content] of Object.entries(outputs)) {
  fs.writeFileSync(path.join(ASSETS, file), content)
  process.stdout.write(`wrote assets/${file} (${content.split("\n").length} lines)\n`)
}
