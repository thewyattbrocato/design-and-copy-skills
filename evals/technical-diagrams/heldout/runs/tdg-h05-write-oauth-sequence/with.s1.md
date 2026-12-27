```mermaid
sequenceDiagram
  accTitle: Partner payout sync flow
  accDescr: Merchant Portal sends a synchronous POST payout batch request to Partner API, which requests a payload signature from Signing Vault. On success, Partner API writes a pending batch record to Ledger DB, receives batch_id, returns 202 Accepted with batch_id, and asynchronously emits batch_created to Notification Relay without waiting for delivery. If Signing Vault rejects or times out, Partner API does not write to Ledger DB and returns 502 Bad Gateway.

  participant portal as Merchant Portal
  participant api as Partner API
  participant vault as Signing Vault
  participant db as Ledger DB
  participant relay as Notification Relay

  portal ->> api: POST (payout batch)
  api ->> vault: Request payload signature

  alt Signing Vault returns signed token
    vault -->> api: Signed token
    api ->> db: Write pending batch record
    db -->> api: batch_id
    api -->> portal: 202 Accepted with batch_id
    api --) relay: batch_created event (async, do not wait for delivery)
  else Signing Vault rejects
    vault --x api: Request rejected
    Note over api: Does NOT write to Ledger DB
    api -->> portal: 502 Bad Gateway
  else Signing Vault times out
    Note over api: Timeout waiting for signed token (no reply)
    Note over api: Does NOT write to Ledger DB
    api -->> portal: 502 Bad Gateway
  end
```

Arrow styles: `->>` synchronous request, `-->>` synchronous reply, `--x` rejected call, `--)` asynchronous fire-and-forget emission (no arrow is drawn from Signing Vault on timeout).
