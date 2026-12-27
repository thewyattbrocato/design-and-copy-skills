### Draft release notes (fill brackets before publishing)

```markdown
## Copperbin Release Notes — December 27, 2026

[Add deploy window with time/timezone and any expected downtime, or delete this line if zero-downtime.]

### Changes
- **New CSV columns in [report name]:** Added [column names and brief definitions]. [Note whether columns are appended at the end or inserted mid-file, and whether existing columns changed.]
- **Updated authentication timeout:** Changed the authentication timeout from [old duration] to [new duration] for [web sessions / SSO / API tokens]. [Note whether currently signed-in users will be signed out on deploy.]

### Fixes
- **Export fix:** Fixed an issue with [export type] where [what failed or looked wrong]. [Note if users need to re-run exports created before the fix.]
```

*Left out of the draft until engineering answers: `f019c88` (WIP billing hook — do not announce), `6b77d10` (webhook retry revert — include only if previously live), and `7c11e9a` (dependency bumps — include only if security- or compatibility-relevant).*

---

### Questions to ask engineering before deploying and publishing

1. **`f019c88` — `wip billing hook` (flag before deploy, highest priority)**
   - Is this supposed to ship tomorrow, or was it committed to the release branch by accident?
   - Is it inactive / behind a feature flag, or live on deploy? Could it affect charges, invoices, subscriptions, or outbound billing webhooks?
2. **`6b77d10` — `Revert "add webhook retry"`**
   - Was `"add webhook retry"` ever released to users, or only merged and reverted before shipping?
   - If it was live: why was it reverted, what happens now when a webhook fails, and do users need to check or replay missed deliveries?
   - *If it was live, add under **Changes**:* `**Webhook retries reverted:** Removed automatic webhook retries; failed deliveries now [describe current behavior]. [Add any action users should take.]`
3. **`4d8b20e` — `update auth timeout`**
   - Is the timeout shorter or longer (exact old and new durations)?
   - Which surfaces does it affect (web sessions, SSO, mobile, API tokens/keys)?
   - Will currently logged-in users be signed out on deploy?
4. **`2e50a44` — `add csv cols to report`**
   - Which report(s), and what are the exact column names and definitions?
   - Are the new columns appended at the end or inserted mid-file (important for automated CSV parsers and templates)? Were any existing columns renamed or removed?
5. **`9a3f1c2` — `fix export`**
   - Which export, what was broken, and when did it start?
   - Do users need to re-run exports generated before this fix?
6. **`7c11e9a` — `bump deps`**
   - Are any of these security patches, runtime/browser compatibility changes, or breaking changes users need to act on? If purely internal, leave it out of the public notes.
7. **Release scope & logistics**
   - Are there any other commits, migrations, or feature-flag flips going out tomorrow beyond these six?
   - Confirm exact deploy date/time/timezone and whether users will see downtime or a restart.

If you paste the devs' replies here, I can turn this into the final post.
