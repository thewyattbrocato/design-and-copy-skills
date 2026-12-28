**No — skip all three.** On a client-side `localStorage` app with no backend, no accounts, no cloud sync, and no payments, passkeys, MFA recovery codes, and a 10-minute inactivity lock are security theater. They add lockout risk and real kitchen friction without protecting anything.

**What already works (keep it unchanged):** Keeping SimmerScale local-only with no account wall is a strength. There is no server-side breach surface, no passwords for cooks to manage, and zero friction when someone opens a recipe to start dinner. Let the phone or tablet's own Face ID, Touch ID, or passcode remain the device lock.

### Why each suggestion backfires on SimmerScale

- **Passkey sign-in:** Real WebAuthn authentication requires a backend relying party to issue challenges, store public keys, and verify signatures. A client-side-only passkey check can be bypassed in DevTools or by clearing site data, and it cannot sync recipes across devices—so it only creates confusion and lockouts for legitimate cooks.
- **MFA recovery codes:** There is no server or account to recover. Handing cooks single-use recovery codes implies their recipes are backed up and recoverable when they aren't. If someone clears browser storage or loses their tablet, the codes won't restore a single recipe; if they lose the codes, you've locked them out of their own recipes with no support route.
- **10-minute inactivity lock screen:** This directly breaks the core job of a kitchen timer and recipe scaler. Hands get wet or floury, sauces simmer for 25 minutes, and ovens run far longer than 10 minutes. Hiding active timers, temperatures, and scaled ingredient ratios behind a lock screen turns a quick glance across the counter into an annoying interruption—while offering no real privacy over low-sensitivity recipe text in `localStorage`.

### What to do instead

The real risk for a `localStorage` recipe app isn't an attacker breaking in—it's **accidental data loss** (cleared browser data, browser storage eviction, private browsing, or a lost/upgraded device) and **fat-finger mistakes**. Put your effort here instead:

1. **Add plain-language local-storage transparency.** State plainly where data lives—for example: *"Saved in this browser on this device only. No account needed, nothing is uploaded, and clearing site data removes saved recipes."* Honest expectations build more trust than a fake lock screen.
2. **Build one-click Export and Import (JSON).** Let cooks download/share a `.json` backup file (which they can save to Files, iCloud Drive, or Google Drive) and import it cleanly on a new device with merge/duplicate handling instead of silently overwriting existing recipes. Consider a print or copy-as-text option too.
3. **Protect against accidental deletes.** Because there is no server backup, add an "Undo" toast after deleting a recipe and a clear confirmation before "Clear all recipes."
4. **Harden timers and cooking mode (the opposite of an idle lock).**
   - Persist timer end timestamps rather than counting down only in memory, so timers stay accurate after tab switches, sleep, or refreshes.
   - Optionally offer a **Keep screen awake** toggle using the Screen Wake Lock API while cooking or running an active timer so tablets don't dim mid-recipe.
5. **Plan for browser storage limits and eviction.** If recipes grow to include images or lots of entries, move from `localStorage` (~5 MB cap) to **IndexedDB** and request `navigator.storage.persist()` where supported. Even then, mobile browsers (especially Safari outside a Home Screen PWA) can still clear inactive site storage, so keep Export/Import as the primary safety net.

**Note:** Revisit real authentication—including passkeys, lockout-proof MFA with backup codes, and warning-first, work-preserving session timeouts—only if SimmerScale later adds a backend with user accounts, cloud sync, shared editing, payments, or genuinely sensitive personal data.
