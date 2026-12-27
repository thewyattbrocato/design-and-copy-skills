# Why Regional Reads Can Briefly Lag Behind Writes

When a client writes to HarborSync and then reads from a different region, it may briefly observe prior values. This document explains why that happens, the trade-off behind HarborSync's replication model, how conflicts are ordered, and how to guarantee read-your-own-writes with `X-Sync-Token`.

## How Replication Works

HarborSync stores authoritative state in a primary region and replicates updates asynchronously to read replicas in other regions:

```text
Authoritative state (primary region)
    └── asynchronous replication ──▶ read replicas (other regions)
```

Because replication to other regions happens asynchronously, an update can be part of the authoritative state in the primary region before a read replica in another region has applied it. During that interval, a client that reads from a different region without passing `X-Sync-Token` may briefly observe prior values.

## Why HarborSync Replicates Asynchronously

Asynchronous replication reflects a direct trade-off: it keeps local read latency low without requiring synchronous cross-region locks on every write.

## Conflict Resolution

HarborSync resolves conflicts using last-write-wins ordered by the primary server's monotonic timestamp. The winning update is determined by that primary server timestamp ordering.

## Guaranteeing Read-Your-Own-Writes with `X-Sync-Token`

A write returns an `X-Sync-Token` header. Passing that `X-Sync-Token` header on subsequent requests guarantees read-your-own-writes: the replica waits until it has applied that token.

Clients that omit `X-Sync-Token` may briefly observe prior values when reading from a different region.

| Subsequent request | Guaranteed read-your-own-writes? | Behavior when reading from a different region |
| --- | --- | --- |
| Includes `X-Sync-Token` returned from a write | Yes | The replica waits until it has applied that token. |
| Omits `X-Sync-Token` | No | The client may briefly observe prior values. |

## Replication Lag Expectations

HarborSync does not publish a numeric replication-lag SLA. Integrations should not assume a fixed time bound for when asynchronous updates appear on read replicas in other regions.

## Summary for Integrators

- **Pass `X-Sync-Token` when read-your-own-writes is required.** Include the `X-Sync-Token` header returned from a write on subsequent requests that must observe that write.
- **Tolerate brief lag when omitting `X-Sync-Token`.** Clients that omit the header may briefly see prior values when reading from a different region.
- **Do not depend on a numeric lag bound.** HarborSync does not publish a numeric replication-lag SLA, so avoid relying on a hard-coded delay to assume replication has completed.
- **Expect primary-ordered last-write-wins for conflicts.** Conflicting updates are resolved using last-write-wins ordered by the primary server's monotonic timestamp.
