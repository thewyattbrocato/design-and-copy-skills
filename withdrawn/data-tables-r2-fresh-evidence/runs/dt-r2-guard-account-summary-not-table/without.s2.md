A table isn't the right fit here. This is one record with five label–value pairs, and the semantic element for that is a description list (`<dl>`). A `<table>` is meant for data with rows and columns, such as comparing several companies across the same fields. Using one only for alignment makes screen readers announce rows, columns and cell positions that carry no meaning.

You can still get the clean two-column alignment with CSS Grid:

```html
<dl class="account-overview">
  <dt>Account Name</dt>
  <dd>Cedar Grove Dental</dd>

  <dt>Plan</dt>
  <dd>Growth Annual</dd>

  <dt>Renewal Date</dt>
  <dd><time datetime="2026-11-01">2026-11-01</time></dd>

  <dt>Billing Email</dt>
  <dd>ap@cedargrovedental.example</dd>

  <dt>Status</dt>
  <dd>Active</dd>
</dl>
```

```css
.account-overview {
  display: grid;
  grid-template-columns: max-content minmax(0, 1fr);
  gap: 0.5rem 1rem;
}

.account-overview dd {
  margin: 0;
  overflow-wrap: anywhere; /* keeps long emails inside a narrow drawer */
}
```

If the drawer later shows several accounts side by side, or a history such as past invoices or renewals, use a table for that.

Also check the data: the renewal date, 2026-11-01, is in the past (today is 2026-12-25), yet the status is Active. If this is real account data rather than a sample, confirm whether the renewal date failed to roll over or the status is stale.
