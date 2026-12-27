Here is a Mermaid sequence diagram using only the confirmed QuillBill payment flow steps, ready to paste into your README:

```mermaid
sequenceDiagram
    participant Browser as Customer Browser
    participant API as Billing API
    participant Processor as Payment Processor
    participant DB as Invoice Database
    participant Email as Email Sender

    Browser->>API: Submit payment details
    API->>Processor: Send charge request
    Note over API,Processor: Later
    Processor->>API: Send webhook
    API->>DB: Update invoice
    API->>Email: Send receipt request
```

### Still to confirm

The diagram intentionally shows direct calls and omits unconfirmed responses, failure paths, and intermediate infrastructure until these are verified:

- **Database engine:** Which engine backs the Invoice Database.
- **Queues or caches:** Whether any message queue or cache sits between the Billing API and downstream services (or handles webhook ingestion / receipt sending).
- **Webhook verification:** How the Billing API verifies that incoming webhooks genuinely come from the Payment Processor.
- **Retry behavior:** How failures and retries are handled across charge requests, webhook delivery, database updates, and receipt requests.

If you want to publish this before those are verified, you can include that checklist right below the diagram in the README so readers know it reflects only the confirmed flow.
