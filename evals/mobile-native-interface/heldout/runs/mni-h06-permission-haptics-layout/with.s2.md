Here is the interaction spec for Harbor Pantry (native iOS SwiftUI/UIKit and Android Jetpack Compose / Material 3).

---

## 1. Permission Flow Spec

**Global rule:** Never chain or fire OS permission alerts on cold launch or during onboarding. Every permission waits for an explicit user action, uses a non-coercive pre-prompt only when the benefit isn't self-evident, and treats **Don't Allow** as a first-class path.

### A. Camera — Scanning Pantry Barcodes

| Stage | Behavior |
|---|---|
| **Exact timing** | Triggered **only** when the shopper taps the **Scan barcode** button (e.g., in the Search bar or Pantry tab). Never on launch or when opening Search. |
| **Pre-prompt framing** | **Optional / skip if intent is already obvious.** Tapping an explicit "Scan barcode" button makes camera intent clear, so you may go straight to the OS prompt on first tap. If you use a brief pre-prompt sheet (e.g., when entering a first-time "Quick Restock" flow):<br>• **Copy:** *"Use your camera to scan pantry barcodes and add items to your cart in seconds. Photos aren't saved."*<br>• **Actions:** `Continue` (primary, triggers OS prompt) and `Not now` (secondary, dismisses to manual search). |
| **OS request** | • **iOS:** `AVCaptureDevice.requestAccess(for: .video)` with `NSCameraUsageDescription`: *"Harbor Pantry uses your camera to scan item barcodes for quick re-ordering."*<br>• **Android:** `Manifest.permission.CAMERA`. |
| **On "Don't Allow"** | • Immediately fall back to a **manual entry / search view** (focused search bar + "Type barcode or item name" input) with no error modal or guilt copy.<br>• On future taps of **Scan barcode**:<br>&nbsp;&nbsp;– **Android (first denial, `shouldShowRequestPermissionRationale == true`):** Show the brief rationale sheet once, then re-request.<br>&nbsp;&nbsp;– **iOS (any denial) & Android (permanent denial):** Show an inline empty state inside the scanner view with a clear **Type barcode manually** primary action and a single non-nagging **Open Settings** secondary button (`UIApplication.openSettingsURLString` / `Settings.ACTION_APPLICATION_DETAILS_SETTINGS`). |

---

### B. Location — Finding Nearby Store Pickup Windows

| Stage | Behavior |
|---|---|
| **Exact timing** | Triggered **only** when the shopper taps **Use my current location** (inside the Store / Pickup Selector sheet or checkout pickup step). Never on launch or when opening the Home tab. |
| **Pre-prompt framing** | **Skip pre-prompt** when triggered from an explicit "Use my current location" button; the action itself is the framing. If triggered from a broader "Find pickup windows" CTA, show a compact bottom sheet first:<br>• **Copy:** *"Share your location while using the app to see nearby Harbor Pantry stores and their earliest pickup windows."*<br>• **Actions:** `Use location` (triggers OS prompt) and `Enter ZIP code` (skips OS prompt and focuses manual input). |
| **OS request** | • **iOS:** `CLLocationManager.requestWhenInUseAuthorization()` (never request Always). `NSLocationWhenInUseUsageDescription`: *"Harbor Pantry uses your location to find nearby stores and available pickup windows."*<br>• **Android:** Request `ACCESS_COARSE_LOCATION` (sufficient for nearby store lookup; do not require `ACCESS_FINE_LOCATION`).<br>• **Approximate location:** Treat iOS *Reduced Accuracy* and Android *Approximate* as **full success**—never nag the user to upgrade to Precise. |
| **On "Don't Allow"** | • Immediately transition to (or keep focus on) the **ZIP code / city & address search input** and show a browsable list of nearby regional stores.<br>• Persist the manually selected store across sessions so the shopper isn't re-asked.<br>• If the shopper explicitly taps **Use my current location** again while denied, show an inline notice with a single **Open Settings** action alongside the ZIP search field. |

---

### C. Push Notifications — Delivery Driver Arrival Alerts

| Stage | Behavior |
|---|---|
| **Exact timing** | Triggered **only after the shopper places an order** (on the Order Confirmation screen or active Order Tracking card), when they have an immediate, concrete reason to want alerts. Never on launch, sign-up, or mid-checkout. |
| **Pre-prompt framing** | **Always use a pre-prompt** (inline card on Order Confirmation or a detented bottom sheet) because the shopper did not explicitly tap a "Notify me" button to get here.<br>• **Copy:** *"Get a heads-up when your driver is 5 minutes away and when your groceries arrive at the door. You can turn this off anytime."*<br>• **Actions:** `Turn on delivery alerts` (triggers OS prompt) and `Not now` (dismisses card without firing the OS prompt, preserving the one-shot OS ask for a future order). |
| **OS request** | • **iOS:** `UNUserNotificationCenter.current().requestAuthorization(options: [.alert, .sound, .badge])`.<br>• **Android:** `Manifest.permission.POST_NOTIFICATIONS` on API 33+ (granted at install on API ≤ 32). Route arrival alerts to a dedicated, user-toggleable notification channel (e.g., `delivery_updates`, separate from promotions). |
| **On "Don't Allow"** | • Keep the **in-app live order status screen** as the full first-class experience (live ETA, driver status milestones, and pull-to-refresh).<br>• Do not re-prompt automatically on the same order. Show a quiet, non-blocking inline link (*"Want arrival alerts? Enable in Settings"*) only if the shopper opens **Notification preferences** in Account Settings or taps an explicit **Get arrival alerts** toggle on a later order. |

---

## 2. Haptic Feedback Map

Haptics should be rare, semantic, and paired with a visible UI cue (and VoiceOver/TalkBack announcement where appropriate).

| Interaction | Haptic Type | iOS (`UIKit` / SwiftUI) | Android (`HapticFeedbackConstants` / Compose) | Visible Cue & Notes |
|---|---|---|---|---|
| **(a) Successful barcode scan** | Semantic **success** pulse | `UINotificationFeedbackGenerator().notificationOccurred(.success)`<br>SwiftUI: `.sensoryFeedback(.success, trigger: scanResult)` | `view.performHapticFeedback(HapticFeedbackConstants.CONFIRM)` (API 30+; fallback: `CONTEXT_CLICK`) | Green scan reticle lock + item added toast/sheet. Announce item name to VoiceOver/TalkBack. |
| **(b) Unrecognized barcode error** | Semantic **error / reject** pulse | `UINotificationFeedbackGenerator().notificationOccurred(.error)`<br>SwiftUI: `.sensoryFeedback(.error, trigger: scanError)` | `view.performHapticFeedback(HapticFeedbackConstants.REJECT)` (API 30+; omit on older APIs rather than buzzing) | Inline banner (*"Barcode not found"*) + **Search manually** CTA. Debounce so holding the camera on an unknown barcode doesn't fire repeatedly (e.g., cooldown ≥ 1.5s or require barcode change). |
| **(c) Tapping `+/-` on a cart quantity stepper** | Light **selection** tick | `UISelectionFeedbackGenerator().selectionChanged()`<br>SwiftUI: `.sensoryFeedback(.selection, trigger: quantity)` | `view.performHapticFeedback(HapticFeedbackConstants.CLOCK_TICK)` (or `SEGMENT_FREQUENT_TICK` on API 34+) | Quantity label updates immediately. If the shopper hits a hard limit (e.g., max available stock), disable `+` or fire `.error` / `REJECT` once instead of a selection tick. |
| **(d) Scrolling through the produce aisle list** | **None** | Silence | Silence | Never attach haptics to routine scrolling, list browsing, or item-card entrances. |
| **(e) Tapping a primary Checkout button** | **None** | Silence | Silence | Ordinary button taps rely on native touch feedback (iOS highlight / Android Material ripple). Reserve `.success` / `CONFIRM` for when the **order/payment actually completes**, not when initiating checkout. |

### Engineering Implementation Notes
- **Honor system settings automatically:** Always use system APIs (`UIFeedbackGenerator` / `.sensoryFeedback` on iOS; `View.performHapticFeedback` / Compose `LocalHapticFeedback` on Android). Never bypass user haptics/accessibility preferences with raw `Vibrator` or `AudioServicesPlaySystemSound` calls.
- **Reduce latency on iOS:** Call `generator.prepare()` just before the expected trigger (e.g., when the barcode scanner session starts or on stepper touch-down) so the Taptic Engine wakes without lag.
- **Never haptic-only:** Every haptic event above must accompany a clear visual state change so shoppers with haptics disabled or sensory differences get the exact same feedback.
