Here is the concrete interaction spec for **Harbor Pantry** covering permission flows and haptic feedback across iOS and Android.

---

## 1. Permission Flows

### Global Engineering Rules
* **Never prompt on cold launch or onboarding.** Every permission is requested just-in-time (JIT) in response to an explicit user intent.
* **Protect the OS prompt.** Always show an in-app pre-prompt before the first OS dialog (when status is `.notDetermined` on iOS or before the first request on Android). Tapping the secondary action dismisses the pre-prompt **without** invoking the OS dialog.
* **Platform denial handling:**
  * **iOS:** After a single "Don't Allow," the OS will never re-show the dialog. Route subsequent explicit requests to `UIApplication.openSettingsURLString` (or `openNotificationSettingsURLString` on iOS 16+ for push).
  * **Android:** On first denial, `shouldShowRequestPermissionRationale()` returns `true`—show the rationale pre-prompt and allow one OS re-prompt. On second denial (permanently denied), route to `Settings.ACTION_APPLICATION_DETAILS_SETTINGS` (or `ACTION_APP_NOTIFICATION_SETTINGS` for push).
* **Foreground refresh:** Re-check authorization state on `sceneDidBecomeActive` (iOS) / `onResume` (Android) so returning from Settings immediately unlocks the feature.

---

### A. Camera — Pantry Barcode Scanning

* **Exact Timing:** Immediately after the shopper taps the **Scan Barcode** icon in the search bar or Pantry Restock tab.
* **Pre-prompt Framing (Bottom Sheet):**
  * **Title:** `Scan items straight into your cart`
  * **Body:** `Harbor Pantry uses your camera to read product barcodes so you can restock your pantry in seconds.`
  * **Primary CTA:** `Allow Camera` → invokes `AVCaptureDevice.requestAccess(for: .video)` (iOS) / `Manifest.permission.CAMERA` (Android).
  * **Secondary CTA:** `Not Now` → dismisses sheet and focuses the manual search bar.
  * **iOS `NSCameraUsageDescription`:** `Harbor Pantry uses the camera to scan product barcodes and add items to your cart.`
* **When Shopper Taps "Don't Allow":**
  * Render an inline **Camera Unavailable** state inside the scanner screen (do not trap the user in a blocking alert):
    * Message: `Camera access is off. You can still type a barcode or search by product name.`
    * Primary CTA: `Search by Name or UPC` (opens manual UPC/text input).
    * Secondary CTA: `Open Settings` (deep-links to app settings; on Android, re-prompts once first if `shouldShowRequestPermissionRationale` is `true`).

---

### B. Location — Nearby Store Pickup Windows

* **Exact Timing:** Immediately after the shopper taps **Find Nearby Pickup** or **Use Current Location** in the Store/Pickup selector. Never trigger if the shopper taps the ZIP/address input directly.
* **Requested Scope:** **When In Use only** (`requestWhenInUseAuthorization` on iOS; `ACCESS_COARSE_LOCATION` + `ACCESS_FINE_LOCATION` on Android). Never request Always/Background location.
  * *Approximate location guardrail:* If the shopper grants Reduced Accuracy (iOS) or Approximate Location (Android 12+), **accept it without nagging**—city/neighborhood precision is sufficient to sort nearby Harbor Pantry stores.
* **Pre-prompt Framing (Bottom Sheet):**
  * **Title:** `See pickup windows near you`
  * **Body:** `Share your location to sort Harbor Pantry stores by distance and show the earliest available pickup slots.`
  * **Primary CTA:** `Share Location` → triggers OS prompt.
  * **Secondary CTA:** `Enter ZIP Code Instead` → closes sheet and focuses the ZIP input field.
  * **iOS `NSLocationWhenInUseUsageDescription`:** `Harbor Pantry uses your location while using the app to find nearby stores and pickup windows.`
* **When Shopper Taps "Don't Allow":**
  * Automatically focus the **ZIP Code / Address** input with a non-blocking inline banner: `Location is off—enter your ZIP code to see nearby stores and pickup times.`
  * Keep the `Use Current Location` action visible; if tapped again while denied, show a compact prompt with `Open Settings` (or one rationale re-prompt on Android if eligible).

---

### C. Push Notifications — Delivery Driver Arrival Alerts

* **Exact Timing:** On the **Order Confirmation** screen immediately after the shopper's first order is placed (peak intent), or when tapping **Get Delivery Alerts** on an active Order Tracking screen.
  * *Android note:* Runtime `POST_NOTIFICATIONS` is required on Android 13+ (API 33+). On Android 12 and below, notifications are enabled by default; register a high-priority `delivery_updates` notification channel (`IMPORTANCE_HIGH`).
* **Pre-prompt Framing (Embedded Card on Order Confirmation — non-blocking):**
  * **Title:** `Know the minute your groceries arrive`
  * **Body:** `Turn on notifications for live driver arrival alerts, gate-code questions, and item substitutions. No promotional spam.`
  * **Primary CTA:** `Turn On Delivery Alerts` → triggers `UNUserNotificationCenter.requestAuthorization(options: [.alert, .sound, .badge])` (iOS) / `Manifest.permission.POST_NOTIFICATIONS` (Android 13+).
  * **Secondary CTA:** `Maybe Later` → collapses the card and leaves a single-line opt-in banner on the active Order Tracking screen.
* **When Shopper Taps "Don't Allow":**
  * Swap the card to a **Fallback Tracking** state:
    * Reassurance copy: `You can follow your driver live right here in the app.`
    * **SMS fallback:** Offer a one-tap `Text Me Arrival Alerts` toggle (using the account phone number) so critical delivery/substitution updates aren't missed.
    * Subtle link: `Enable Push in Settings` (deep-links to notification settings).
  * **Cooldown:** Suppress the Order Confirmation pre-prompt for **14 days** after a decline unless the user manually taps an opt-in control in Order Tracking or Account Settings.

---

## 2. Haptic Feedback Map

| Interaction | Intent | iOS (`UIKit`) | Android (`View.performHapticFeedback`) | Engineering Guardrails |
| :--- | :--- | :--- | :--- | :--- |
| **(a) Successful barcode scan** | Crisp positive confirmation | `UINotificationFeedbackGenerator()` `.notificationOccurred(.success)` | `HapticFeedbackConstants.CONFIRM` *(API 30+; fallback: `VIRTUAL_KEY`)* | Fire once per capture. Lock scanning or apply a **1200ms cooldown** so holding a barcode in frame doesn't spam haptics. Pair with reticle flash + product sheet reveal. |
| **(b) Unrecognized barcode error** | Distinct error pulse | `UINotificationFeedbackGenerator()` `.notificationOccurred(.error)` | `HapticFeedbackConstants.REJECT` *(API 30+; fallback: `LONG_PRESS`)* | Throttle to **max 1 fire per 2000ms** for the same unrecognized barcode value so pointing at an invalid label doesn't buzz continuously. Pair with inline error message + subtle reticle shake. |
| **(c) Tapping `+/-` on cart quantity stepper** | Light mechanical tick | `UISelectionFeedbackGenerator()` `.selectionChanged()` | `HapticFeedbackConstants.SEGMENT_TICK` *(API 34+; fallback: `CLOCK_TICK`)* | Only fire when the quantity actually changes. If tapping `+` at a hard stock limit, fire `.warning` (iOS) / `REJECT` (Android) instead and show inline limit text. |
| **(d) Scrolling through the produce aisle list** | **None (Silent)** | **No haptic** | **No haptic** | **Do not trigger haptics on standard list scrolling.** Continuous haptics cause motor fatigue and battery drain. *Only exception:* a subtle tick (`UISelectionFeedbackGenerator` / `SEGMENT_FREQUENT_TICK`) if scrubbing a discrete A–Z section index or crossing a pull-to-refresh threshold. |
| **(e) Tapping primary Checkout button** | Confident tactile commit | `UIImpactFeedbackGenerator(style: .medium)` `.impactOccurred()` | `HapticFeedbackConstants.CONTEXT_CLICK` *(fallback: `VIRTUAL_KEY`)* | Fire on valid press-up only (no haptic if button is disabled, e.g., below order minimum). Do **not** duplicate haptics when presenting Apple Pay / Google Pay—let the OS payment sheet own the final authorization haptic. |

### Haptic Implementation Notes
* **Respect system settings automatically:** Use `UIFeedbackGenerator` on iOS and `View.performHapticFeedback()` on Android (avoid raw `Vibrator` calls so you don't require the `VIBRATE` permission or bypass the user's OS-level Touch Feedback toggle).
* **Eliminate Taptic Engine latency on iOS:** Call `.prepare()` on the generator right before the interaction occurs—e.g., when the barcode scanner session starts, or on `.touchDown` for the stepper and Checkout button.
* **Never rely on haptics alone:** Every haptic event above must pair with a visual state change (and an accessibility announcement for VoiceOver/TalkBack on scan success, scan error, and quantity updates).
