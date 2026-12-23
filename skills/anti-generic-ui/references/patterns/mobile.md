# Mobile apps

**Why**: generic mobile UI is usually a web dashboard squeezed into a phone: a hamburger menu, stat cards two by two, a gradient header, small buttons at the top. Phones are held in one hand, used in short bursts, interrupted, and full of apps with better habits. Start from those conditions, not from a narrower desktop.

The design rules below fit any mobile stack. The implementation notes are for React Native and Expo.

## Contents
- [Screen structure](#screen-structure)
- [Navigation](#navigation)
- [Touch and reach](#touch-and-reach)
- [Sheets, dialogs and new screens](#sheets-dialogs-and-new-screens)
- [Type, color and surfaces](#type-color-and-surfaces)
- [States that only phones have](#states-that-only-phones-have)
- [iOS and Android](#ios-and-android)
- [Signature details](#signature-details)
- [React Native and Expo](#react-native-and-expo)
- [Check before delivering](#check-before-delivering)

## Screen structure

- **One job per screen.** If a screen needs a toolbar, tabs and filters, it's probably two screens.
- **The first view answers the question.** Today's state, the next thing, or the list itself. Not a greeting, a banner and four stat cards.
- **Lists over cards.** Full-width rows with hairlines hold more and scan faster than a stack of rounded boxes. Use a card for the one thing that differs from the list.
- **One edge.** Everything starts at the same 16 or 20 side margin, including headers and section titles.
- **Reveal, don't cram.** Two or three facts per row; the rest goes in the detail screen.

## Navigation

- **Bottom tabs for 3–5 top-level places**, each with an icon and a text label. Not a hamburger menu, and not a desktop sidebar in a drawer.
- Tabs are places, not actions. "Add" is a button on the screen it belongs to, or a single center action if it is the core of the app.
- The active tab uses the accent or ink on the icon and label. No glowing pill, no floating bubble.
- Push for going deeper, with the title of the previous place on back where the platform does that. Keep each tab's position when people switch.
- `⌘K`, hover states and keyboard hints from the other pattern files don't apply. Their mobile equals are a search field at the top of the list, press feedback, and swipe or long press.

## Touch and reach

- **Targets are at least 44×44pt on iOS and 48×48dp on Android**, with 8 between neighbours. A small icon is fine if its touch area is that big.
- **The main action sits in the bottom third**, full width or bottom right. The top corners are the hardest place to reach: keep them for back, close and rare actions.
- **Every gesture has a visible way to do the same thing.** Swipe to delete also exists in the detail screen or a menu.
- **Every press responds at once**: a small opacity or background change, or a ripple on Android.
- Destructive actions stay away from the main action. Prefer undo to a confirmation dialog.

## Sheets, dialogs and new screens

| Use | For |
|---|---|
| Bottom sheet | A short choice or edit that keeps the context: filter, pick a date, quick add |
| Full screen | Anything with a keyboard and more than two fields, or more than one step |
| Dialog | Only a decision that blocks: discard changes, delete an account |
| Inline | Success and most errors. A toast only when the result is off screen |

Sheets close by dragging, by tapping outside, and with a visible button. Never stack two sheets.

## Type, color and surfaces

- **The system font is a real decision on mobile.** It's readable, supports every script and follows the platform. Add a display face for titles if the direction needs character.
- Body 16–17, secondary 13–15, nothing under 12. Screen titles 28–34.
- **Text must scale** with the system setting. Let rows grow and wrap; don't fix their height around text.
- Outdoors and in bed are both normal: support dark mode and check contrast in both.
- Hairlines and background steps, as everywhere. Shadows only on what floats over content: a sheet, a floating button.
- One radius family; sheets may use the largest step.

## States that only phones have

- **Offline and slow**: show the last data with its age ("Updated 09:12"), queue the change, say when it's sent. A blank screen with a spinner is not a state.
- **Interrupted**: a half-written form survives a phone call.
- **Permissions**: ask at the moment the feature needs it, after saying why. The app stays useful after a "no".
- **Keyboard open**: the field and its submit button remain visible.
- **First run**: get to the real screen fast, with an empty state that starts the first task. Skip the three-slide carousel.

## iOS and Android

Share the direction, tokens and content. Follow the platform for what people do by reflex:

| | iOS | Android |
|---|---|---|
| Back | Edge swipe and a top-left button | System back gesture or button, handled everywhere, including in sheets |
| Press feedback | Opacity or background step | Ripple |
| Choices, dates, share | Native pickers and share sheet | Native pickers and share sheet |
| Haptics | Light, on a completed action | Sparingly; support varies by device |

## Signature details

The rules in `../signature-details.md` apply. On a phone the best ones use what a phone has:

- **Glanceable progress** in the product's own unit: a week of habit marks, minutes until the next bus.
- **One gesture that fits the task**: drag along a chart to read a day, swipe a visit to mark it done.
- **Time and place**: the next departure from here, tonight's dose, sunset on the run chart.
- **Outside the app**: a widget, live activity or notification with the fact in it ("Bus 14 · 4 min"), not "Check your app!".

## React Native and Expo

- Copy `assets/tokens.native.ts` into the project as `tokens.ts` and use only its values in styles. For NativeWind, map the same values in the Tailwind config (`../frameworks.md`).
- **Safe areas**: `react-native-safe-area-context`. Recent Android versions draw apps edge to edge, so handle the bottom inset too, not only the notch. Don't hardcode `paddingTop: 44`.
- **Lists**: `FlatList`, `SectionList` or FlashList, not `.map()` in a `ScrollView` for data that grows.
- **Pressing**: `Pressable` with a pressed style and `android_ripple`; `hitSlop` for small icons.
- **Accessibility**: `accessibilityRole` and `accessibilityLabel` on icon-only controls. Never `allowFontScaling={false}`; if a layout breaks, fix the layout, or cap one label with `maxFontSizeMultiplier`.
- **Numbers**: `fontVariant: ["tabular-nums"]`.
- **Motion**: with the core `Animated` API, check `AccessibilityInfo.isReduceMotionEnabled()`.
- **RTL**: `marginStart`, `paddingEnd`, `start` and `end` instead of left and right.
- **Icons**: one set, one weight. The icon library in the project is fine if the choice is consistent.

## Check before delivering

Run it on a device or emulator; a web preview hides most of these.

- [ ] A small phone (360 wide) and a large one
- [ ] System font size at its largest
- [ ] Dark mode
- [ ] Keyboard open on every form
- [ ] Airplane mode
- [ ] The main action reached with one thumb
- [ ] Android back from every screen and sheet
- [ ] A long name, an empty list, and RTL if relevant
