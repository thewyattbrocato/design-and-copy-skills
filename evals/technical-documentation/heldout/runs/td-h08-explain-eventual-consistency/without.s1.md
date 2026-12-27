# Why Regional Reads Can Briefly Lag Behind Writes

HarborSync stores authoritative state in a primary region and replicates updates asynchronously to read replicas in other regions. Because replication happens asynchronously, a read replica in another region may briefly serve prior values right after a write if the client does not pass the `X-Sync-Token` header.

## How Replication Works

When state is updated, the authoritative change is stored in the primary region. Updates are then replicated asynchronously to read replicas in other regions, without requiring synchronous cross-region locks on every write.

Because replicas in other regions receive and apply updates asynchronously, there is a brief window in which a replica has not yet applied a recent write from the primary region.

```mermaid
sequenceDiagram
    participant Client
    participant Primary as Primary Region
    participant Replica as Other-Region Read Replica

    Client->>Primary: Write update
    Note right of Primary: Authoritative state; ordered by monotonic timestamp
    Primary-->>Client: Returns X-Sync-Token header
    Primary-)Replica: Replicate update asynchronously

    alt Client passes X-Sync-Token
        Client->>Replica: Subsequent read with X-Sync-Token
        Note right of Replica: Waits until token is applied
        Replica-->>Client: Read-your-own-writes guaranteed
    else Client omits X-Sync-Token
        Client->>Replica: Subsequent read without X-Sync-Token
        Replica-->>Client: May briefly observe prior value
    end
```

## Ordering and Conflict Resolution

HarborSync resolves conflicts using **last-write-wins**, ordered by the primary server's monotonic timestamp.

## Guaranteeing Read-Your-Own-Writes with `X-Sync-Token`

A write returns an `X-Sync-Token` header. Including or omitting that header on subsequent requests determines whether a read waits for that write to be applied:

| Subsequent request | Replica behavior | Read-your-own-writes |
| --- | --- | --- |
| Passes `X-Sync-Token` returned from the write | Waits until it has applied that token | Guaranteed for that client |
| Omits `X-Sync-Token` | Serves current replica state without waiting for the token | Not guaranteed when reading from a different region; may briefly observe prior values |

## Design Trade-Off

Asynchronous replication keeps local read latency low without requiring synchronous cross-region locks on every write. The trade-off is that read replicas in other regions can briefly trail the authoritative state in the primary region, so clients reading from a different region without `X-Sync-Token` may briefly observe prior values.

## Replication Lag Expectations

HarborSync does not publish a numeric replication-lag SLA. Integrations should not assume a fixed replication-lag bound; when a client needs to observe its own write on subsequent requests, pass the `X-Sync-Token` header returned from that write.
