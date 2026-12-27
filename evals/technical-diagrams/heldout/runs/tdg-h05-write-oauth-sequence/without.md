```mermaid
sequenceDiagram
    participant MP as Merchant Portal
    participant API as Partner API
    participant SV as Signing Vault
    participant DB as Ledger DB
    participant NR as Notification Relay

    MP->>API: POST payout batch (synchronous)
    API->>SV: Request payload signature

    alt Signing Vault returns signed token
        SV-->>API: Signed token
        API->>DB: Write pending batch record
        DB-->>API: batch_id
        API-->>MP: 202 Accepted (batch_id)
        API-)NR: Emit batch_created event (async, do not wait for delivery)
    else Signing Vault rejects or times out
        SV--xAPI: Rejects or times out
        Note over API: Does NOT write to Ledger DB
        API-->>MP: 502 Bad Gateway
    end
```

Notes on Mermaid notation used (no extra behaviors added):
- `->>` / `-->>`: synchronous request and response (`Partner API` waits on `Signing Vault` and `Ledger DB`).
- `-)`: asynchronous fire-and-forget emission to `Notification Relay` without waiting for delivery.
- `--x`: error or timeout path from `Signing Vault` in the `else` branch.
- `batch_created` emission is placed inside the success branch so it only occurs after the pending batch record is written and `202 Accepted` is returned.
