```mermaid
sequenceDiagram
    participant MP as Merchant Portal
    participant API as Partner API
    participant Vault as Signing Vault
    participant DB as Ledger DB
    participant Relay as Notification Relay

    MP->>API: POST (payout batch)
    API->>Vault: Request payload signature (wait for signed token)

    alt Signed token returned
        Vault-->>API: Signed token
        API->>DB: Write pending batch record
        DB-->>API: batch_id
        API-->>MP: 202 Accepted (batch_id)
        API-)Relay: batch_created event (async, no wait for delivery)
    else Signing Vault rejects or times out
        Vault--xAPI: Rejection or timeout
        Note over API,DB: Does not write to Ledger DB
        API-->>MP: 502 Bad Gateway
    end
```

Notation: `->>` synchronous request, `-->>` response, `-)` asynchronous fire-and-forget emit, `--x` rejection or timeout.
