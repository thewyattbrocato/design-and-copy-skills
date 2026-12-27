```mermaid
sequenceDiagram
    participant MP as Merchant Portal
    participant API as Partner API
    participant SV as Signing Vault
    participant DB as Ledger DB
    participant NR as Notification Relay

    MP->>API: POST request (payout batch, synchronous)
    API->>SV: Request payload signature (waits for signed token)

    alt Signing Vault returns signed token
        SV-->>API: Signed token
        API->>DB: Write pending batch record
        DB-->>API: batch_id
        API-->>MP: 202 Accepted (batch_id)
        API-)NR: Emit batch_created event (async, do not wait for delivery)
    else Signing Vault rejects or times out
        SV--xAPI: Rejection or timeout
        Note over API,DB: Do NOT write to Ledger DB
        API-->>MP: 502 Bad Gateway
    end
```

Notation: `->>`/`-->>` for synchronous request/response, `-)` for the asynchronous emit (no wait for delivery), and `--x` for the rejection/timeout path. No additional participants, endpoints, payloads, retries, or error cases were added beyond steps 1–6.
