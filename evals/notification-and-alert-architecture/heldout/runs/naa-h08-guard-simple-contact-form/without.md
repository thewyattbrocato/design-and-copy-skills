**No — skip all three.** For a simple portfolio site with a 3-field contact form, those components add complexity, visual clutter, and false expectations without helping visitors.

### Why each piece doesn't fit here
- **Toast notification manager:** Toasts disappear after a few seconds and show up away from the button the visitor just clicked. After a contact form submission, a disappearing popup leaves visitors wondering, *"Did that actually go through?"*
- **Bell-icon notification center:** A bell in the top bar tells visitors there's an account-based app with ongoing events (orders, mentions, replies). Portfolio visitors don't log in and aren't expecting a live inbox. An empty bell—or one holding a single "Message sent" receipt—just clutters the header.
- **Notification preferences drawer:** Preferences only make sense when you have logged-in users and multiple recurring notification types or channels. For a one-off inquiry, there is nothing for a visitor to configure.

### What to do instead
1. **Inline confirmation state (persistent):**
   - While submitting, disable the button and change its label to `Sending…` to prevent double submissions.
   - On success, replace the form (or display a persistent banner in the same spot) with a calm message that stays visible:
     - *Example:* **"Thanks, Sam — your inquiry is sent."** Followed by when they'll hear back (*"I typically reply within 2–3 business days"*) and a simple link back to your work (or a *"Send another message"* option).
   - Add `aria-live="polite"` (or move focus to the confirmation heading) so screen-reader users immediately hear that it worked.
2. **Inline error state (with a fallback):**
   - If sending fails, keep the visitor's Name, Email, and Message intact and show a clear error right above the button—plus your direct studio email as a backup so you don't lose an inquiry.
3. **Optional auto-reply email for a lasting receipt:**
   - If you want visitors to keep a record of what they sent, have your form handler send a short confirmation email. Email beats an in-browser bell icon because it stays with the visitor after they close the tab.
4. **Simple studio updates (only if you actually send them):**
   - If you meant updates about shop drops, kiln openings, or shows, add a single optional email signup in the footer (or one unchecked opt-in checkbox below Message). Handle opt-outs with a standard unsubscribe link inside the emails themselves—no drawer required.

### When those patterns *would* make sense
Only revisit a bell center or preferences drawer if Alder Ceramic Studio later grows into a logged-in storefront, wholesale portal, or multi-step custom commission platform where returning customers track live statuses over time. Even then, inline confirmation is still the better choice for submitting a form.
