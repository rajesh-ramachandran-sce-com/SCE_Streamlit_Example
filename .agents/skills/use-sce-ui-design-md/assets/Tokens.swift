// SCE Design System 1.7 — tokens for SwiftUI / UIKit.
// Auto-generated from reference/tokens.json — do not edit by hand.
// Add the Open Sans font files to the bundle + Info.plist, then use SceFont.

import SwiftUI

public extension Color {
  /// Hex initializer, e.g. Color(hex: 0xFED141).
  init(hex: UInt32) {
    self.init(
      .sRGB,
      red: Double((hex >> 16) & 0xFF) / 255,
      green: Double((hex >> 8) & 0xFF) / 255,
      blue: Double(hex & 0xFF) / 255,
      opacity: 1
    )
  }
}

public enum SceColor {
  public static let edisonYellow50 = Color(hex: 0xFFFAEC)
  public static let edisonYellow100 = Color(hex: 0xFFF1C4)
  public static let edisonYellow200 = Color(hex: 0xFFEAA8)
  public static let edisonYellow300 = Color(hex: 0xFEE080)
  public static let edisonYellow400 = Color(hex: 0xFEDA67)
  public static let edisonYellow500 = Color(hex: 0xFED141)
  public static let edisonYellow600 = Color(hex: 0xE7BE3B)
  public static let edisonYellow700 = Color(hex: 0xB4942E)
  public static let edisonYellow800 = Color(hex: 0x8C7324)
  public static let edisonYellow900 = Color(hex: 0x6B581B)
  public static let edisonYellow = Color(hex: 0xFED141)
  public static let edisonGreen50 = Color(hex: 0xE6F0ED)
  public static let edisonGreen100 = Color(hex: 0xB0D0C8)
  public static let edisonGreen200 = Color(hex: 0x8AB9AE)
  public static let edisonGreen300 = Color(hex: 0x549889)
  public static let edisonGreen400 = Color(hex: 0x338572)
  public static let edisonGreen500 = Color(hex: 0x00664F)
  public static let edisonGreen600 = Color(hex: 0x005D48)
  public static let edisonGreen700 = Color(hex: 0x004838)
  public static let edisonGreen800 = Color(hex: 0x00382B)
  public static let edisonGreen900 = Color(hex: 0x002B21)
  public static let edisonGreen = Color(hex: 0x00664F)
  public static let edisonGray50 = Color(hex: 0xF1F1F1)
  public static let edisonGray100 = Color(hex: 0xD3D4D3)
  public static let edisonGray200 = Color(hex: 0xBDBFBE)
  public static let edisonGray300 = Color(hex: 0x9FA1A1)
  public static let edisonGray400 = Color(hex: 0x8D8F8E)
  public static let edisonGray500 = Color(hex: 0x707372)
  public static let edisonGray600 = Color(hex: 0x666968)
  public static let edisonGray700 = Color(hex: 0x505251)
  public static let edisonGray800 = Color(hex: 0x3E3F3F)
  public static let edisonGray900 = Color(hex: 0x2F3030)
  public static let edisonGray = Color(hex: 0x707372)
  public static let edisonBlack50 = Color(hex: 0xE7E8E9)
  public static let edisonBlack100 = Color(hex: 0xB5B7BA)
  public static let edisonBlack200 = Color(hex: 0x919598)
  public static let edisonBlack300 = Color(hex: 0x5F646A)
  public static let edisonBlack400 = Color(hex: 0x40464D)
  public static let edisonBlack500 = Color(hex: 0x101820)
  public static let edisonBlack600 = Color(hex: 0x0F161D)
  public static let edisonBlack700 = Color(hex: 0x0B1117)
  public static let edisonBlack800 = Color(hex: 0x090D12)
  public static let edisonBlack900 = Color(hex: 0x070A0D)
  public static let edisonBlack = Color(hex: 0x101820)
  public static let edisonCoolGray50 = Color(hex: 0xF7F7F7)
  public static let edisonCoolGray100 = Color(hex: 0xE7E7E7)
  public static let edisonCoolGray200 = Color(hex: 0xDBDCDC)
  public static let edisonCoolGray300 = Color(hex: 0xCBCCCC)
  public static let edisonCoolGray400 = Color(hex: 0xC1C2C2)
  public static let edisonCoolGray500 = Color(hex: 0xB1B3B3)
  public static let edisonCoolGray600 = Color(hex: 0xA1A3A3)
  public static let edisonCoolGray700 = Color(hex: 0x7E7F7F)
  public static let edisonCoolGray800 = Color(hex: 0x616262)
  public static let edisonCoolGray900 = Color(hex: 0x4A4B4B)
  public static let edisonCoolGray = Color(hex: 0xB1B3B3)
  public static let edisonLightGray50 = Color(hex: 0xFBFBFB)
  public static let edisonLightGray100 = Color(hex: 0xF2F2F2)
  public static let edisonLightGray200 = Color(hex: 0xECECEC)
  public static let edisonLightGray300 = Color(hex: 0xE3E3E3)
  public static let edisonLightGray400 = Color(hex: 0xDDDDDD)
  public static let edisonLightGray500 = Color(hex: 0xD5D5D5)
  public static let edisonLightGray600 = Color(hex: 0xC2C2C2)
  public static let edisonLightGray700 = Color(hex: 0x979797)
  public static let edisonLightGray800 = Color(hex: 0x757575)
  public static let edisonLightGray900 = Color(hex: 0x595959)
  public static let edisonLightGray = Color(hex: 0xD5D5D5)
  public static let edisonHeather50 = Color(hex: 0xFEFEFE)
  public static let edisonHeather100 = Color(hex: 0xFCFCFC)
  public static let edisonHeather200 = Color(hex: 0xFAFAFA)
  public static let edisonHeather300 = Color(hex: 0xF8F8F8)
  public static let edisonHeather400 = Color(hex: 0xF7F7F7)
  public static let edisonHeather500 = Color(hex: 0xF5F5F5)
  public static let edisonHeather600 = Color(hex: 0xDFDFDF)
  public static let edisonHeather700 = Color(hex: 0xAEAEAE)
  public static let edisonHeather800 = Color(hex: 0x878787)
  public static let edisonHeather900 = Color(hex: 0x676767)
  public static let edisonHeather = Color(hex: 0xF5F5F5)
  public static let edisonPewter50 = Color(hex: 0xEEEEEF)
  public static let edisonPewter100 = Color(hex: 0xCACBCC)
  public static let edisonPewter200 = Color(hex: 0xB0B1B3)
  public static let edisonPewter300 = Color(hex: 0x8C8E90)
  public static let edisonPewter400 = Color(hex: 0x75787B)
  public static let edisonPewter500 = Color(hex: 0x53565A)
  public static let edisonPewter600 = Color(hex: 0x4C4E52)
  public static let edisonPewter700 = Color(hex: 0x3B3D40)
  public static let edisonPewter800 = Color(hex: 0x2E2F32)
  public static let edisonPewter900 = Color(hex: 0x232426)
  public static let edisonPewter = Color(hex: 0x53565A)
  public static let goldenrod50 = Color(hex: 0xFEF7E9)
  public static let goldenrod100 = Color(hex: 0xFAE7BB)
  public static let goldenrod200 = Color(hex: 0xF8DC9A)
  public static let goldenrod300 = Color(hex: 0xF5CC6C)
  public static let goldenrod400 = Color(hex: 0xF3C24F)
  public static let goldenrod500 = Color(hex: 0xF0B323)
  public static let goldenrod600 = Color(hex: 0xDAA320)
  public static let goldenrod700 = Color(hex: 0xAA7F19)
  public static let goldenrod800 = Color(hex: 0x846213)
  public static let goldenrod900 = Color(hex: 0x654B0F)
  public static let goldenrod = Color(hex: 0xF0B323)
  public static let kiwi50 = Color(hex: 0xF2F9E9)
  public static let kiwi100 = Color(hex: 0xD5EBBA)
  public static let kiwi200 = Color(hex: 0xC1E198)
  public static let kiwi300 = Color(hex: 0xA5D36A)
  public static let kiwi400 = Color(hex: 0x93CB4D)
  public static let kiwi500 = Color(hex: 0x78BE20)
  public static let kiwi600 = Color(hex: 0x6DAD1D)
  public static let kiwi700 = Color(hex: 0x558717)
  public static let kiwi800 = Color(hex: 0x426912)
  public static let kiwi900 = Color(hex: 0x32500D)
  public static let kiwi = Color(hex: 0x78BE20)
  public static let leaf50 = Color(hex: 0xF0F4E8)
  public static let leaf100 = Color(hex: 0xCFDCB8)
  public static let leaf200 = Color(hex: 0xB8CB96)
  public static let leaf300 = Color(hex: 0x98B366)
  public static let leaf400 = Color(hex: 0x84A449)
  public static let leaf500 = Color(hex: 0x658D1B)
  public static let leaf600 = Color(hex: 0x5C8019)
  public static let leaf700 = Color(hex: 0x486413)
  public static let leaf800 = Color(hex: 0x384E0F)
  public static let leaf900 = Color(hex: 0x2A3B0B)
  public static let leaf = Color(hex: 0x658D1B)
  public static let margarita50 = Color(hex: 0xFBFCEC)
  public static let margarita100 = Color(hex: 0xF1F5C5)
  public static let margarita200 = Color(hex: 0xEBF0A9)
  public static let margarita300 = Color(hex: 0xE2EA82)
  public static let margarita400 = Color(hex: 0xDCE569)
  public static let margarita500 = Color(hex: 0xD3DF44)
  public static let margarita600 = Color(hex: 0xC0CB3E)
  public static let margarita700 = Color(hex: 0x969E30)
  public static let margarita800 = Color(hex: 0x747B25)
  public static let margarita900 = Color(hex: 0x595E1D)
  public static let margarita = Color(hex: 0xD3DF44)
  public static let pacific50 = Color(hex: 0xE6F6FC)
  public static let pacific100 = Color(hex: 0xB0E4F5)
  public static let pacific200 = Color(hex: 0x8AD7F1)
  public static let pacific300 = Color(hex: 0x54C5EA)
  public static let pacific400 = Color(hex: 0x33BAE6)
  public static let pacific500 = Color(hex: 0x00A9E0)
  public static let pacific600 = Color(hex: 0x009ACC)
  public static let pacific700 = Color(hex: 0x00789F)
  public static let pacific800 = Color(hex: 0x005D7B)
  public static let pacific900 = Color(hex: 0x00475E)
  public static let pacific = Color(hex: 0x00A9E0)
  public static let peacock50 = Color(hex: 0xE6EFF0)
  public static let peacock100 = Color(hex: 0xB0CED1)
  public static let peacock200 = Color(hex: 0x8AB7BA)
  public static let peacock300 = Color(hex: 0x54969B)
  public static let peacock400 = Color(hex: 0x338187)
  public static let peacock500 = Color(hex: 0x006269)
  public static let peacock600 = Color(hex: 0x005960)
  public static let peacock700 = Color(hex: 0x00464B)
  public static let peacock800 = Color(hex: 0x00363A)
  public static let peacock900 = Color(hex: 0x00292C)
  public static let peacock = Color(hex: 0x006269)
  public static let plum50 = Color(hex: 0xF1E9EE)
  public static let plum100 = Color(hex: 0xD3BACB)
  public static let plum200 = Color(hex: 0xBE99B2)
  public static let plum300 = Color(hex: 0xA16B8E)
  public static let plum400 = Color(hex: 0x8E4E79)
  public static let plum500 = Color(hex: 0x722257)
  public static let plum600 = Color(hex: 0x681F4F)
  public static let plum700 = Color(hex: 0x51183E)
  public static let plum800 = Color(hex: 0x3F1330)
  public static let plum900 = Color(hex: 0x300E25)
  public static let plum = Color(hex: 0x722257)
  public static let sage50 = Color(hex: 0xF6F8F8)
  public static let sage100 = Color(hex: 0xE3E9EA)
  public static let sage200 = Color(hex: 0xD6DEDF)
  public static let sage300 = Color(hex: 0xC3CFD1)
  public static let sage400 = Color(hex: 0xB7C5C8)
  public static let sage500 = Color(hex: 0xA5B7BA)
  public static let sage600 = Color(hex: 0x96A7A9)
  public static let sage700 = Color(hex: 0x758284)
  public static let sage800 = Color(hex: 0x5B6566)
  public static let sage900 = Color(hex: 0x454D4E)
  public static let sage = Color(hex: 0xA5B7BA)
  public static let seaglass50 = Color(hex: 0xF0FAFA)
  public static let seaglass100 = Color(hex: 0xD2EEEE)
  public static let seaglass200 = Color(hex: 0xBCE6E6)
  public static let seaglass300 = Color(hex: 0x9DDBDB)
  public static let seaglass400 = Color(hex: 0x8AD4D4)
  public static let seaglass500 = Color(hex: 0x6DC9C9)
  public static let seaglass600 = Color(hex: 0x63B7B7)
  public static let seaglass700 = Color(hex: 0x4D8F8F)
  public static let seaglass800 = Color(hex: 0x3C6F6F)
  public static let seaglass900 = Color(hex: 0x2E5454)
  public static let seaglass = Color(hex: 0x6DC9C9)
  public static let sherbet50 = Color(hex: 0xFFF7ED)
  public static let sherbet100 = Color(hex: 0xFEE7C8)
  public static let sherbet200 = Color(hex: 0xFDDBAD)
  public static let sherbet300 = Color(hex: 0xFCCA87)
  public static let sherbet400 = Color(hex: 0xFCC070)
  public static let sherbet500 = Color(hex: 0xFBB04C)
  public static let sherbet600 = Color(hex: 0xE4A045)
  public static let sherbet700 = Color(hex: 0xB27D36)
  public static let sherbet800 = Color(hex: 0x8A612A)
  public static let sherbet900 = Color(hex: 0x694A20)
  public static let sherbet = Color(hex: 0xFBB04C)
  public static let success50 = Color(hex: 0xE7F2EC)
  public static let success100 = Color(hex: 0xB5D7C3)
  public static let success200 = Color(hex: 0x91C4A6)
  public static let success300 = Color(hex: 0x5FA97E)
  public static let success400 = Color(hex: 0x409865)
  public static let success500 = Color(hex: 0x107E3E)
  public static let success600 = Color(hex: 0x0F7338)
  public static let success700 = Color(hex: 0x0B592C)
  public static let success800 = Color(hex: 0x094522)
  public static let success900 = Color(hex: 0x07351A)
  public static let success = Color(hex: 0x107E3E)
  public static let danger50 = Color(hex: 0xF8E6E6)
  public static let danger100 = Color(hex: 0xEAB0B0)
  public static let danger200 = Color(hex: 0xE08A8A)
  public static let danger300 = Color(hex: 0xD15454)
  public static let danger400 = Color(hex: 0xC93333)
  public static let danger500 = Color(hex: 0xBB0000)
  public static let danger600 = Color(hex: 0xAA0000)
  public static let danger700 = Color(hex: 0x850000)
  public static let danger800 = Color(hex: 0x670000)
  public static let danger900 = Color(hex: 0x4F0000)
  public static let danger = Color(hex: 0xBB0000)
  public static let warning50 = Color(hex: 0xFCF1E7)
  public static let warning100 = Color(hex: 0xF5D2B4)
  public static let warning200 = Color(hex: 0xF0BC8F)
  public static let warning300 = Color(hex: 0xEA9E5C)
  public static let warning400 = Color(hex: 0xE58B3D)
  public static let warning500 = Color(hex: 0xDF6E0C)
  public static let warning600 = Color(hex: 0xCB640B)
  public static let warning700 = Color(hex: 0x9E4E09)
  public static let warning800 = Color(hex: 0x7B3D07)
  public static let warning900 = Color(hex: 0x5E2E05)
  public static let warning = Color(hex: 0xDF6E0C)
  public static let info50 = Color(hex: 0xE6EEFB)
  public static let info100 = Color(hex: 0xB0CBF1)
  public static let info200 = Color(hex: 0x8AB2EA)
  public static let info300 = Color(hex: 0x548EE1)
  public static let info400 = Color(hex: 0x3379DB)
  public static let info500 = Color(hex: 0x0057D2)
  public static let info600 = Color(hex: 0x004FBF)
  public static let info700 = Color(hex: 0x003E95)
  public static let info800 = Color(hex: 0x003074)
  public static let info900 = Color(hex: 0x002558)
  public static let info = Color(hex: 0x0057D2)
  public static let brand = Color(hex: 0xFED141)
  public static let brandForeground = Color(hex: 0x101820)
  public static let surfacePrimary = Color(hex: 0xFFFFFF)
  public static let surfaceSecondary = Color(hex: 0xFAFAFA)
  public static let surfaceTertiary = Color(hex: 0xF2F2F2)
  public static let textPrimary = Color(hex: 0x101820)
  public static let textSecondary = Color(hex: 0x53565A)
  public static let textBlack = Color(hex: 0x070A0D)
  public static let link = Color(hex: 0x1A76C5)
}

public enum SceSpacing {
  public static let s1: CGFloat = 4
  public static let s2: CGFloat = 8
  public static let s3: CGFloat = 12
  public static let s4: CGFloat = 16
  public static let s5: CGFloat = 20
  public static let s6: CGFloat = 24
  public static let s8: CGFloat = 32
  public static let s10: CGFloat = 40
  public static let s12: CGFloat = 48
  public static let s16: CGFloat = 64
}

public enum SceRadius {
  public static let sm: CGFloat = 4
  public static let md: CGFloat = 8
  public static let lg: CGFloat = 16
  public static let xl: CGFloat = 32
}

public enum SceFontSize {
  public static let caption: CGFloat = 12
  public static let sm: CGFloat = 14
  public static let body: CGFloat = 16
  public static let subtitle: CGFloat = 18
  public static let h5: CGFloat = 16
  public static let h4: CGFloat = 18
  public static let h3: CGFloat = 20
  public static let h2: CGFloat = 24
  public static let h1: CGFloat = 40
}

public enum SceFont {
  public static let family = "Open Sans"
}

/// Minimum tappable size. iOS HIG: 44pt. Android Material: 48dp.
public enum SceTouchTarget {
  public static let min: CGFloat = 48
  public static let ios: CGFloat = 44
  public static let android: CGFloat = 48
}
