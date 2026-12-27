Here is a Mermaid sequence diagram you can paste directly into your README. It includes only the confirmed components and steps—no database engine, intermediate queues or caches, webhook verification, or retry logic are assumed.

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
    Processor-->>API: Send webhook

    API->>DB: Update invoice
    API->>Email: Send receipt request
```

### Still to confirm
Before treating this diagram as complete, verify and update it with:
- **Database engine:** Which engine backs the Invoice Database.
- **Queues or caches:** Whether any queue or cache sits between these services.
- **Webhook verification:** How the Billing API authenticates/verifies incoming webhooks before updating the invoice or requesting a receipt.
- **Retry behavior:** How failures are retried (and by which component) across charge requests, webhooks, database updates, and receipt requests.

*(Synchronous responses, error/declined-payment paths, and downstream delivery from the Email Sender to the customer are also left out until confirmed.)*
