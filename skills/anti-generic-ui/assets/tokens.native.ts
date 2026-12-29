/*
 * Anti-generic UI starter tokens for React Native and Expo.
 *
 * Copy into the project as tokens.ts, then replace the values with the
 * chosen direction's (see references/directions.md). Styles should use only
 * these values: no raw hex, sizes or shadows in components.
 *
 * The colors are a gray placeholder matching tokens.css, not a design.
 * scan_tells.py reports them as `starter-tokens` if they ship unchanged.
 * Expo: set "userInterfaceStyle": "automatic" in app.json for dark mode.
 */

import { Platform, useColorScheme } from "react-native";

const light = {
  bg: "#f2f3f3", // screen
  surface: "#ffffff", // sheets, inputs, the one card
  surface2: "#e7e9e9", // background step: pressed, selected, wells
  line: "#d9dcdc", // hairlines
  text: "#2b2d2e",
  text2: "#5c6162", // secondary text, labels
  text3: "#979c9d", // disabled and decoration only: too light to read
  accent: "#2b2d2e", // primary button, selection, active tab
  accentText: "#ffffff",
  ok: "#2e6b4a", // status only
  warn: "#7a5510",
  bad: "#a33a30",
};

// Dark: surfaces get lighter as they rise; the accent inverts
const dark: typeof light = {
  bg: "#17191a",
  surface: "#1f2223",
  surface2: "#2a2e2f",
  line: "#363b3c",
  text: "#e8eaea",
  text2: "#a2a8a9",
  text3: "#6e7475",
  accent: "#eceeee",
  accentText: "#17191a",
  ok: "#8fbf9a",
  warn: "#d6ab63",
  bad: "#e38a72",
};

export const useColors = () => (useColorScheme() === "dark" ? dark : light);

/* 4/8 scale; screen is the one side margin everything aligns to */
export const space = { xs: 4, sm: 8, md: 12, lg: 16, xl: 24, xxl: 32, screen: 20 } as const;

export const radius = { sm: 8, md: 12, lg: 20, full: 999 } as const;

/* Smallest touch area: 44pt on iOS, 48dp on Android */
export const touch = Platform.OS === "android" ? 48 : 44;

/* No fontFamily means the system font, which is a valid choice on mobile */
export const type = {
  title: { fontSize: 30, lineHeight: 36, fontWeight: "600", letterSpacing: -0.4 },
  heading: { fontSize: 20, lineHeight: 26, fontWeight: "600" },
  body: { fontSize: 16, lineHeight: 24, fontWeight: "400" },
  label: { fontSize: 14, lineHeight: 20, fontWeight: "500" },
  caption: { fontSize: 12, lineHeight: 16, fontWeight: "400" },
} as const;

/* Add to any text whose digits update or line up */
export const tabular = { fontVariant: ["tabular-nums" as const] };

/* Only for what floats: sheets, floating buttons */
export const floating = {
  shadowColor: "#000000",
  shadowOpacity: 0.1,
  shadowRadius: 12,
  shadowOffset: { width: 0, height: 4 },
  elevation: 4,
};

export const duration = { fast: 120, base: 200 } as const;
