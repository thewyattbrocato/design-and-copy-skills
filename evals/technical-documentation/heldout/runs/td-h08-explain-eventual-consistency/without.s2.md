# Why Regional Reads Can Briefly Lag Behind Writes

HarborSync stores authoritative state in a primary region and replicates updates asynchronously to read replicas in other regions. Because replication to other regions is asynchronous, clients that omit `X-Sync-Token` may briefly observe prior values when reading from a different region. Passing the `X-Sync-Token` header returned from a write guarantees read-your-own-writes on subsequent requests.

## How Replication Works

- **Authoritative primary region:** HarborSync stores authoritative state in a primary region.
- **Asynchronous replication:** Updates are replicated asynchronously from the primary region to read replicas in other regions.
- **Brief lag across regions:** Because updates are not replicated synchronously across regions, a read replica in another region may not yet have applied a recent update when a request arrives.

```mermaid
flowchart LR
    Primary["Primary region (authoritative state)"] -->|"Asynchronously replicates updates"| Replica["Read replica (other region)"]

    subgraph With["Subsequent request includes X-Sync-Token"]
        W1["Replica waits until token is applied"] --> W2["Read-your-own-writes guaranteed"]
    end

    subgraph Without["Subsequent request omits X-Sync-Token"]
        O1["May briefly observe prior values"]
    end

    Replica --> With
    Replica --> Without
```

## Conflict Resolution

When conflicting updates occur, HarborSync uses **last-write-wins**, ordered by the **primary server's monotonic timestamp**—the update ordered later by the primary server's monotonic timestamp wins.

## Read-Your-Own-Writes with `X-Sync-Token`

The `X-Sync-Token` header returned from a write governs read-your-own-writes behavior on subsequent requests:

| Subsequent request | Behavior when reading from a different region |
| --- | --- |
| Includes `X-Sync-Token` | Read-your-own-writes is guaranteed; the replica waits until it has applied that token. |
| Omits `X-Sync-Token` | The client may briefly observe prior values. |

## Design Trade-Off

HarborSync uses asynchronous replication as a trade-off:

- It keeps **local read latency low**.
- It avoids requiring **synchronous cross-region locks on every write**.

In exchange, clients that omit `X-Sync-Token` may briefly observe prior values when reading from a different region, while clients that pass `X-Sync-Token` have the replica wait until that token is applied.

## Replication-Lag Expectations

HarborSync does **not** publish a numeric replication-lag SLA.

When integrating with HarborSync:

- Do not build logic around a fixed replication-lag duration.
- Pass the `X-Sync-Token` header returned from a write on subsequent requests when you need read-your-own-writes.
- Omit `X-Sync-Token` only when briefly observing prior values from another region is acceptable.
