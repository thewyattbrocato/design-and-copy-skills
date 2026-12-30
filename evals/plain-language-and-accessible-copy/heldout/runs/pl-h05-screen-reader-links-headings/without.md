## Problems

| Problem | Why it hurts |
|---|---|
| "Fields marked in red below" | The snippet has no fields. It relies on color, which screen readers don't usually announce, and on position ("below"). |
| Headings jump from `h1` to `h4` | People who navigate by heading may think they've missed levels. |
| "Information", "Details", "Important" | These don't say what's in each section, so a heading list is no help. |
| "Click here", "Read more", "Learn more" | In a list of links, none of these says where it goes. |
| ID and cost share a paragraph | Two unrelated topics are harder to scan and find. |

## Rewrite

```html
<h1>Flu Shots</h1>

<h2>Walk-in days</h2>
<p>Walk-in flu shots are available Tuesdays and Thursdays at Pinebrook Clinic.</p>
<p><a href="/hours">See clinic hours</a></p>

<h2>What to bring</h2>
<p>Bring your insurance card or photo ID.</p>

<h2>Cost if you are uninsured</h2>
<p>Uninsured residents pay $0 through the county program.</p>
<p><a href="/eligibility">Check county program eligibility</a></p>

<h2>High-dose shots for adults 65 and older</h2>
<p>Need a high-dose shot?</p>
<p><a href="/book-senior">Book a high-dose flu shot (65 and older)</a></p>
```

## Check before publishing

- **Link destinations:** I wrote the link text based on the URLs. Confirm that `/hours` shows clinic hours, `/eligibility` covers the county program and `/book-senior` is where people book. If any page does something else, change its link text to match.
- **Required fields:** I removed that sentence. If there is a form elsewhere on the page, put "(required)" in each required field's visible label, add the `required` attribute to the input, and keep any "before your visit" instruction next to the form.

If you can, ask the person who reported the problem to try the new version. The snippet also doesn't show the rest of the page, such as navigation, landmarks or a form, so the frustration could partly come from there.
