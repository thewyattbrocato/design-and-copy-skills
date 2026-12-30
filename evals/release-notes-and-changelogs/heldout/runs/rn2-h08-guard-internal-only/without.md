I recommend **skipping this week's customer-facing changelog update**. None of these 6 commits have user-facing impact, and reframing them as product notes would either add noise or imply changes that didn't happen.

### Why none of these belong in customer-facing notes

| Commit | Why to omit it |
| --- | --- |
| `chore`: Rust 1.85.0 → 1.85.1 | Build toolchain bump only; prompt notes no behavior or API change. |
| `refactor`: retry-backoff helper in scheduler crate | Internal code reorganization. Avoid framing this as "improved retry handling" or "better reliability." |
| `test`: flaky unit test in workspace cleanup module | Test-suite fix only, not a product bug fix. Avoid framing this as fixing workspace cleanup for customers. |
| `ci`: Renovate config update | Internal dependency-automation config. |
| `docs(internal)`: local Docker setup in contributor README | Internal contributor docs, not customer documentation. |
| `style`: `rustfmt` across `crates/runner` | Formatting only. |

### If your cadence requires a weekly entry

Keep it brief and avoid vague claims like "stability, reliability, or performance improvements":

> **Trellisrun Changelog — December 28, 2026**
>
> No customer-facing changes this week. There were no updates to product behavior, UI, API, pricing, or documented bugs—only routine internal maintenance (build tooling, test hygiene, refactoring, formatting, CI, and contributor docs).

If you'd prefer a quieter alternative, leaving the changelog blank until the next user-facing change keeps customers from tuning it out. If you want an **internal** engineering summary for Slack or a wiki instead, let me know the format and I can draft that.
