```mermaid
sequenceDiagram
    accTitle: Partner payout sync flow
    accDescr: Merchant Portal sends a synchronous POST payout batch request to Partner API, which requests a payload signature from Signing Vault. On success, Partner API writes a pending batch record to Ledger DB, receives batch_id, returns 202 Accepted with batch_id, and asynchronously emits batch_created to Notification Relay without waiting for delivery. If Signing Vault rejects or times out, Partner API does not write to Ledger DB and returns 502 Bad Gateway.

    participant merchantPortal as Merchant Portal
    participant partnerApi as Partner API
    participant signingVault as Signing Vault
    participant ledgerDb as Ledger DB
    participant notificationRelay as Notification Relay

    merchantPortal->>partnerApi: POST (payout batch)
    partnerApi->>signingVault: Request payload signature
    Note over partnerApi,signingVault: Wait for signed token

    alt Signing Vault returns signed token
        signingVault-->>partnerApi: Signed token
        partnerApi->>ledgerDb: Write pending batch record
        ledgerDb-->>partnerApi: batch_id
        partnerApi-->>merchantPortal: 202 Accepted (batch_id)
        partnerApi--)notificationRelay: Emit batch_created event (async)
        Note over partnerApi,notificationRelay: Do not wait for delivery
    else Signing Vault rejects
        signingVault--xpartnerApi: Rejection
        Note over partnerApi,ledgerDb: Partner API does NOT write to Ledger DB
        partnerApi-->>merchantPortal: 502 Bad Gateway
    else Signing Vault times out
        Note over partnerApi,signingVault: Timeout (no response received)
        Note over partnerApi,ledgerDb: Partner API does NOT write to Ledger DB
        partnerApi-->>merchantPortal: 502 Bad Gateway
    end
```

Arrow key: `->>` synchronous request, `-->>` synchronous reply, `--x` rejected response, `--)` asynchronous fire-and-forget event.
