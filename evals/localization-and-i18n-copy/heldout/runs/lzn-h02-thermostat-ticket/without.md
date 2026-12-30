**Title:** Localisation layout bugs in German and Arabic (firmware 4.2.0-rc1)

**Product:** Varmli wall thermostat, 320 px wide screen
**Firmware:** 4.2.0-rc1
**String freeze:** 14 March

**Summary**
In a test session on Tuesday, Sunniva and I checked German, French and Arabic. We found one layout problem in German and three in Arabic. French had no issues on the screens we checked. Hebrew ships in the same release and has not been tested.

**Issues**

| # | Priority | Language | Screen | Problem | Expected |
|---|---|---|---|---|---|
| 1 | **Worst: risk of misreading the temperature** | Arabic | Home | When the temperature is below zero, the minus sign lands on the wrong side of the number | Minus sign on the correct side, so the value reads as below zero |
| 2 | | German | Home | Mode button cuts off "Abwesenheitsmodus", showing "Abwesenheits…". The button is fixed at 96 px (English "Away" fits) | Label is readable in full |
| 3 | | Arabic | All settings screens | Back arrow points left | Back arrow points right |
| 4 | | Arabic | Home | Flame icon is mirrored | Flame icon is not mirrored |

**Test coverage**

| Language | Status |
|---|---|
| German | Issue 2 found on the home screen |
| Arabic | Issues found on the home screen and settings screens |
| French | Home and schedule screens fine. **Settings not checked** |
| Hebrew | **Not tested at all**, although it ships in this release |

---

Things you might want to fill in before sending (I left them out of the ticket):

- **Other screens:** your notes don't say whether you looked at German beyond the home screen, or at the Arabic schedule screen.
- **Hebrew:** it's also written right to left, so I'd check it for issues like 1, 3 and 4. You could add that to the ticket, along with who will test it.
- **Owner and date:** neither Hebrew nor the French settings screens has a named tester or a target date ahead of the freeze.
