# Store fields and limits

Checked against the stores' own documentation in December 2026. Stores change these; the form in the developer console is the final word.

## Apple

| Field | Limit | Counts for search | Notes |
|---|---|---|---|
| Name | 30 characters | yes | brand first is usual |
| Subtitle | 30 characters | yes | do not repeat the name |
| Keywords | 100, counted in bytes | yes, hidden | commas, no spaces |
| Promotional line | 170 characters | no | can change without a new version |
| Description | 4,000 characters | not known to | plain text, no markup |
| What's new | 4,000 characters | no | for updates, not a first release |

Keyword field: separate with commas and no spaces; leave out words already in the name or subtitle, plurals of a word you have, the category name, "app", and brands you do not own. Single words combine with each other, so a phrase is rarely worth it. Prefer words a person would type over words you would use internally.

Invented list for a bread-baking timer named `Provewell`: `sourdough,dough,starter,oven,loaf,levain,flour,knead,recipe,crust,hydration`, all plain letters, so bytes equal characters.

Reviewers look for: other platforms named in the text, prices in names or pictures, screenshots that do not show the app in use, claims the app does not deliver, and accounts that can be created but not deleted in the app.

## Google Play

| Field | Limit | Notes |
|---|---|---|
| Title | 30 characters | |
| Short description | 80 characters | shown before the reader expands |
| Full description | 4,000 characters | read by search |
| Release notes | 500 characters per language | |

No emoji, repeated marks or shouting capitals in the title (a brand that is written in capitals is fine), and nothing there about rank, price, deals or store programs. Descriptions may not carry anonymous praise. Since search reads the full description, use the natural name of each feature where it belongs, once or twice; lists of search words can get an app suspended.

## Chrome extensions

- Manifest `name`: up to 75 characters; aim for 45 or fewer so it is not cut. `short_name`: about 12.
- Manifest `description`: up to 132 characters, plain text. It also serves as the summary.
- The long description is written in the dashboard: what it does, when it acts, what it can see, where data goes.
- One clear purpose. Ask for the fewest permissions and give a reason for each.

## Slack

In the manifest: name up to 35 characters, short description up to 140, long description at least 175 and at most 4,000. The minimum catches people out; reach it with how it works (what triggers it, where it posts, who sets it up), not padding. Do not suggest Slack made or endorses it.

## Shopify

- App name up to 30 characters, starting with your brand.
- Card subtitle: short, a merchant benefit, no search words; the form shows the limit (62 characters when last seen).
- Introduction up to 100 characters. Details up to 500. Each feature up to 80.
- No statistics, guarantees or outcome claims in these fields.

## Visual Studio Code

- `name`: lower case, no spaces, permanent in links, so choose with care. `displayName`: what people read.
- `description`: one plain sentence.
- `categories`: only from the fixed list, such as Linters, Formatters, Themes, Snippets, Testing, Visualization, Notebooks, Other.
- `keywords`: up to 30 in an array. Search words go here, not in the description.
- The README is the listing page. Open with what it does and one short example; then setup, settings and known limits.

## Any other store

Find the current limits before writing. If you cannot, write to a cautious length, say the limit is unconfirmed, and keep the first sentence able to stand alone.
