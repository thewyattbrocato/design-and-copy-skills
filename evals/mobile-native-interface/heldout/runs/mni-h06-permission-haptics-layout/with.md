Assuming native SwiftUI/UIKit (iOS) and Jetpack Compose/Material 3 (Android) for **Harbor Pantry**.

---

## 1. Contextual Permission Flows

**Global rule:** Zero OS permission prompts on cold launch, onboarding, or sign-in. Every permission is deferred until clear user intent, and every denied state is a complete, first-class path.

### A. Camera — Scanning Pantry Barcodes

- **Trigger / Timing:** Only when the shopper taps **Scan barcode** (e.g., from the Search bar or Pantry tab).
- **Pre-prompt framing:** Skip a custom pre-prompt on first tap—tapping "Scan barcode" already expresses direct intent, so an extra interstitial adds friction without adding clarity. Put the plain-language explanation directly in the OS prompt:
  - **iOS (`NSCameraUsageDescription`):** *"Harbor Pantry uses your camera to scan item barcodes so you can add pantry staples to your cart."*
  - **Android:** Request `Manifest.permission.CAMERA` via `ActivityResultContracts.RequestPermission()`. If denied once and tapped again (`shouldShowRequestPermissionRationale == true`), show a 1-sentence rationale sheet before re-requesting: *"Allow camera access to scan barcodes, or type the item name or UPC instead."*
- **On "Don't Allow":**
  - **Immediate fallback:** Close/skip the camera view and focus the manual **Search / Type UPC** input in the same flow—never leave the user on a dead-end black viewfinder.
  - **No nagging:** Do not re-prompt on app launch or tab switches.
  - **Retry path:** Only if the shopper taps **Scan barcode** again while permanently denied, show a compact inline banner or sheet with two actions: **Search / enter UPC** (primary fallback) and **Open Settings** (`UIApplication.openSettingsURLString` on iOS; `Settings.ACTION_APPLICATION_DETAILS_SETTINGS` on Android).

### B. Location — Nearby Store Pickup Windows

- **Trigger / Timing:** Only when the shopper taps **Use my location** inside the Store / Pickup Window selector sheet. Never prompt when opening the app or browsing aisles.
- **Pre-prompt framing:** Use a brief inline primer or pre-prompt sheet before invoking the OS dialog (location prompts have high abandonment when users fear background tracking):
  - **Copy:** *"Share your approximate location to find the nearest Harbor Pantry store and live pickup windows."*
  - **Actions:** **Continue** (triggers OS prompt) | **Enter ZIP instead** (dismisses cleanly and focuses the ZIP field—no guilt copy).
- **OS APIs & precision:**
  - Request **foreground only** and accept **approximate/coarse** accuracy—store lookup does not need pinpoint GPS.
  - **iOS:** `CLLocationManager.requestWhenInUseAuthorization()` with `NSLocationWhenInUseUsageDescription`. Support `CLAccuracyAuthorization.reducedAccuracy` without begging for precise location.
  - **Android:** Request `Manifest.permission.ACCESS_COARSE_LOCATION` (or pair with `ACCESS_FINE_LOCATION` so Android 12+ lets the user choose *Approximate*).
- **On "Don't Allow":**
  - **Immediate fallback:** Keep the store selector open and focus the **ZIP code / City / Store list** picker. Persist the manually chosen store so pickup windows work identically for future sessions.
  - **Retry path:** If the shopper taps **Use my location** again while denied, show an inline notice with **Open Settings** alongside the ZIP/store picker.

### C. Push Notifications — Delivery Driver Arrival Alerts

- **Trigger / Timing:** Only **after the shopper places their first delivery order**, on the Order Confirmation / Live Tracking screen—when there is an immediate, concrete reason to want alerts.
- **Pre-prompt framing:** Show a dismissible inline card (or detented bottom sheet) on the Order Confirmation screen before calling the OS prompt so declining doesn't burn the one-shot system dialog:
  - **Copy:** *"Get notified when your Harbor Pantry driver is nearby or your groceries arrive at your door."*
  - **Actions:** **Turn on delivery alerts** (triggers OS prompt) | **Not now** (dismisses without calling the OS API).
- **OS APIs:**
  - **iOS:** `UNUserNotificationCenter.current().requestAuthorization(options: [.alert, .sound, .badge])`.
  - **Android:** Request `Manifest.permission.POST_NOTIFICATIONS` on Android 13+ (API 33+). On API ≤ 32, notifications are enabled by default; register a dedicated `delivery_updates` notification channel.
- **On "Don't Allow":**
  - **Immediate fallback:** The **in-app live order tracker** (status timeline, live ETA, driver-arrived banner, pull-to-refresh) remains fully functional from the Orders tab. Offer an optional SMS alert toggle if your backend supports it.
  - **Retry path:** Do not re-prompt on every order. If the shopper later toggles on delivery alerts in Order Tracking or Account Settings while OS permission is denied, present a single **Open Settings** deep link (`UIApplication.openNotificationSettingsURLString` on iOS 16+ with `openSettingsURLString` fallback; `Settings.ACTION_APP_NOTIFICATION_SETTINGS` on Android).

---

## 2. Haptic Feedback Map

Haptics should stay rare, crisp, and semantically consistent. Reserve them for discrete value changes, task completions, and blocked/error states—keep routine navigation and scrolling silent.

| Interaction | Haptic Type | iOS (`SwiftUI` / `UIKit`) | Android (`Compose` / `View`) | Paired Visual / UX Behavior |
|---|---|---|---|---|
| **(a) Successful barcode scan** | **Semantic success pulse** | `.sensoryFeedback(.success, trigger: scanSuccess)` / `UINotificationFeedbackGenerator().notificationOccurred(.success)` | `HapticFeedbackType.Confirm` / `view.performHapticFeedback(HapticFeedbackConstants.CONFIRM)` (API 30+) | Green viewfinder lock + item-added confirmation card/toast. |
| **(b) Unrecognized barcode error** | **Distinct error/reject pulse** | `.sensoryFeedback(.error, trigger: scanError)` / `UINotificationFeedbackGenerator().notificationOccurred(.error)` | `HapticFeedbackType.Reject` / `view.performHapticFeedback(HapticFeedbackConstants.REJECT)` (API 30+) | Brief scan-frame highlight + inline *"Barcode not found"* message with **Search manually** CTA. |
| **(c) Tapping `+` / `-` on cart quantity stepper** | **Light selection tick** | `.sensoryFeedback(.selection, trigger: quantity)` / `UISelectionFeedbackGenerator().selectionChanged()` | `HapticFeedbackType.SegmentFrequentTick` (API 34+) or `CLOCK_TICK` / `view.performHapticFeedback(HapticFeedbackConstants.CLOCK_TICK)` | Immediate count update; if tapping `+` hits a stock cap (and button isn't disabled), fire **error/reject** instead of a tick. |
| **(d) Scrolling through produce aisle list** | **None (Silence)** | None | None | Smooth native inertial scrolling only; never buzz on scroll ticks or card entrances. |
| **(e) Tapping primary Checkout button** | **None (Silence)** on tap | None (standard native tap highlight) | None (standard Material ripple) | Ordinary navigation/submit taps stay silent. Fire **semantic success** (`.success` / `CONFIRM`) only once **order/payment confirmation succeeds**, or **error** (`.error` / `REJECT`) if checkout validation/payment fails. |

### Engineering Guardrails for Haptics
- **Honor OS settings automatically:** Use `UIFeedbackGenerator` / `.sensoryFeedback` on iOS and `View.performHapticFeedback` / `LocalHapticFeedback` on Android (do not use raw `Vibrator` APIs with custom wave durations that bypass user touch-feedback preferences).
- **Never haptic-only:** Every haptic event must be paired with a visible state change (and an accessibility announcement for VoiceOver/TalkBack on scan results and errors).
- **UIKit latency:** If using UIKit for the barcode scanner, call `generator.prepare()` when the camera session becomes active so the Taptic Engine wakes without delay on scan detection.
