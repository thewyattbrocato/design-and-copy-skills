```mermaid
sequenceDiagram
  accTitle: QuillBill invoice payment flow
  accDescr: High-level flow across Customer Browser, Billing API, Payment Processor, Invoice Database, and Email Sender showing payment submission, charge request, later webhook, invoice update, and receipt request.

  participant browser as Customer Browser
  participant api as Billing API
  participant processor as Payment Processor
  participant invoiceDb as Invoice Database
  participant emailSender as Email Sender

  browser->>api: Submit payment details
  api->>processor: Charge request
  processor--)api: Webhook (later)
  api->>invoiceDb: Update invoice
  api->>emailSender: Receipt request
```

**Still needs confirming:**
- **Database engine:** Which engine backs the Invoice Database.
- **Queues or caches:** Whether any queue or cache sits between these services. Arrows show logical flow, not confirmed direct connections.
- **Webhook verification:** How the Billing API verifies incoming webhooks from the Payment Processor.
- **Retry and failure behavior:** What happens on failed charges, webhook handling, database updates, or receipt requests (omitted rather than guessed).
- **Sequencing and transport:** Because `sequenceDiagram` orders steps strictly top-to-bottom, the invoice update is drawn above the receipt request; confirm whether those run in that order, in the reverse order, or concurrently, and whether non-webhook hops are synchronous or asynchronous (solid `->>` arrows represent the primary flow; the dotted open arrow `--)` marks the later webhook).
