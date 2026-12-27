```mermaid
sequenceDiagram
    accTitle: Partner payout sync flow
    accDescr: Synchronous payout batch request from Merchant Portal to Partner API, signature request to Signing Vault, pending batch write to Ledger DB, 202 Accepted response with batch_id, and async batch_created event to Notification Relay, or 502 Bad Gateway without writing to Ledger DB if Signing Vault rejects or times out.

    participant portal as Merchant Portal
    participant api as Partner API
    participant vault as Signing Vault
    participant ledger as Ledger DB
    participant relay as Notification Relay

    portal->>api: POST (payout batch)
    api->>vault: Request payload signature (waits for token)

    alt Signing Vault returns signed token
        vault-->>api: Signed token
        api->>ledger: Write pending batch record
        ledger-->>api: batch_id
        api-->>portal: 202 Accepted (batch_id)
        api--)relay: batch_created event (async, do not wait for delivery)
    else Signing Vault rejects
        vault--xapi: Signature request rejected
        Note over api,ledger: Does NOT write to Ledger DB
        api-->>portal: 502 Bad Gateway
    else Signing Vault times out
        Note over api: Timeout waiting for Signing Vault (no reply received)
        Note over api,ledger: Does NOT write to Ledger DB
        api-->>portal: 502 Bad Gateway
    end
```
