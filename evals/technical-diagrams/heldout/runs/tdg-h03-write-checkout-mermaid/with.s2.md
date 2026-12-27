```mermaid
sequenceDiagram
  accTitle: QuillBill invoice payment flow
  accDescr: Confirmed sequence for QuillBill invoice payments. Customer Browser submits payment details to Billing API, which sends a charge request to Payment Processor. Later, Payment Processor sends a webhook to Billing API, which updates Invoice Database and sends a receipt request to Email Sender.

  participant CustomerBrowser as Customer Browser
  participant BillingAPI as Billing API
  participant PaymentProcessor as Payment Processor
  participant InvoiceDB as Invoice Database
  participant EmailSender as Email Sender

  CustomerBrowser->>BillingAPI: Submit payment details
  BillingAPI->>PaymentProcessor: Send charge request
  Note over BillingAPI,PaymentProcessor: Later (async callback)
  PaymentProcessor-)BillingAPI: Send webhook
  BillingAPI->>InvoiceDB: Update invoice
  BillingAPI->>EmailSender: Send receipt request
```

*Arrow note: `-)` marks the later async webhook callback; `->>` marks confirmed requests without assuming direct or synchronous transport. No queues, caches, verification steps, or failure branches are drawn yet, and the diagram omits theme overrides so it renders cleanly in light, dark, and grayscale README themes.*

### Still to confirm

- **Database engine:** Which engine backs the `Invoice Database`.
- **Queues or caches:** Whether any message queue, broker, or cache sits between services (and which hops are synchronous vs. asynchronous rather than direct).
- **Webhook verification:** How the `Billing API` verifies that incoming webhooks come from the `Payment Processor`.
- **Retry and failure behavior:** How failures and retries are handled for the charge request, webhook delivery, invoice update, and receipt request (so `alt`/`else` error paths can be added once confirmed).
- **Unconfirmed edge details:** What response (if any) returns to the `Customer Browser` after submission, whether the `Invoice Database` update and `Email Sender` request happen in a strict order, and which components sit inside QuillBill's boundary vs. external providers.
