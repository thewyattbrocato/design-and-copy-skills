# Why regional reads can lag behind writes in HarborSync

HarborSync stores authoritative state in a primary region and replicates updates asynchronously to read replicas in other regions. Because replication does not block writes behind synchronous cross-region locks, reads served from a different region can briefly return prior values unless you pass the `X-Sync-Token` header from the write.

## How replication and ordering work

HarborSync separates authoritative writes from asynchronous regional replication:

1. **Authoritative state lives in the primary region.** Updates are ordered using the primary server's monotonic timestamp.
2. **Conflict resolution uses last-write-wins.** When conflicts occur, HarborSync determines the winning update using the primary server's monotonic timestamp.
3. **Other regions receive updates asynchronously.** Read replicas outside the primary region apply updates after replication, so a replica in another region may not yet have applied a write that has already completed.

```text
Write:
  Client ── write ───────────────> Primary region (authoritative state)
         <── X-Sync-Token ───────┘
                                         │
                                         └── asynchronous replication ──> Read replica (other region)

Read from another region:
  Without X-Sync-Token:
    Client ── read ──────────────> Read replica ──> may briefly return a prior value

  With X-Sync-Token:
    Client ── read + X-Sync-Token ─> Read replica (waits until token is applied)
                                   ──> guarantees read-your-own-writes
```

## The consistency-latency trade-off

Asynchronous replication keeps local read latency low without requiring synchronous cross-region locks on every write. HarborSync avoids coordinating locks across regions on the write path, and in exchange, reads from another region that omit `X-Sync-Token` can briefly observe prior values while replication catches up.

| Request pattern | Read behavior | Operational effect |
| --- | --- | --- |
| Omits `X-Sync-Token` | May briefly observe prior values when reading from a different region | Does not wait for a specific write token to be applied |
| Passes `X-Sync-Token` | Guaranteed read-your-own-writes on subsequent requests | The replica waits until it has applied that token |

## Implications for integrators

- **When a subsequent request must reflect a write you just made, pass the `X-Sync-Token` header returned from that write.** Passing `X-Sync-Token` guarantees read-your-own-writes on subsequent requests because the replica waits until it has applied that token.
- **When omitting `X-Sync-Token` on cross-region reads, expect brief visibility of prior values.** Only omit the header on reads that can tolerate temporarily seeing state from before a recent write.
- **Do not build fixed-delay assumptions around replication lag.** HarborSync does not publish a numeric replication-lag SLA. Do not rely on hard-coded waits or timers expecting replicas to reflect a write within a specific time window; use `X-Sync-Token` instead when read-your-own-writes is required.

---

**Engineering confirmation needed before publishing:**

- Confirm behavior if a replica cannot apply a supplied `X-Sync-Token` promptly (such as timeout, error behavior, or retry guidance).
- Confirm `X-Sync-Token` scope and lifetime (for example, whether a token can be passed across different clients and whether tokens expire).
- Confirm handling when a client issues multiple sequential writes (for example, whether keeping only the latest `X-Sync-Token` covers prior writes).
- Confirm whether reads without `X-Sync-Token` sent to the primary region have any different behavior worth documenting, since the verified facts cover only reads from a different region.
