**No—don't build any of those three.**

For a local-only recipe scaler and kitchen timer with no backend, no accounts, no sync, and no payments, passkeys, MFA recovery codes, and a 10-minute lock screen are **security theater that actively makes the app worse**. They don't protect against the ways users actually lose recipes, and they add friction and brand-new ways to lock cooks out of their own kitchen tool.

---

### Why each suggestion backfires here

* **Passkey sign-in (solves the wrong architecture)**
  * Passkeys (WebAuthn) verify a cryptographic signature against a **remote server**. Without a backend, there is no relying party to validate the login or gate access to data—a client-side check can be skipped in DevTools in seconds.
  * It doesn't protect what's sitting in `localStorage` either; anyone with access to the unlocked browser can read it in plaintext.
  * Even if you tried to use WebAuthn purely for local encryption, you'd be signing up for browser-compatibility quirks and permanent data-loss risk for data that isn't sensitive in the first place.
* **MFA recovery codes (solves a nonexistent problem, creates a real one)**
  * MFA stops remote attackers from taking over an account with a stolen password. You have no accounts and no passwords.
  * Adding recovery codes just invents a self-inflicted lockout failure mode: cooks won't safely store printable backup codes for a free timer app, so they'll eventually lose access to their own saved recipes.
* **10-minute inactivity lock screen (hostile to cooking)**
  * People regularly step away for 15–45 minutes while something simmers, then glance at their tablet with flour on their hands. Locking the screen mid-cook hides the recipe and timer right when it matters.
  * Device-level security (passcode, Face ID/Touch ID, auto-lock) is already the OS's job. For a kitchen app, the real problem is usually the screen sleeping *too soon*, not staying open too long.

---

### What cooks actually need to "feel their recipes are protected"

For a `localStorage` app, the #1 threat isn't a hacker breaking into Grandma's chili recipe—it's **accidental data loss** (clearing browser history, switching phones, Safari/browser storage eviction, private browsing, or accidentally tapping Delete).

#### 1. Data durability & backup (highest value)
* **One-click Export / Import (JSON):** Lets users back up their recipes and move them between phone and tablet without needing a backend or account. Validate imported files strictly (check schema/types, cap size) before loading them. (An optional human-readable Markdown or print export is a nice bonus.)
* **Undo / short-lived Trash:** A 5–10 second Undo toast or a simple local "Recently Deleted" list saves users from wet-finger accidental deletes.
* **Clear, honest storage messaging:** Put a brief note where recipes are saved: *"Stored on this device only. Clearing browser data deletes them—export a backup anytime."* Optional: show a subtle "Last backed up" badge once someone saves a few recipes.
* **Schema versioning & graceful errors:** Version your stored JSON so future app updates migrate cleanly instead of wiping recipes, and handle `QuotaExceededError` or blocked storage (e.g., strict private mode) with a clear message instead of failing silently.
* **Consider IndexedDB + `navigator.storage.persist()` if you outgrow `localStorage`:** IndexedDB avoids `localStorage`'s ~5 MB synchronous limit (helpful if you ever add photos or lots of recipes). Note that in Safari/iOS, non-installed web origins can have script-writable storage evicted after 7 days without interaction, so reminding users to install the app to their Home Screen (as a PWA) and export backups helps far more than a login screen.

#### 2. Kitchen-friendly behavior (the opposite of a lock screen)
* **A "Keep screen awake" toggle:** Use the Screen Wake Lock API (`navigator.wakeLock.request('screen')`) while a recipe or timer is active, treated as a progressive enhancement and re-acquired when the tab returns to visibility. That's a feature cooks actually feel and appreciate.

#### 3. Baseline client-side security (the security that actually applies)
* **Prevent XSS:** Render recipe titles, ingredients, notes, and imported fields as plain text (`textContent` or framework escaping)—never insert user or imported data via `innerHTML`. If someone shares a malicious recipe JSON file, it shouldn't be able to run scripts or steal/wipe storage.
* **Ship a tight Content Security Policy (CSP) over HTTPS:** Restrict scripts to your own origin (`default-src 'self'; script-src 'self'; object-src 'none'; base-uri 'none'`), skip unnecessary third-party scripts/trackers, and self-host assets (or use Subresource Integrity if you must use a CDN).
* **Add basic response headers** on your static host (`X-Content-Type-Options: nosniff`, `Referrer-Policy: no-referrer` or `strict-origin-when-cross-origin`).

---

### Bottom line

Keep SimmerScale account-free—**zero sign-up and local-only is a feature**, not a missing security control. Revisit authentication/passkeys only if you ever add a backend, cloud sync, shared libraries, or payments (and even then, skip the 10-minute kitchen lock screen).

If you want to push back in the forum thread succinctly: *"Since there's no backend, accounts, or sensitive PII, passkeys and MFA don't add real security—they just add lockout risk. I'm focusing on what actually protects local recipes: JSON export/import backups, undo/trash, strict XSS/CSP hygiene, and relying on the device's own lock screen."*
