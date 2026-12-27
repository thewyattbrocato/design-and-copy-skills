**No—don’t build any of those three.** They are security theater for a local-only tool, provide no real protection for `localStorage` data, and one of them actively breaks the app during cooking.

### What already works (keep it)
Launching straight into the scaler and timer with zero accounts, no login wall, and strictly on-device storage is the right call for SimmerScale’s risk tier. The cook’s phone or tablet OS lock (Face ID, fingerprint, passcode) already handles device-level privacy far better than any in-app auth gate.

### Why each suggestion fails here (ranked by impact)
1. **10-minute inactivity lock screen — actively harms the core workflow (High impact).** Recipes routinely simmer, bake, or rest for 15–60 minutes without anyone touching the screen, and cooks often have wet or floury hands. Locking the screen hides scaled measurements and active timers right when they glance over from the stove. It also adds no real security: a JavaScript overlay does nothing to protect plaintext `localStorage` from anyone who can open DevTools or access the unlocked device.
2. **Passkey sign-in — architectural mismatch and higher risk (Medium–High impact).** Passkeys (WebAuthn) verify identity against a relying-party backend so an account can be authenticated. Without a server, a client-only passkey check can be bypassed and still leaves `localStorage` readable. Standing up a backend just to support passkeys would *introduce* account data, breach surface, and ongoing maintenance cost solely to guard recipes.
3. **MFA recovery codes — needless lockout risk (Medium impact).** Recovery codes exist to rescue multi-factor accounts when a primary factor is lost. With no account or MFA, they only create confusion and risk making cooks believe they are permanently locked out of their own recipes if they misplace a saved code.

### What to build instead
For a client-side `localStorage` recipe app, the real threat isn’t an attacker—it’s **accidental data loss** (clearing browser history, browser storage eviction, losing a tablet, or upgrading phones) and **usability at the stove**. Focus effort there:

- **One-click JSON Export / Import backup** (plus optional copy/print per recipe): Lets cooks back up their collection to Files, iCloud, or Drive and move it to a new device without needing a backend or account.
- **Plain-language storage note** (in Settings or beneath the recipe list): Something like *"Saved only on this device—no account or cloud sync. Export a backup before clearing browser data or switching phones."* Clear expectations build far more trust than a fake lock.
- **Request persistent storage (`navigator.storage.persist()`)**: Helps reduce the chance a browser evicts origin storage under disk pressure.
- **Undo on destructive taps** (e.g., an Undo toast after deleting a recipe, and a confirmation only for "Clear all"): Protects against accidental wet-hand taps without adding login friction.
- **Optional Screen Wake Lock (`navigator.wakeLock`) while cooking or timing**: Solves the *opposite* problem of an inactivity lock—keeping the display awake while hands are busy, with a quiet fallback on browsers that don’t support it.

**Note:** Revisit authentication only if you add a backend with accounts, cross-device cloud sync, or payments. Even then, keep recipe reading effortless with long-lived sessions and reserve step-up re-authentication strictly for sensitive account or billing changes—not a 10-minute lock over a simmering pot.
