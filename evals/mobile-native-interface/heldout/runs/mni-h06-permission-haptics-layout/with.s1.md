Assumes native **iOS (SwiftUI/UIKit)** and **Android (Jetpack Compose / Material 3)** sharing core flows and copy while using host-OS system dialogs, settings deep links, and haptic APIs.

---

## 1. Contextual Permission Flow

**Global rule:** Fire **zero** OS permission prompts on cold launch, onboarding, or back-to-back chains. Every prompt waits for explicit shopper intent, offers an honest non-guilt opt-out, and treats **Don't Allow** as a first-class path.

| Permission | Exact Trigger Timing | Pre-Prompt Framing & OS Request | When Shopper Taps "Don't Allow" |
| :--- | :--- | :--- | :--- |
| **Camera** *(pantry barcode scan)* | Only when the shopper taps the **Scan barcode** button (e.g., in Search or Add-to-Cart). | **Optional light pre-prompt** (intent is already clear on tap; use a compact bottom sheet only if clarifying barcode-only use): *"Allow camera access to scan grocery barcodes and add items to your cart."*<br>Actions: **Continue** / **Not now**.<br>• **iOS:** `AVCaptureDevice.requestAccess(for: .video)` with `NSCameraUsageDescription` explaining barcode scanning.<br>• **Android:** Request `Manifest.permission.CAMERA` (check `shouldShowRequestPermissionRationale` before showing rationale). | Immediately route to the manual fallback: focus the **Search by item name or enter UPC** input. Do not re-prompt automatically. If the shopper taps **Scan barcode** again later while denied, show a calm inline/sheet state with **Open Settings** (`UIApplication.openSettingsURLString` / `Settings.ACTION_APPLICATION_DETAILS_SETTINGS`) and **Type barcode instead**. |
| **Location** *(nearby store pickup windows)* | Only when the shopper opens the store/pickup selector and taps **Use my location** (or **Find stores near me**). Never on launch or home-feed load. | **Pre-prompt bottom sheet / inline card:** *"Share your location to see nearby Harbor Pantry stores and available pickup windows."*<br>Actions: **Continue** / **Enter ZIP code instead**.<br>• **iOS:** Request **When In Use** only (`requestWhenInUseAuthorization()` + `NSLocationWhenInUseUsageDescription`). Never request *Always*. Support *Precise: Off*.<br>• **Android:** Request `ACCESS_COARSE_LOCATION` (sufficient for nearby stores; only request `ACCESS_FINE_LOCATION` if turn-by-turn curbside check-in is added later). | Immediately focus the **ZIP code / city / address** picker and show the store + pickup window list manually. Persist the chosen store. Only if the shopper taps **Use my location** again while denied, present **Open Settings** alongside **Keep using ZIP code**. |
| **Push Notifications** *(driver arrival alerts)* | Only **after** the shopper places an order (on the Order Confirmation screen or live order tracker), or when they toggle **Driver arrival alerts** on an active order. | **Pre-prompt inline card / detented sheet:** *"Get notified when your driver is nearby and when your groceries arrive at your door."*<br>Actions: **Turn on alerts** / **Not now**.<br>• **iOS:** `UNUserNotificationCenter.current().requestAuthorization(options: [.alert, .sound, .badge])`.<br>• **Android:** Request `Manifest.permission.POST_NOTIFICATIONS` on Android 13+ (API 33+). Route alerts to a dedicated `delivery_updates` channel (`IMPORTANCE_HIGH`) separate from marketing promos. | Keep the live **in-app order tracker** (ETA, driver status steps, pull-to-refresh) fully functional, and surface existing SMS/email confirmation if available. Do not nag on subsequent screens. Only if the shopper later taps **Turn on arrival alerts** while denied, link directly to notification settings (`UIApplication.openNotificationSettingsURLString` on iOS 16+ / `Settings.ACTION_APP_NOTIFICATION_SETTINGS` on Android). |

### Engineering notes for permissions
- **State hygiene:** Track whether the shopper dismissed a pre-prompt (**Not now**) separately from OS denial so you don't burn the one-shot OS dialog prematurely, and apply a sensible cooldown before showing the pre-prompt again.
- **Accessibility & layout:** Size pre-prompt buttons at `>=44×44pt` (iOS) / `>=48×48dp` (Android) with flexible `min-height` and vertical stacking at large Dynamic Type / Android font scales so copy never clips.

---

## 2. Haptic Feedback Map

Haptics are reserved for meaningful state confirmations, errors, and discrete control ticks—never decorative taps or scrolling.

| Interaction | Semantic Intent | iOS (`UIKit` / SwiftUI) | Android (`HapticFeedbackConstants`) | Implementation & Visual Pairing |
| :--- | :--- | :--- | :--- | :--- |
| **(a) Successful barcode scan** | Task completed | `UINotificationFeedbackGenerator().notificationOccurred(.success)`<br>SwiftUI: `.sensoryFeedback(.success, trigger: scanSuccessID)` | `view.performHapticFeedback(HapticFeedbackConstants.CONFIRM)` *(API 30+)* | Fire once when the barcode resolves to a product. Pair with viewfinder lock highlight + item-added confirmation banner/sheet. |
| **(b) Unrecognized barcode error** | Blocked / invalid action | `UINotificationFeedbackGenerator().notificationOccurred(.error)`<br>SwiftUI: `.sensoryFeedback(.error, trigger: scanErrorID)` | `view.performHapticFeedback(HapticFeedbackConstants.REJECT)` *(API 30+)* | Debounce repeat triggers (e.g., 1.5–2s cooldown for the same frame/code) so holding the camera over an unknown label does not buzz continuously. Pair with inline error message + **Search manually** CTA. |
| **(c) Tapping `+/-` on cart quantity stepper** | Discrete value change | `UISelectionFeedbackGenerator().selectionChanged()`<br>SwiftUI: `.sensoryFeedback(.selection, trigger: quantity)` | `view.performHapticFeedback(HapticFeedbackConstants.SEGMENT_FREQUENT_TICK)` *(API 34+, fallback `CLOCK_TICK`)* | Fire per valid increment/decrement. If tapping `+` hits a stock/max-quantity limit and is blocked, fire the **error/reject** haptic instead of a selection tick. |
| **(d) Scrolling through the produce aisle list** | Routine browsing | **None (silent)** | **None (silent)** | Never attach haptics to list scroll, item snap, or category headers; routine scrolling must remain silent. |
| **(e) Tapping primary Checkout button** | Ordinary navigation / initiation | **None (silent)** | **None (silent)** | Rely on native press highlight (iOS) or Material 3 ripple (Android). Reserve `.success` / `CONFIRM` for the **order confirmed** response after payment completes (and `.error` / `REJECT` if checkout validation or payment fails). |

### Engineering notes for haptics
- **Respect OS settings:** Always use `UIFeedbackGenerator` / `.sensoryFeedback` on iOS and `View.performHapticFeedback` on Android (avoid raw `Vibrator` calls) so user system haptic toggles and accessibility preferences are honored automatically.
- **Reduce latency:** Call `prepare()` on `UIFeedbackGenerator` when the barcode scanner viewfinder becomes active or on stepper touch-down.
- **Never haptic-only:** Every haptic event must pair with a clear visual state change and accessible announcement (VoiceOver / TalkBack) for shoppers with haptics disabled.
