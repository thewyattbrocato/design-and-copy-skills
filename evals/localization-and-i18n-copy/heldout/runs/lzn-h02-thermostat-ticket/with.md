**Title:** Fix German and Arabic layout bugs on Varmli thermostat (4.2.0-rc1), including misplaced minus sign

**Product:** Varmli wall thermostat
**Firmware:** 4.2.0-rc1
**Screen width:** 320 px
**String freeze:** 14 March

**Summary**
On Tuesday, Sunniva and I checked the interface in German, French and Arabic. We found one problem in German and three in Arabic, and none on the French screens we checked. **The most serious is the Arabic minus sign, because people could misread the temperature.** Coverage was incomplete (see below).

**Issues**

| # | Language | Screen | Actual | Expected |
|---|---|---|---|---|
| 1 (worst) | Arabic | Home | When the temperature is below zero, the minus sign is on the wrong side of the number | Minus sign on the correct side, so the temperature reads correctly |
| 2 | German | Home | Mode button cuts off "Abwesenheitsmodus" and shows "Abwesenheits…". The button is fixed at 96 px. English "Away" fits | Label is not cut off |
| 3 | Arabic | All settings screens | Back arrow points left | Back arrow points right |
| 4 | Arabic | Home | Flame icon is mirrored | Flame icon is not mirrored |

**Test coverage**

| Language | Status |
|---|---|
| German | Checked; issue 2 found on the home screen |
| Arabic | Checked; issues 1, 3 and 4 found |
| French | Home and schedule screens fine. **Settings screens not checked** |
| Hebrew | **Not tested at all**, although it ships in the same release |

**Still open**
- Test the French settings screens.
- Test Hebrew. It is also a right-to-left language, so check it for the same kinds of problems as issues 1, 3 and 4.

---

A few notes for you, not part of the ticket:
- **Additions:** the Hebrew right-to-left suggestion is mine, as is wording the two untested areas as to-dos.
- **Gaps:** your notes don't name an assignee or an owner for the remaining testing. They also don't say which German screens besides home were checked, so the front-end team may ask.
