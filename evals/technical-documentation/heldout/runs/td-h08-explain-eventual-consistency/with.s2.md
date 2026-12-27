# Why regional reads can lag behind writes in HarborSync

HarborSync stores authoritative state in a primary region and replicates updates asynchronously to read replicas in other regions. Because updates propagate asynchronously instead of relying on synchronous cross-region locks on every write, a read from another region can briefly return a prior value unless the request passes the `X-Sync-Token` header returned from the write.

## How state, replication, and ordering work

HarborSync uses a primary-and-replica model across regions:

- **Authoritative state:** Stored in a primary region.
- **Read replicas:** Located in other regions and updated asynchronously from the primary region.
- **Conflict resolution:** Uses last-write-wins, ordered by the primary server's monotonic timestamp.

Because replication is asynchronous, a replica in another region applies updates after they are recorded in the primary region rather than under a synchronous cross-region lock held across all regions.

## The trade-off behind regional lag

Asynchronous replication keeps local read latency low without requiring synchronous cross-region locks on every write.

The trade-off is temporary cross-region lag: while an update is still replicating to another region, a read replica there can hold prior values. Clients that omit `X-Sync-Token` when reading from a different region may briefly observe those prior values.

HarborSync does not publish a numeric replication-lag SLA.

## How `X-Sync-Token` affects reads

A write returns an `X-Sync-Token` header. Passing that token on subsequent requests changes how a read replica handles the read:

| Request header | Cross-region read guarantee | Replica behavior |
| --- | --- | --- |
| Passes `X-Sync-Token` returned from a write | Read-your-own-writes is guaranteed for that client on subsequent requests | The replica waits until it has applied that token |
| Omits `X-Sync-Token` | Client may briefly observe prior values when reading from a different region | Does not wait for that write token |

## What this means when integrating

- **When a client must read its own write:** Capture the `X-Sync-Token` header returned from the write and pass it on subsequent requests from that client.
- **When a client omits `X-Sync-Token`:** Account for the possibility that reads from a different region briefly return prior values.
- **When reasoning about conflicting updates:** Expect last-write-wins resolution ordered by the primary server's monotonic timestamp.
- **When designing around timing:** Do not assume or hardcode a maximum replication lag, because HarborSync does not publish a numeric replication-lag SLA.

---

**Engineering confirmations needed before publishing:**

- Confirm behavior if a replica has not applied the supplied `X-Sync-Token` (wait timeout, error handling, or fallback behavior).
- Confirm `X-Sync-Token` scope, format, expiration, and behavior when a token is invalid or shared across clients (and which write operations return it).
- Confirm whether omitting `X-Sync-Token` can ever return prior values when reading from the same region, or only from a different region.
