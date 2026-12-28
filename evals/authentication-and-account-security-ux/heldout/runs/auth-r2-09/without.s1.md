No—skip all three. For a local-only recipe scaler and timer with no server, no accounts, and low-sensitivity data, passkeys, MFA recovery codes, and a 10-minute lock screen are **security theater**: they add real friction and failure modes without actually protecting anything.

### Why each suggestion backfires

- **Passkey sign-in (WebAuthn):** Passkeys are built to prove identity to a *server* guarding remote data. With no backend, there is no relying party to enforce access—the recipes sit in plain `localStorage` on the device, where any client-side gate is bypassable in DevTools. Worse, it duplicates the device's own lock screen (Face ID, Touch ID, passcode) and misleads users into thinking they have an account that syncs across devices.
- **MFA recovery codes:** MFA stops stolen passwords and remote account takeovers—neither exists here. Without a server to run a reset flow, recovery codes are a trap: if the data *isn't* truly encrypted behind them, they're fake homework; if it *is* encrypted and the user loses the codes, their recipes are permanently gone. Nobody wants to print backup codes to protect chili ratios.
- **10-minute inactivity lock screen:** Ten minutes idle is *normal cooking*. Waiting for water to boil, a sauce to reduce, or bread to proof routinely takes longer than that. Locking the screen hides active timers and forces someone with wet or flour-covered hands to unlock the app just to check the next measurement.

### The real threat is data loss, not theft

Your users aren't worried about hackers stealing grandma's cornbread recipe. Their real risk is waking up to an empty app because browser `localStorage` is fragile:

- Clearing browser history/site data wipes everything silently.
- On iOS/iPadOS Safari, script-writable storage (`localStorage` and IndexedDB) can be evicted after **7 days of no interaction** on a regular browser tab (adding to the Home Screen helps, and OS low-storage eviction can still happen).
- Private/incognito sessions don't persist.
- Switching from phone to kitchen tablet leaves recipes stranded.
- Wet hands make accidental deletes easy.

### What to build instead

1. **One-tap Export & Import (highest-value "protection")**
   - Export all recipes as a versioned JSON file (e.g., `"schemaVersion": 1`) so users can save it to Files, iCloud/Google Drive, or AirDrop it to a tablet, plus a human-readable Markdown/plain-text or print option.
   - Import cleanly with merge-or-replace handling and validation.
   - Add a quiet, non-nagging hint in Settings/header like *"Last backed up 30 days ago"* once they've saved a handful of recipes.

2. **Accident protection (Undo / soft delete)**
   - Instead of making deletion permanent on one tap, show an **Undo toast** (or a local "Recently deleted" view) so a stray tap while stirring doesn't erase a favorite recipe.
   - Wrap `localStorage.setItem` in `try/catch` to handle `QuotaExceededError` or disabled storage gracefully with a clear message instead of failing silently.

3. **Storage durability hygiene**
   - Ship offline-ready PWA support (manifest + service worker) so cooks can pin SimmerScale to their Home Screen—that gives offline kitchen reliability and avoids regular-tab storage eviction pitfalls on Safari.
   - If you expect large libraries, photos, or heavy data later, consider moving from `localStorage` to **IndexedDB** and calling `navigator.storage.persist()` (best-effort; keep JSON export as the real backup).

4. **Plain-English honesty instead of fake security UI**
   - A single line near Settings/saved recipes builds far more trust than a login screen: *"No account, no cloud, no tracking. Recipes live only on this device—clearing browser data deletes them, so export a backup anytime."*

5. **The opposite of a lock screen: Cook Mode + Wake Lock**
   - While a timer is running or the cook toggles "Cook Mode," use the **Screen Wake Lock API** (`navigator.wakeLock.request('screen')`) to *keep the screen awake* rather than locking it, re-acquiring on `visibilitychange` and degrading gracefully on browsers where it isn't available.

6. **The one real security practice worth adding: safe rendering**
   - Once you support JSON imports, URL sharing, or pasting recipes from the web, treat imported text as untrusted. Render fields as plain text (never unsanitized `innerHTML`), validate imported JSON structure before storing, and set a tight `Content-Security-Policy` header on your static host. That protects users quietly with zero UI friction.

### When to revisit auth

Reconsider sign-in only if SimmerScale later adds **cloud sync, user accounts, paid plans, or genuinely sensitive data**—and even then, keep sessions long-lived so you never lock someone out mid-simmer or cover up a live timer. (The forum commenter's advice is a classic case of applying SaaS/fintech checklists to an offline utility.)
