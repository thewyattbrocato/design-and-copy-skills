### Wording and structure problems

- **Skipped heading levels (`<h1>` → `<h4>`):** Jumping past `<h2>` and `<h3>` breaks the page outline and makes screen-reader heading navigation feel like sections are missing.
- **Generic headings (`Information`, `Details`, `Important`):** Neither screen-reader users jumping by heading nor tired readers skimming the page can tell which section covers hours, what to bring and cost, or high-dose shots.
- **Vague, non-standalone link text (`Click here`, `Read more`, `Learn more`):** In a screen-reader link list read out of context, none of these name their destination, and `Click here` assumes a mouse.
- **Color- and position-only instruction (`Fields marked in red below...`):** Relying on color (`in red`) fails for screen-reader and color-blind users, and `below` leans on visual layout.
- **Buried core info and mixed facts:** The form instruction appears before when and where walk-in shots happen, and `Details` packs two separate topics (what to bring and uninsured cost) into one paragraph.
- **What already works:** `<h1>Flu Shots</h1>` is clear and accurate, and the underlying clinic facts are already short and plain (kept intact below, including `insurance card or photo ID` and `$0` for uninsured residents).

### Rewritten markup

```html
<h1>Flu Shots</h1>

<h2>Walk-in hours and location</h2>
<p>Walk-in flu shots are available Tuesdays and Thursdays at Pinebrook Clinic.</p>
<p><a href="/hours">View Pinebrook Clinic hours</a></p>

<h2>What to bring and cost</h2>
<ul>
  <li>Bring your insurance card or photo ID.</li>
  <li>Uninsured residents pay $0 through the county program.</li>
</ul>
<p><a href="/eligibility">Check eligibility for the county program</a></p>

<h2>High-dose shots for adults 65 and older</h2>
<p><a href="/book-senior">Book a high-dose flu shot for adults 65 and older</a></p>

<h2>Required form fields</h2>
<p>Complete fields marked (required) before your visit.</p>
```

### Notes

- Update the actual form fields to show `(required)` in visible text (not red color alone) and keep the `Required form fields` heading and sentence directly above the form so it is not read as part of the 65+ section.
- Confirm the link labels match each live page — especially `/book-senior`, if it gives information before booking rather than opening a booking form directly. If you want to save readers a click to `/hours`, add `[open hours]` or `[street address]` inline under the walk-in section.
