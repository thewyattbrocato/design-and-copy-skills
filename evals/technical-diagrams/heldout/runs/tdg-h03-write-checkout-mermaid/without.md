Here is a Mermaid sequence diagram using only the confirmed QuillBill payment flow, ready to paste into your README:

```mermaid
sequenceDiagram
    participant Browser as Customer Browser
    participant API as Billing API
    participant Processor as Payment Processor
    participant DB as Invoice Database
    participant Email as Email Sender

    Browser->>API: Submit payment details
    API->>Processor: Send charge request

    Note over Processor,API: Later
    Processor->>API: Send webhook
    API->>DB: Update invoice
    API->>Email: Send receipt request
```

### Still to confirm
- **Database engine:** What database technology backs `Invoice Database`.
- **Queues or caches:** Whether any message queue, background worker, or cache sits between services (for example, around webhook handling, charge requests, or receipt sending).
- **Webhook verification:** How `Billing API` verifies that incoming webhooks genuinely come from `Payment Processor` (for example, signature checks or allowlisting).
- **Retry behavior on failure:** What happens if the charge request, webhook delivery, database update, or receipt request fails (retries, backoff, dead-lettering, or idempotency).

The diagram also intentionally leaves out unconfirmed synchronous responses/acknowledgments (such as what `Customer Browser` receives after submitting payment and what `Billing API` returns to the webhook) and does not guarantee whether the database update and receipt request happen strictly sequentially or atomically.
