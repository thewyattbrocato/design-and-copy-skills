**No—do not build any of those three features.** For a backend-free, `localStorage`-only recipe scaler and kitchen timer, passkeys, MFA recovery codes, and a 10-minute inactivity lock are security theater that adds zero real protection while actively breaking the app for home cooks.

### What already works (leave it alone)
Your current zero-account, local-only setup already removes the main attack surface: there is no server database to breach, no credentials to phish, and no network session to hijack. The phone or tablet's own OS lock (Face ID, Touch ID, fingerprint, or device PIN) is already the real boundary protecting data on that device.

### Why each suggestion hurts SimmerScale (ranked by damage)

1. **10-minute inactivity lock screen — actively breaks your core workflow.**
   A recipe scaler and timer is meant to sit untouched on a counter for 15–60 minutes while food simmers or bakes. Locking the screen after 10 minutes forces someone with wet or flour-covered hands to repeatedly unlock just to check a measurement or silence a timer. Meanwhile, anyone holding an unlocked device can still inspect `localStorage` directly in the browser—nothing is actually protected.
2. **MFA recovery codes — guarantees lockouts with nothing to protect.**
   There is no account, password, or second factor to recover. Asking cooks to copy, print, and safeguard single-use recovery codes for dinner recipes adds friction and ensures real users lock themselves out when they lose a note or clear browser storage—with no backend support team to rescue them.
3. **Passkey sign-in — doesn't even work honestly without a server.**
   WebAuthn passkeys verify a user against a relying-party backend that stores public keys and issues challenges. Running a "local passkey" in the browser doesn't encrypt `localStorage` against local access, doesn't sync recipes between devices, and introduces browser-compatibility edge cases and dead ends you would have to maintain forever.

### What to build instead (ranked by real user impact)

Your real risk isn't theft—it's **accidental data loss** (clearing browser data, switching phones, private browsing, or aggressive mobile browser cache eviction) and **losing track of cooking state**.

1. **One-click JSON export and import (backup & restore).**
   - Add **Export recipes** (downloads a plain `.json` file such as `simmerscale-backup-YYYY-MM-DD.json`) and **Import recipes** with safe duplicate handling (merge by ID or prompt Skip / Replace / Keep both) plus a short summary after import.
   - This directly solves the "my recipes disappeared" and "I got a new tablet" problems with no accounts or backend.
2. **Plain-language local storage transparency + calm backup nudge.**
   - State accurately in the recipe library or settings: *"Recipes stay only in this browser on this device. Clearing site data removes them—export a backup anytime."*
   - Don't use alarmist security banners. As a starting point, show a quiet, dismissible "Download a backup" nudge once someone saves 5 recipes or after 30 days since their last export (keeping both numbers easy to tune).
3. **Storage durability and draft safety.**
   - Call `navigator.storage.persist()` where supported so browsers are less eager to evict site data (though Safari/iOS still handles web storage conservatively, which is why export/import still matters).
   - Catch `localStorage` quota errors cleanly with a clear message instead of dropping saves silently.
   - Persist in-progress recipe edits automatically, and store **target end timestamps** (not just an in-memory `setInterval` count) so active timers survive accidental reloads and screen refreshes.
4. **Screen Wake Lock (the opposite of an inactivity lock).**
   - Offer an opt-in **Keep screen awake** toggle via the Screen Wake Lock API while a recipe or timer is active, so the cook's tablet doesn't dim and lock itself mid-recipe.

---

**Two brief notes:**
- **When to actually add auth:** Revisit sign-in, passkeys (via browser autofill/Conditional UI rather than forced pop-ups), MFA with mandatory backup codes, and work-preserving session timeouts only if you introduce a real backend with cross-device cloud sync, paid subscriptions, private sharing, or sensitive server-side data. Even then, keep anonymous local use intact if you can.
- **On that forum feedback:** Advice like passkeys + MFA + idle locks is usually copy-pasted from SaaS, fintech, or admin-portal checklists. If a user genuinely wants recipes hidden from someone borrowing their tablet, the right answer is the device's OS lock or app-lock feature—not app-level credentials bolted onto `localStorage`.
