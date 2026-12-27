# Why regional reads can lag behind writes

HarborSync replicates updates asynchronously from a primary region to read replicas in other regions, so a read from a different region can briefly return a prior value after a write. You can guarantee read-your-own-writes on subsequent requests by passing the `X-Sync-Token` header returned from that write.

## How replication and conflict resolution work

HarborSync stores authoritative state in a primary region and replicates updates asynchronously to read replicas in other regions. Because replication is asynchronous, a write updates the authoritative state without waiting for synchronous cross-region locks across every replica. While an update is not yet applied at a replica in another region, reads served by that replica can still observe prior values.

When conflicts occur, HarborSync resolves them using last-write-wins ordered by the primary server's monotonic timestamp. That timestamp—not the order in which a remote replica happens to receive or apply an update—sets the authoritative winning write.

## Why HarborSync makes this trade-off

Asynchronous replication keeps local read latency low without requiring synchronous cross-region locks on every write. Rather than paying cross-region coordination overhead on all operations, HarborSync lets callers choose per request whether they need to wait for a specific write to appear on a read replica.

## Choosing read behavior with `X-Sync-Token`

| Subsequent request | Read-your-own-writes | Behavior on a read replica in another region |
| --- | --- | --- |
| Passes `X-Sync-Token` returned from a write | Guaranteed | The replica waits until it has applied that token before responding. |
| Omits `X-Sync-Token` | Not guaranteed when reading from a different region | The replica may briefly observe prior values until asynchronous replication applies the update. |

Pass the `X-Sync-Token` header returned from a write on any subsequent request that must reflect that write. Omit `X-Sync-Token` only on requests that can tolerate briefly reading prior values when served from a different region.

`[TBD: confirm whether a replica wait for X-Sync-Token has a maximum duration, and how HarborSync behaves if the wait expires or if a token is malformed or expired.]`

## Replication-lag expectations

HarborSync does not publish a numeric replication-lag SLA. Do not build application logic, hardcoded sleep durations, or polling cutoffs around an assumed lag bound. Use `X-Sync-Token` whenever a follow-up request needs to read back your own write.

## Implications for integrators

- **Preserve `X-Sync-Token` across write-then-read flows:** Capture the `X-Sync-Token` header returned by a write and pass it on subsequent requests that require read-your-own-writes.
- **Accept brief staleness only where safe:** Omit `X-Sync-Token` only when a caller reading from another region can handle prior values briefly.
- **Avoid timing assumptions:** Rely on `X-Sync-Token` rather than fixed delays, because no numeric replication-lag SLA is published.
- **Account for primary-ordered last-write-wins:** Expect conflicting updates to resolve according to the primary server's monotonic timestamp.
- **Check token boundaries before sharing tokens:** `[TBD: confirm X-Sync-Token scope, lifetime, and whether tokens apply only to the original client or across callers.]`

---

### Engineering confirmation needed before publishing

- Confirm whether a replica waiting on `X-Sync-Token` enforces a timeout, and specify what HarborSync returns if the token cannot be applied in time or is invalid/expired.
- Confirm the scope and lifetime of `X-Sync-Token` (per write, per resource, per tenant, or global) and whether passing a token across different clients is supported.
- Confirm read behavior inside the primary region (for example, whether primary-region reads always hit authoritative state directly or can also serve from lagging replicas).
- Confirm whether this page should link to a separate API reference covering exact endpoints, `X-Sync-Token` syntax, and tie-breaking for equal monotonic timestamps.
