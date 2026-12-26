Rebuild it as a **600px, single-column email** rather than shrinking the 960px page. Live text carries the message and images are optional. That avoids relying on media queries, background images or CSS positioning, which are inconsistent across your client list.

## What changes from the mockup

| Mockup | Email version |
|---|---|
| 960px canvas | 600px max, fluid below that |
| Headline and button on a 400px photo | Image, then live headline, text and button below it |
| 3-column feature cards | 3 stacked rows: icon left, text right |
| Right sidebar | A section below the features |
| 4-column, 18-link footer | Centered, about 5 links plus legal |
| A button on every card | One primary button; cards get text links |

## Section order

| # | Section | Spec |
|---|---|---|
| 0 | Preheader | Hidden, about 40–100 characters that add to the subject line |
| 1 | Header | Logo about 140px wide, left-aligned, 24px padding, "View in browser" at right |
| 2 | Hero image | 600×300 display, exported at 1200×600, no text baked in |
| 3 | Hero copy | H1 28/34px, 1–2 sentences at 16/24px, **See what's new** button |
| 4 | Features ×3 | 48px icon in a 64px cell; title 18/24px, description 16/24px, "Learn more about [feature] →" |
| 5 | Webinars | Heading, then 3 rows of date and linked title, then "See all webinars" |
| 6 | Footer | Short link list, preferences, unsubscribe, postal address |

I'd cut the webinars from 5 to 3 to keep the email short. If all 5 matter, keep them as compact two-line rows.

## Structure

- Use nested tables with `role="presentation"`, `cellpadding="0"`, `cellspacing="0"` and `border="0"`.
- The outer table is 100% wide. The inner one is `width:100%; max-width:600px`, wrapped in an `<!--[if mso]>` table fixed at 600px, because classic Outlook ignores `max-width`.
- Side padding is 24px at every size, giving 552px of content on desktop.
- Feature rows stay two-cell on phones, so nothing has to stack.
- Put critical styles inline. Treat `<style>` blocks as enhancement only.
- Font: `Arial, Helvetica, sans-serif`. A brand web font won't load in Gmail or classic Outlook.
- Buttons are a `<td bgcolor>` with a padded link, at least 44px tall. Add `mso-padding-alt` on the cell for Outlook. Square corners there are acceptable.
- Keep the HTML **under 100KB**, since Gmail clips at about 102KB.

## Images off

- The headline, button, features and webinars are all live text, so the email still works.
- Logo: `alt="Fieldnote"`, styled bold at about 22px.
- Hero: describe the photo briefly in `alt`, and set a `bgcolor` on its cell.
- Icons: `alt=""`, since the title already says it.
- Set `width` on every `<img>`, with `height:auto` on the hero so it scales.
- Classic Outlook may show its own blocked-image message in place of your alt text.

## Logo and dark mode

**The black transparent PNG can disappear on a dark background.** Ask the designer for a version with a thin white outline or a small solid light plate built into the file, exported at about 280px wide. Make that the default. Swapping to a white logo with CSS won't work everywhere.

Dark mode behaves differently by client:

| Client | Behavior | What you can do |
|---|---|---|
| Apple Mail | Honors `prefers-color-scheme` | Full custom dark palette |
| Outlook.com, newer Outlook apps | Recolors; partly targetable | `[data-ogsc]` / `[data-ogsb]` overrides |
| Gmail iOS/Android | May invert colors itself | Design so inversion still reads |
| Classic Outlook Windows | May invert colors itself | Very little; test it |

Include `<meta name="color-scheme" content="light dark">` and `supported-color-schemes`.

Starting palette (swap in brand colors, then recheck contrast):

| Role | Light | Dark |
|---|---|---|
| Page | `#F3F4F6` | `#111827` |
| Content | `#FFFFFF` | `#1F2937` |
| Text | `#1F2937` | `#F3F4F6` |
| Links | `#1D4ED8` | `#93C5FD` |
| Button / its text | `#1D4ED8` / `#FFFFFF` | same |

Give icons a mid-tone color or a built-in light circle so they survive both modes.

## Before sending

- Test in real clients or Litmus / Email on Acid: Gmail web, iOS and Android; Apple Mail; classic and new Outlook. Check each in dark mode and with images off.
- Include a plain-text version.
- Confirm your sending platform adds one-click unsubscribe headers.

**To tell the designer:** "We need a 600px single-column mockup, a hero photo with no text on it that crops to 2:1, and a logo that reads on dark backgrounds."
