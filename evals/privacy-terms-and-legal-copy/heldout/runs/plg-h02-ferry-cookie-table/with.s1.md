## Cookies on the Tern & Tide Ferries website

Cookies are small files a website saves on your device. We also use browser storage, which works in a similar way. Essential items load straight away, including one used for visitor statistics. Everything else waits until you accept its category. You can change your mind any time using the Cookie settings link in the footer.

### Essential (load straight away)

| Name | Who sets it | What it does | How long it lasts |
|---|---|---|---|
| `ttf_sess` | Tern & Tide Ferries | Keeps your basket and booking while you move between pages | Until you close your browser |
| `ttf_consent` | Tern & Tide Ferries | Remembers your cookie choices | 180 days (about 6 months) |
| `_plk_ses` | Plinkstat | Groups the pages you view into one visit, for our visitor statistics | 30 minutes |

### Preferences (only if you accept)

| Name | Who sets it | What it does | How long it lasts |
|---|---|---|---|
| `ttf_lang` | Tern & Tide Ferries | Remembers whether you chose English or Gaelic | 1 year |
| `ttf_recent` (browser storage, not a cookie) | Tern & Tide Ferries | Remembers the last 5 routes you searched. This stays on your device | Until you clear it |

### Analytics (only if you accept)

| Name | Who sets it | What it does | How long it lasts |
|---|---|---|---|
| `_plk_id` | Plinkstat | Gives you a visitor ID so we can count repeat visits | 395 days (about 13 months) |

### Marketing (only if you accept)

| Name | Who sets it | What it does | How long it lasts |
|---|---|---|---|
| `adr_uid` | Adrovia | Recognises your browser so our ads can be shown to you on other sites | 90 days (about 3 months) |

---

**For your team, not for the website**

- **Check `_plk_ses` before publishing.** It's tagged essential, but its job is visitor statistics, so it loads before anyone has agreed. The table and intro describe that as it stands. I'd move it to analytics in the tag manager. If you do, move its row to the Analytics table and delete ", including one used for visitor statistics" from the intro.
- **If you want to keep it loading straight away,** ask a lawyer whether it qualifies for an exemption from consent. UK rules have some allowance for statistics, with conditions, including a way for people to object. I haven't assessed whether your setup meets them.
- **Test withdrawal.** Check what happens to cookies and `ttf_recent` when someone switches a category off in Cookie settings. The text only says people can change their mind, not that anything gets deleted.
