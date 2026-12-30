## Cookies on our website

We use cookies and similar storage on your device. Essential ones load straight away, as does one used for visitor statistics. Everything else waits until you accept its category. You can change your mind through the Cookie settings link in the footer.

### Essential

| Name | Set by | What it does | How long it lasts |
|---|---|---|---|
| `ttf_sess` | Us (cookie) | Keeps your basket and booking while you move between pages | Until your browsing session ends |
| `ttf_consent` | Us (cookie) | Remembers your cookie choices | 180 days |

### Preferences

| Name | Set by | What it does | How long it lasts |
|---|---|---|---|
| `ttf_lang` | Us (cookie) | Remembers whether you chose English or Gaelic | 1 year |
| `ttf_recent` | Us (local storage) | Remembers the last 5 routes you searched. This list stays on your device | Until you clear it from your browser |

### Analytics (visitor statistics)

| Name | Set by | What it does | How long it lasts | When it loads |
|---|---|---|---|---|
| `_plk_ses` | Plinkstat (cookie) | Groups the pages you view into one visit for our visitor statistics | 30 minutes | Straight away |
| `_plk_id` | Plinkstat (cookie) | Gives you a visitor ID so we can count repeat visits | About 13 months | Only if you accept analytics |

### Marketing (advertising)

| Name | Set by | What it does | How long it lasts |
|---|---|---|---|
| `adr_uid` | Adrovia (cookie) | Recognises your browser so our ads can be shown to you on other sites | 90 days |

---

**For your team (not for the website)**

- **Sort out `_plk_ses` before publishing if you can.** It's tagged essential, but its stated job is visitor statistics, so it loads before anyone has agreed to analytics. I've listed it under Analytics and said that it loads straight away, because that's what your export and banner rules show.
- **My recommendation:** move it to the analytics category in the tag manager. Then delete "as does one used for visitor statistics" from the intro, delete the "When it loads" column, and check that the intro still reads correctly. If you want to keep it as essential, have a lawyer confirm that first.
- **Test the banner:** in a fresh browser, check that only `ttf_sess`, `ttf_consent` and `_plk_ses` appear before you accept anything.
- **Check withdrawal:** find out whether switching a category off in Cookie settings also removes what's already stored. The page doesn't promise that it does.
