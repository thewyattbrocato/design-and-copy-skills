### Recommendation: Keep all three under Harborline (no standalone brands)

Use a **branded house** approach: anchor customer-facing modules to **Harborline** using plain, descriptive names, and treat smaller tools as plain features inside the existing app. **None of the three releases warrant a standalone brand name.**

Why this wins for mid-market HR and finance buyers:
- **Compliance runs on trust.** Tax filing and W-9 collection carry penalty and audit risk; tying them directly to Harborline transfers the trust you already built instead of asking buyers to vet an unfamiliar name.
- **Lower friction in sales and procurement.** Standalone brands force HR, finance, and legal teams to ask whether a capability is included, separate, or an acquired third-party tool—slowing demos, security reviews, and renewals.
- **Clearer product hierarchy.** Putting everything at the same branding altitude makes a major tax-filing capability and a single calculator look equally big on your pricing page and in your sidebar.
- **Avoid the "Harborline" metaphor trap.** Skip nautical wordplay (*Anchor, Beacon, Manifest, Charter*) and coined SaaS words. In payroll and compliance, clever names obscure function and feel gimmicky.

---

### Recommended names for next quarter's three releases

These aren't all the same size, so the names reflect their actual altitude in the product:

| What's shipping | Product tier | External name (site, sales, invoices) | In-app label | Short descriptor | Avoid |
|---|---|---|---|---|---|
| Automated multi-state tax filing | **Module** | **Harborline Tax Filing** | **Tax Filing** | Automated multi-state tax filing | *Multi-State* in the base name (boxes you in if you later expand federal/local scope); cute metaphors |
| Contractor onboarding packets with W-9 collection | **Module or workflow** | **Harborline Contractor Onboarding** | **Contractor Onboarding** *(or **Onboarding Packets** if nested under a Contractors tab)* | Contractor onboarding packets and W-9 collection | **Harborline W-9** (too narrow as packets grow); **Harborline Contractors** (over-promises a full contractor suite before it ships) |
| Off-cycle bonus calculator | **Feature / utility** *(inside Payroll)* | **Off-Cycle Bonus Calculator** *(in Harborline Payroll)* | **Bonus Calculator** *(inside off-cycle payroll flow)* | Calculator for off-cycle bonus payouts | Prefixing with **Harborline** on its own line (inflates a utility to module status); dropping *Off-Cycle* externally |

**Quick notes on edge cases:**
- **Tax Filing:** If multi-state coverage is your core commercial wedge and you want buyers to spot it instantly on a pricing sheet, **Harborline Multi-State Tax** is an acceptable alternative—just know it reads narrower if your filing scope also covers federal or local filings.
- **Contractor Onboarding:** If a broader *Contractors* area is already on your roadmap, keep **Harborline Contractors** in reserve as the eventual parent module and let **Onboarding Packets** live neatly underneath it with zero renaming.
- **Bonus Calculator:** Inside the off-cycle payroll workflow, context already says "off-cycle," so shorten to **Bonus Calculator**. In release notes, help docs, and marketing, keep **Off-Cycle** so admins don't confuse it with regular pay runs.

---

### Reusable naming rule (copy into your PRD template)

> **Golden rule:** Name it for the job, not the vibe—and only put `Harborline` in front if buyers evaluate, configure, or buy it as its own module.

**Pick the lowest tier that fits:**
1. **Feature / utility → plain descriptive name (no `Harborline` prefix).**
   Lives inside an existing workflow; users don't buy it separately or ask procurement about it.
   *Format:* `[2–3 word task/object]` (e.g., *Bonus Calculator*, *Onboarding Packets*).
2. **Module → `Harborline` + plain descriptive name.**
   Owns a distinct compliance or operational job, warrants a top-level nav slot, or appears as its own line item on pricing pages or invoices. Drop `Harborline` inside the app UI.
   *Format:* `Harborline [2–3 word job name]` (e.g., *Harborline Tax Filing*).
3. **Standalone or endorsed brand → `[Name] by Harborline` (rare exception).**
   Only allowed if **all three** are true: (1) sold separately to companies that don't use Harborline, (2) targets a different buyer than HR/finance, and (3) has dedicated go-to-market budget to build awareness (typically an acquisition or genuinely new product line).

**Four checks before approving any new name:**
- **First-glance test:** Would a busy payroll manager understand what it does without a tooltip?
- **No puns or coined words:** If it requires explaining the metaphor, cut it.
- **Right-sized scope:** Broad enough to survive v2 additions, narrow enough not to promise unshipped features.
- **One name everywhere:** Use the exact same core words across pricing, release notes, invoices, and navigation (dropping `Harborline` only inside the logged-in app).

*Practical note:* Descriptive names also lower trademark friction compared with coined sub-brands, though anything you market as a named module should still pass your usual legal check.
