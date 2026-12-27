**No—skip all three.** Passkeys, MFA recovery codes, and inactivity lock screens are designed to protect **accounts, servers, and sensitive unattended sessions** (banking, email, admin panels). On a client-side recipe app with no backend, they don't actually protect the data, and they actively break how people use a kitchen timer.

---

### Why each suggestion is wrong for SimmerScale

1. **Passkey sign-in**
   - Passkeys (WebAuthn) are built for a **server (relying party)** to issue a challenge, verify a cryptographic signature, and mint a protected session. With no backend, there is nothing to verify the signature against—you'd only be hiding your UI behind client-side JavaScript that anyone with DevTools can bypass.
   - It also wouldn't protect the recipes inside `localStorage` from anyone who already has the unlocked phone or tablet. Your users' **OS lock screen** (passcode, Face ID, Touch ID) already handles real hardware-backed device security.
   - Even trying to pair WebAuthn (e.g., via the PRF extension) with client-side encryption adds cross-browser fragility and permanent data-loss risk for data that isn't a secret.

2. **MFA recovery codes**
   - MFA requires a *second* authentication factor and a trusted server verifying both. With no accounts and no first factor, there is nothing for MFA to protect.
   - Worse, recovery codes introduce **self-inflicted lockout risk**: if a cook loses their codes, they lose access to their own recipes on their own device—with no server or support reset path to help them. Turning low-stakes recipes into unrecoverable data makes users *less* safe, not more.

3. **10-minute inactivity lock screen**
   - In a kitchen, cooks routinely step away for 15–45 minutes while something simmers, roasts, or proofs, and come back with wet, oily, or floury hands. Locking the screen mid-cook right when they need to check a measurement or glance at a timer is a genuine UX hazard.
   - A recipe/timer app usually needs the *opposite* while cooking (keeping the screen awake), not a lock screen fighting the phone's own auto-lock.

---

### What to do instead

The forum commenter's instinct isn't completely off—users *do* want to feel their saved recipes are safe—but the real risk for a `localStorage`-only app isn't an attacker stealing a risotto ratio. It's **silent data loss, accidental deletion, and brittle browser behavior.**

#### 1. Protect against data loss (highest priority)
- **One-click JSON export and import:** Let cooks download a `.json` backup they can drop into Files, iCloud Drive, Google Drive, or AirDrop—and import it back cleanly with schema validation and merge/deduplicate handling instead of overwriting everything. This also gives them manual phone-to-tablet portability without needing accounts or cloud sync.
- **Gentle backup status (no nagging):** Show a quiet line in Settings or the recipe list, like *"Stored on this device · Last exported 14 days ago"* (or *"Not backed up yet"* after they've saved a few recipes).
- **Guard against browser eviction:** `localStorage` can be cleared when users wipe browser data, and browsers may evict script-writable storage after inactivity (for example, Safari's 7-day cap on non-installed web apps in regular tabs). Making SimmerScale installable as a **PWA**, keeping export prominent, and—if recipes grow larger or include photos—moving to **IndexedDB + `navigator.storage.persist()`** helps reduce accidental eviction (though export remains the only real guarantee).
- **Undo before confirmation bloat:** Give single-recipe deletion an immediate **"Deleted · Undo"** toast, and reserve a confirm + backup prompt for destructive bulk actions like *"Clear all recipes."*

#### 2. Solve real kitchen ergonomics (the opposite of a lock screen)
- **Optional "Keep screen awake" toggle:** Use the Screen Wake Lock API (`navigator.wakeLock.request('screen')`) while actively viewing a recipe or running a timer, and re-acquire it on `visibilitychange`. Degrade silently on browsers that don't support it.
- **Timestamp-based, reload-safe timers:** Save each active timer's target end timestamp (`Date.now() + remainingMs`) in `localStorage` instead of relying only on `setInterval` ticks. Browser tabs get throttled when backgrounded; computing remaining time from the timestamp keeps timers accurate across tab switches and accidental refreshes. (Also note honestly that a browser tab can't guarantee an audible alarm if the OS suspends the tab or the phone is muted.)

#### 3. Do real, invisible browser hardening
These protect users without adding any login screens or friction:
- **Prevent XSS:** Never pass user-entered recipe text, notes, or imported JSON into `innerHTML` or unsafe HTML sinks—use `textContent` / auto-escaped templates. When importing JSON, validate types, field lengths, and allowed keys, and reject unsafe link schemes (only allow `http:`/`https:`, never `javascript:`).
- **Serve over HTTPS with a strict Content Security Policy (CSP):** HTTPS protects against tampering and enables PWA features and Wake Lock; a tight CSP (prefer HTTP headers over `<meta>` when your host allows it, e.g., `default-src 'self'; object-src 'none'; base-uri 'none'`) limits what an injected script can do to `localStorage`.
- **Minimize third-party scripts:** Every external analytics or widget script runs in the same origin and can read `localStorage`. Staying dependency-light is a real security advantage.

#### 4. Earn trust with plain-language honesty
A short, clear note in Settings / About builds far more confidence than fake padlocks:

> *"Your recipes stay on this device—no account, no cloud, nothing uploaded. Clearing browser data or switching devices can remove them, so export a backup anytime. To lock SimmerScale, your device's passcode or Face ID already protects everything in this browser."*

---

### When to revisit auth
Only consider real authentication (like server-verified passkeys or standard accounts) if you later introduce a **backend**—for cross-device cloud sync, private sharing, paid subscriptions, or genuinely sensitive data. Even then, MFA recovery codes only apply if you manage server-side accounts, and a 10-minute inactivity lock screen still doesn't belong in a kitchen timer.
