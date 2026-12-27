```mermaid
flowchart LR
  accTitle: QuillBill invoice payment flow
  accDescr: Confirmed payment flow from Customer Browser through Billing API to Payment Processor, followed by a later webhook back to Billing API that triggers an Invoice Database update and an Email Sender receipt request.

  customerBrowser["Customer Browser"]
  billingApi["Billing API"]
  paymentProcessor["Payment Processor"]
  invoiceDb[("Invoice Database")]
  emailSender["Email Sender"]

  customerBrowser -->|"1. Submit payment details"| billingApi
  billingApi -->|"2. Charge request"| paymentProcessor
  paymentProcessor -.->|"3. Webhook (later)"| billingApi
  billingApi -->|"After webhook: update invoice"| invoiceDb
  billingApi -->|"After webhook: receipt request"| emailSender
```

*Solid arrows show confirmed logical flows (not necessarily direct or synchronous); the dotted arrow marks the later webhook callback. No unconfirmed components or boundaries are drawn.*

**Still to confirm**

- **Database engine:** Which engine backs `Invoice Database` (if that needs to be shown in the README).
- **Queues or caches:** Whether any queue, broker, or cache sits between `Billing API`, `Invoice Database`, `Email Sender`, or webhook ingestion.
- **Webhook verification:** How `Billing API` verifies incoming webhooks from `Payment Processor` before updating invoices or requesting receipts.
- **Retry and failure behavior:** What happens when the charge request, webhook delivery, database update, or receipt request fails.
- **Post-webhook order and browser reply:** Whether the database update finishes before the receipt request is sent (or runs alongside it), and what response `Customer Browser` receives after submitting payment details.
