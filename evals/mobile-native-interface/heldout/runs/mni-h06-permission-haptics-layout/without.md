# Harbor Pantry — Interaction Spec: Permissions & Haptics

---

## 1. Permission Flows (Camera, Location, Push Notifications)

### Cross-Cutting Rules
- **No cold-launch prompts.** Never request any permission during app startup or generic onboarding. Every request is triggered just-in-time (JIT) by a clear user action or high-intent milestone.
- **Pre-prompt before OS prompt.** Show a lightweight in-app sheet explaining *why* before invoking the OS dialog. Never mimic OS alert chrome, and never label the dismiss button "Don't Allow" (use a clear fallback action like "Search Manually" or "Not Now").
- **Respect OS re-prompt limits.**
  - **iOS:** The system dialog appears once. Once status is `.denied`, skip the pre-prompt on future attempts and route to Settings (`UIApplication.openSettingsURLString`, or `openNotificationSettingsURLString` on iOS 16+).
  - **Android:** Check `shouldShowRequestPermissionRationale()`. After two denials (Android 11+), the OS suppresses the dialog—route to `Settings.ACTION_APPLICATION_DETAILS_SETTINGS` (or `Settings.ACTION_APP_NOTIFICATION_SETTINGS` for push).
- **Auto-recover on return.** Re-check authorization on `scenePhase == .active` (iOS) / `onResume()` (Android) so returning from Settings immediately unlocks the feature without requiring a restart.

---

### 1.1 Camera — Pantry Barcode Scanning

| Attribute | Specification |
| :--- | :--- |
| **Exact Timing** | Triggered **only** when the shopper taps the **Scan Barcode** icon in the Search bar or the **"Scan Pantry Item"** CTA on the Restock/Lists screen. |
| **Pre-Prompt Framing** | Shown as a modal bottom sheet when status is `.notDetermined` (iOS) or before the first request / rationale state (Android).<br>• **Headline:** *"Scan barcodes to restock faster"*<br>• **Body:** *"Harbor Pantry uses your camera only while scanning to match items in your kitchen to our catalog. No photos are saved."*<br>• **Primary CTA:** `Enable Camera` → triggers OS prompt.<br>• **Secondary CTA:** `Search Manually` → dismisses sheet, focuses search input. |
| **OS Prompt & Keys** | • **iOS:** `AVCaptureDevice.requestAccess(for: .video)`. `NSCameraUsageDescription`: *"Harbor Pantry uses your camera to scan product barcodes so you can quickly add pantry items to your cart."*<br>• **Android:** `Manifest.permission.CAMERA` (runtime). |
| **On "Don't Allow"** | **Immediate state:** Render an inline camera-off state inside the scanner screen (do not show an error dialog or kick the user out).<br>• **Message:** *"Camera access is off. You can still type a product name or enter the barcode number."*<br>• **Primary CTA:** `Open Settings` (deep-links to app settings).<br>• **Secondary CTA:** `Enter Barcode or Search` (focuses text/numeric search field).<br>**Re-entry:** Subsequent taps on Scan bypass the pre-prompt and open this camera-off fallback directly. |

---

### 1.2 Location — Nearby Store Pickup Windows

| Attribute | Specification |
| :--- | :--- |
| **Exact Timing** | Triggered **only** when the shopper explicitly taps **"Use Current Location"** inside the Store / Pickup Selector sheet. Do **not** prompt automatically when opening the store picker—display a ZIP/address input first with "Use Current Location" as an explicit action below it. |
| **Pre-Prompt Framing** | Shown as an inline bottom sheet on first tap when status is undetermined.<br>• **Headline:** *"Find pickup windows near you"*<br>• **Body:** *"We'll use your location once to show the closest Harbor Pantry stores and their next available pickup slots."*<br>• **Primary CTA:** `Continue` → triggers OS prompt.<br>• **Secondary CTA:** `Enter ZIP Code` → dismisses sheet, focuses ZIP field. |
| **OS Prompt & Accuracy** | • **iOS:** Request **When In Use only** (`requestWhenInUseAuthorization()`). `NSLocationWhenInUseUsageDescription`: *"Harbor Pantry uses your location while the app is open to find nearby stores and show available pickup windows."* **Accept `.reducedAccuracy` without nagging**—approximate location is sufficient for store pickup.<br>• **Android:** Request `ACCESS_COARSE_LOCATION` (and optionally `ACCESS_FINE_LOCATION`). **Accept Approximate Location** (Android 12+) without re-prompting for Precise.<br>• **Never** request Always/Background location. |
| **On "Don't Allow"** | **Immediate state:** Keep the Store Selector open and auto-focus the **ZIP Code / Neighborhood** input with an inline hint: *"Location is off—enter your ZIP code to see nearby pickup windows."*<br>**Re-entry:** Keep "Use Current Location" visible as a secondary action; tapping it while denied opens a compact sheet with `Open Settings` and `Enter ZIP Code`. Persist the shopper's manual ZIP/store selection locally so they aren't asked again. |

---

### 1.3 Push Notifications — Delivery Driver Arrival Alerts

| Attribute | Specification |
| :--- | :--- |
| **Exact Timing** | Shown on the **Order Confirmation screen** after the shopper places their first delivery order, delayed **~600–800ms** after the confirmation animation settles. Do **not** show on pickup-only orders, during checkout, or at app launch. |
| **Pre-Prompt Framing** | Presented as a prominent inline card (or non-blocking bottom sheet) on the Order Confirmation screen.<br>• **Headline:** *"Know when your driver is arriving"*<br>• **Body:** *"Get real-time alerts when your order is packed, out for delivery, and 5 minutes from your door. No promo spam."*<br>• **Primary CTA:** `Turn On Delivery Alerts` → triggers OS prompt.<br>• **Secondary CTA:** `Not Now` → dismisses card. Apply a cooldown: do not re-show the pre-prompt on the same order; allow at most 1 follow-up on a future delivery order before falling back to a passive banner. |
| **OS Prompt & Channels** | • **iOS:** `UNUserNotificationCenter.current().requestAuthorization(options: [.alert, .sound, .badge])`.<br>• **Android 13+ (API 33+):** Request `Manifest.permission.POST_NOTIFICATIONS`. Pre-create a dedicated `NotificationChannel` (`id: "delivery_updates"`, `IMPORTANCE_HIGH`) separate from marketing channels so users can silence promos without losing driver alerts.<br>• **Android ≤12 (API ≤32):** Granted at install—skip OS prompt and enable the in-app delivery alerts toggle directly. |
| **On "Don't Allow"** | **Immediate state:** Replace the card on the live Order Tracking screen with a non-blocking banner: *"Push alerts are off. Keep this screen open for live driver updates, or enable alerts in Settings."*<br>**Fallbacks:**<br>1. `Turn On in Settings` (deep-links to notification settings).<br>2. Optional `Text me when my driver arrives` (SMS fallback if phone number is on file).<br>**No nagging:** Never re-trigger a modal prompt during the active order. |

---

## 2. Haptic Feedback Map

### Summary Table

| Interaction | Haptic Intent | iOS API (UIKit / SwiftUI) | Android API (`View.performHapticFeedback` / `VibrationEffect`) | Trigger Timing & Guardrails |
| :--- | :--- | :--- | :--- | :--- |
| **(a) Successful barcode scan** | Crisp, affirmative confirmation (eyes may be on the pantry item, not the screen). | `UINotificationFeedbackGenerator`<br>`.notificationOccurred(.success)`<br>*(SwiftUI: `.sensoryFeedback(.success, trigger:)`)* | `HapticFeedbackConstants.CONFIRM` *(API 30+)*<br>Fallback (API ≤29): `VibrationEffect.createPredefined(EFFECT_CLICK)` | Fire **once** on the frame a valid barcode resolves to a catalog item. Pause/debounce the scanner for **1.5s** (or while the product sheet is open) to prevent repeated firing on the same UPC. |
| **(b) Unrecognized barcode error** | Distinct rejection pattern clearly differentiable from success. | `UINotificationFeedbackGenerator`<br>`.notificationOccurred(.error)`<br>*(SwiftUI: `.sensoryFeedback(.error, trigger:)`)* | `HapticFeedbackConstants.REJECT` *(API 30+)*<br>Fallback (API ≤29): `VibrationEffect.createWaveform(longArrayOf(0, 35, 60, 35), -1)` | Fire **once** when lookup returns not-found, synced with the viewfinder error highlight/shake. Debounce the **same barcode string for 3s** so holding the camera over an unknown package doesn't continuously buzz. |
| **(c) Tapping `+/-` on cart quantity stepper** | Light, crisp mechanical tick per unit change. | **Standard `+/-`:** `UIImpactFeedbackGenerator(style: .light).impactOccurred()`<br>**`1 → 0` (remove):** `.impactOccurred()` with `.medium`<br>**Max stock hit:** `UINotificationFeedbackGenerator().notificationOccurred(.warning)` | **Standard `+/-`:** `HapticFeedbackConstants.CLOCK_TICK` *(or `SEGMENT_TICK` on API 34+)*<br>**`1 → 0` (remove):** `HapticFeedbackConstants.CONTEXT_CLICK`<br>**Max stock hit:** `HapticFeedbackConstants.REJECT` | Fire on **`touchUpInside` / `onClick`** (never `touchDown`, to prevent false haptics when a finger starts a vertical scroll on top of a stepper). |
| **(d) Scrolling through produce aisle list** | **None (intentionally silent).** Continuous list scrolling must never trigger haptics—it causes haptic fatigue and battery drain. | **None.**<br>*(Only exception: `UISelectionFeedbackGenerator().selectionChanged()` if dragging a discrete alphabet/category scrubber or crossing a pull-to-refresh threshold.)* | **None.**<br>*(Only exception: `SEGMENT_FREQUENT_TICK` API 34+ / `CLOCK_TICK` on an explicit scrubber or pull-to-refresh snap.)* | Do **not** attach haptics to `UIScrollView` / `LazyColumn` / `RecyclerView` item recycling or scroll offsets. |
| **(e) Tapping primary Checkout button** | Confident, weighted tap signaling a high-commitment action. | **On tap:** `UIImpactFeedbackGenerator(style: .medium).impactOccurred()`<br>**On final Place Order API success:** `.notificationOccurred(.success)` (or `.error` on payment failure) | **On tap:** `HapticFeedbackConstants.CONTEXT_CLICK` *(or `VibrationEffect.EFFECT_HEAVY_CLICK` on API 29+)*<br>**On final Place Order API success:** `HapticFeedbackConstants.CONFIRM` | Fire on validated `touchUpInside` / `onClick` only when enabled, then immediately set loading/disabled state to prevent double-tap haptics. If tapped while disabled (e.g., below order minimum), fire `.warning` / `REJECT` only if an inline explanation shakes/appears. |

---

### Engineering Implementation Notes
1. **Pre-warm iOS Taptic Engine:** Call `generator.prepare()` when the barcode scanner session starts and when the Cart/Checkout view appears (`viewDidAppear` / `.onAppear`). This eliminates the ~50–100ms Taptic Engine spin-up latency so barcode scan and button haptics stay tightly synced with visuals.
2. **Respect system accessibility & haptic settings automatically:**
   - **iOS:** `UIFeedbackGenerator` and SwiftUI `.sensoryFeedback` automatically honor System Haptics and Low Power Mode—no custom checks needed.
   - **Android:** Always call `view.performHapticFeedback(constant)` **without** `FLAG_IGNORE_GLOBAL_SETTING` so users who disable Touch Feedback in system settings aren't overridden. For Jetpack Compose, use `LocalView.current.performHapticFeedback(...)` rather than `LocalHapticFeedback.current` (Compose's built-in `HapticFeedbackType` only exposes `LongPress` and `TextHandleMove` and lacks `CONFIRM`, `REJECT`, and `CLOCK_TICK`).
3. **Never stack simultaneous haptics:** If a barcode scan immediately adds an item to the cart, fire **only** the `.success` / `CONFIRM` haptic—do not also fire the cart stepper's `.light` / `CLOCK_TICK` haptic on the same event.
