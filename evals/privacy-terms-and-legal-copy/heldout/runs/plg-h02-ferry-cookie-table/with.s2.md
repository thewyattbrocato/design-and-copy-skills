## Cookies on this website

This table lists the cookies and similar storage on our website. Those needed for the site to work load straight away. Preferences, visitor statistics and marketing wait until you accept them, with one exception, marked below. You can change your mind through Cookie settings at the bottom of the page.

### Needed for the site to work

| Name | Set by | What it does | How long it lasts |
|---|---|---|---|
| `ttf_sess` | Tern & Tide Ferries | Keeps your basket and booking while you move between pages | Until you close your browser |
| `ttf_consent` | Tern & Tide Ferries | Remembers your cookie choices | 180 days (about 6 months) |

### Preferences

| Name | Set by | What it does | How long it lasts |
|---|---|---|---|
| `ttf_lang` | Tern & Tide Ferries | Remembers whether you chose English or Gaelic | 1 year |
| `ttf_recent` (browser storage, not a cookie) | Tern & Tide Ferries | Remembers the last 5 routes you searched. This stays on your device | Until it is cleared |

### Visitor statistics

| Name | Set by | What it does | How long it lasts |
|---|---|---|---|
| `_plk_id` | Plinkstat | Gives your browser a visitor ID so we can count repeat visits | 395 days (about 13 months) |
| `_plk_ses` | Plinkstat | Groups the pages you view into one visit for our visitor statistics. **This one loads straight away, without waiting for your choice** | 30 minutes |

### Marketing

| Name | Set by | What it does | How long it lasts |
|---|---|---|---|
| `adr_uid` | Adrovia | Recognises your browser so our ads can be shown to you on other sites | 90 days (about 3 months) |

---

**For your team (not for the website)**

**Fix before publishing if you can: `_plk_ses`.** It's tagged "essential" in the tag manager, but its stated job is visitor statistics. That means it loads before anyone has accepted analytics. I've listed it under statistics and said what it does today, because calling it necessary or saying all statistics wait for consent would be misleading.

I recommend moving it to the analytics category. Then delete the bold sentence in its row, and ", with one exception, marked below" from the intro. If someone believes it really is essential, take that to a lawyer first.

**Worth checking with your developer:**
- Do the preferences, analytics and marketing items, including `ttf_recent`, really wait for acceptance?
- When someone withdraws consent, are the cookies and stored routes already on their device removed, or do they just stop being used? The intro makes no promise either way.
