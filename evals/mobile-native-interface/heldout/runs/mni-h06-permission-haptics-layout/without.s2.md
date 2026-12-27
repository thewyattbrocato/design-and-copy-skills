Here is the interaction specification for Harbor Pantry’s permission flows and haptic feedback map, structured for direct iOS (Swift/UIKit/SwiftUI) and Android (Kotlin/Compose) implementation.

---

## 1. Permission Flows

### Cross-Platform Engineering Rules
- **Never request at cold launch or onboarding.** Every permission is triggered just-in-time at the moment of shopper intent.
- **Protect the OS prompt.** On iOS, tapping **Don’t Allow** permanently locks the system dialog; on Android, two denials permanently suppress it. Always use a lightweight pre-prompt when the user hasn’t explicitly tapped a hardware-specific action, so **Not Now** preserves the OS prompt for later.
- **Re-check on foreground.** Whenever the app returns to the foreground (`scenePhase == .active` / `onResume`), re-query authorization status so shoppers who toggle access in OS Settings land directly in the enabled state.

---

### A. Camera — Scanning Pantry Barcodes

| Aspect | Specification |
| :--- | :--- |
| **Exact Timing** | First time the shopper taps the **Scan Barcode** icon (Search bar, Pantry tab, or Shopping List). Never prompt before tap. |
| **Pre-Prompt Framing** | Show a half-height bottom sheet **only** if status is `.notDetermined` (iOS) or never requested (Android).<br>• **Title:** `Scan items right from your pantry`<br>• **Body:** `Use your camera to scan barcodes and add groceries to your cart in seconds.`<br>• **Primary CTA:** `Enable Camera` → triggers OS dialog.<br>• **Secondary CTA:** `Type Barcode Instead` → dismisses sheet, opens manual barcode/search input (does **not** burn the OS prompt). |
| **OS Request & Keys** | • **iOS:** `AVCaptureDevice.requestAccess(for: .video)`<br>  `NSCameraUsageDescription`: `"Harbor Pantry uses your camera to scan grocery barcodes so you can quickly add items to your cart."`<br>• **Android:** `android.permission.CAMERA` (runtime). |
| **On "Don't Allow"** | Do **not** show a dead-end modal or kick the user back. Open the Scanner screen with the viewfinder replaced by an inline fallback state:<br>• **Copy:** `Camera access is off. Turn it on in Settings to scan barcodes, or enter a barcode manually.`<br>• **Primary CTA:** `Type Barcode` → focuses numeric/text search input immediately.<br>• **Secondary CTA:** `Open Settings` → deep-links to app settings (`UIApplication.openSettingsURLString` on iOS; `Settings.ACTION_APPLICATION_DETAILS_SETTINGS` on Android).<br>• On subsequent taps of **Scan Barcode** while denied, go straight to this fallback state (do not re-show the pre-prompt). |

---

### B. Location — Finding Nearby Store Pickup Windows

| Aspect | Specification |
| :--- | :--- |
| **Exact Timing** | Never at launch; default fulfillment setup shows a ZIP/postal code input. Trigger permission **only** when the shopper taps **Find Nearby Stores** (Pickup tab/banner) or **Use Current Location** inside the Store/Pickup selector. |
| **Pre-Prompt Framing** | • **If triggered from "Find Nearby Stores" banner/tab:** Show a bottom sheet first.<br>  – **Title:** `See pickup windows near you`<br>  – **Body:** `Share your approximate location while using the app to find the closest Harbor Pantry stores and open pickup slots.`<br>  – **Primary CTA:** `Share Location` → triggers OS dialog.<br>  – **Secondary CTA:** `Enter ZIP Code` → dismisses sheet and focuses ZIP input.<br>• **If triggered from explicit "Use Current Location" button** inside the ZIP picker: Skip the pre-prompt and fire the OS dialog directly (intent is already explicit). |
| **OS Request & Keys** | • **Accuracy:** Request **Approximate/Coarse** location only—store discovery does not need precise GPS.<br>• **iOS:** `CLLocationManager().requestWhenInUseAuthorization()` (never `Always`). Accept `CLAccuracyAuthorization.reducedAccuracy` without prompting for full accuracy.<br>  `NSLocationWhenInUseUsageDescription`: `"Harbor Pantry uses your location while the app is open to show nearby stores and available pickup windows."`<br>• **Android:** Request `ACCESS_COARSE_LOCATION` only (skip `ACCESS_FINE_LOCATION`). |
| **On "Don't Allow"** | Keep the shopper in the Store/Pickup selector with zero blocking alerts:<br>• Auto-focus the **ZIP Code / City** input field.<br>• Show a compact inline banner above the results list: `Location is off — enter a ZIP code to see pickup windows, or enable Location in Settings.` with a `Settings` text button.<br>• **iOS "Allow Once" edge case:** Treat the session normally; do not nag on the next session unless the shopper taps **Use Current Location** again. |

---

### C. Push Notifications — Delivery Driver Arrival Alerts

| Aspect | Specification |
| :--- | :--- |
| **Exact Timing** | **Post-checkout** on the Order Confirmation screen (first order, or if status is still undecided), immediately below the estimated delivery window. Secondary entry point: an opt-in toggle (`Notify me when driver is close`) on the Live Order Tracking screen. Never prompt during onboarding or browsing. |
| **Pre-Prompt Framing** | Inline card or bottom sheet on Order Confirmation (required so we don't burn the OS prompt before the shopper understands it's transactional, not marketing):<br>• **Title:** `Know the moment your groceries arrive`<br>• **Body:** `Get an alert when your driver is 5 minutes away and when your order is at your door. Delivery updates only.`<br>• **Primary CTA:** `Turn On Arrival Alerts` → triggers OS dialog.<br>• **Secondary CTA:** `Not Now` → dismisses card; suppress re-prompting for 2 orders (still accessible via the Live Tracking toggle). |
| **OS Request & Keys** | • **iOS:** `UNUserNotificationCenter.current().requestAuthorization(options: [.alert, .sound, .badge])`.<br>• **Android:** Request `android.permission.POST_NOTIFICATIONS` on Android 13+ (API 33+). Pre-API 33 is granted at install. Register a dedicated `NotificationChannel` (`id: "delivery_arrival_alerts"`, `IMPORTANCE_HIGH`) separate from promotional channels. |
| **On "Don't Allow"** | Keep Order Confirmation and Live Tracking fully functional:<br>• Replace the opt-in card with a muted inline notice on the Live Tracking screen: `Arrival alerts are off. Keep this screen open for live ETA updates, or turn on notifications in Settings.`<br>• Provide a direct notification-settings link (`UIApplication.openNotificationSettingsURLString` on iOS 16+; `Settings.ACTION_APP_NOTIFICATION_SETTINGS` on Android).<br>• If phone number is on file, offer a one-tap **Get SMS Arrival Texts Instead** fallback link.<br>• Never re-prompt with a modal on future checkouts once denied. |

---

## 2. Haptic Feedback Map

### Platform Mapping Table

| Interaction | UX Intent | iOS (`UIKit` / `SwiftUI`) | Android (`View` / `VibrationEffect`) | Timing & Guardrails |
| :--- | :--- | :--- | :--- | :--- |
| **(a) Successful barcode scan** | Unmistakable positive confirmation while eyes are on the physical item. | `UINotificationFeedbackGenerator()`<br>`.notificationOccurred(.success)` | API 30+: `HapticFeedbackConstants.CONFIRM`<br>API < 30: `VibrationEffect.createOneShot(40, DEFAULT_AMPLITUDE)` | Call `prepare()` on iOS when the camera session starts. Add a **1.5s cooldown** per scan so holding the camera on the barcode doesn't buzz repeatedly. |
| **(b) Unrecognized barcode error** | Distinct negative cue so the shopper knows immediately without reading the screen. | `UINotificationFeedbackGenerator()`<br>`.notificationOccurred(.error)` | API 30+: `HapticFeedbackConstants.REJECT`<br>API < 30: `createWaveform([0, 35, 60, 35], [0, 180, 0, 180], -1)` | Throttle **once per unique barcode string** per camera session (reset if the barcode leaves the viewfinder for >2s). Pair with red reticle shake + manual search CTA. |
| **(c) Tapping `+/-` on cart quantity stepper** | Lightweight, crisp mechanical tick for rapid repeated taps without fatigue. | **Standard `+/-`:** `UISelectionFeedbackGenerator().selectionChanged()` *(or `UIImpactFeedbackGenerator(style: .light)` at intensity `0.7`)*<br>**Boundary (remove at `1→0` or max-qty cap):** `UIImpactFeedbackGenerator(style: .rigid).impactOccurred()` | **Standard `+/-`:** `HapticFeedbackConstants.SEGMENT_FREQUENT_TICK` (API 34+) / fallback `CLOCK_TICK`<br>**Remove (`1→0`):** `CONTEXT_CLICK`<br>**Max-qty cap:** `REJECT` | Fire on tap commit. Keep a single reused generator instance on the stepper view to avoid allocation overhead during rapid taps. |
| **(d) Scrolling through the produce aisle list** | **No haptics.** Continuous scroll haptics cause tactile fatigue, drain battery, and violate platform guidelines. | **None** | **None** | **Strictly 0 haptics** during normal list scrolling/flinging. *Only exception:* if you add an A–Z fast-scrubber thumb, fire `selectionChanged()` / `CLOCK_TICK` on discrete section letter changes. |
| **(e) Tapping primary Checkout button** | Deliberate, weighty cue signaling a high-commitment transition. | `UIImpactFeedbackGenerator(style: .medium).impactOccurred()` | API 30+: `VibrationEffect.createPredefined(EFFECT_HEAVY_CLICK)` *(or `View.performHapticFeedback(CONTEXT_CLICK)`)*<br>API < 30: `HapticFeedbackConstants.KEYBOARD_TAP` | Fire on **touch-up inside** (action commit), never on touch-down (in case the user drags off to cancel). If the button submits final payment, fire `.medium` on tap and `.success` / `CONFIRM` only after server order confirmation. |

### Engineering Implementation Notes
1. **Respect OS settings:** On Android, prefer `view.performHapticFeedback(constant)` **without** `FLAG_IGNORE_VIEW_SETTING` so system haptic toggles and Battery Saver are honored. If using `Vibrator`/`VibratorManager` for pre-API 30 fallbacks, check `Settings.System.HAPTIC_FEEDBACK_ENABLED`. On iOS, `UIFeedbackGenerator` automatically respects System Haptics and Low Power Mode.
2. **Pre-warm generators (iOS):** Call `.prepare()` ~100–200ms before time-sensitive events (e.g., when opening the barcode scanner or on `touchDown` of the Checkout button) to wake the Taptic Engine and eliminate latency.
3. **Never haptic-only:** Every haptic event must pair with a simultaneous visual state change (reticle flash, quantity number update, button press state, or inline error) for shoppers with haptics disabled or devices without linear actuators.
