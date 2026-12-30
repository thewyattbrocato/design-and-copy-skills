**Title:** Varmli 4.2.0-rc1: localisation layout bugs in Arabic and German

**Product:** Varmli wall thermostat, firmware 4.2.0-rc1, 320 px wide screen
**Found:** Tuesday's test session (Sunniva and I), checking German, French and Arabic
**String freeze:** 14 March

### Issues, most serious first

**1. Arabic, home screen: minus sign on the wrong side of below-zero temperatures**
- **Actual:** When the temperature is below zero, the minus sign appears on the wrong side of the number.
- **Expected:** The minus sign is correctly placed, so the value clearly reads as below zero.
- **Impact:** This is the worst issue found. People could misread the temperature.

**2. German, home screen: mode button label cut off**
- **Actual:** The button shows "Abwesenheits…" instead of "Abwesenheitsmodus". The button is fixed at 96 px wide. The English label, "Away", fits.
- **Expected:** The German label is readable in full.

**3. Arabic, all settings screens: back arrow points the wrong way**
- **Actual:** The arrow points left.
- **Expected:** The arrow points right.

**4. Arabic, home screen: flame icon is mirrored**
- **Actual:** The flame icon is mirrored.
- **Expected:** The flame icon is not mirrored.

### Test coverage
- **French:** Home and schedule screens checked, both fine. Settings screens **not tested**.
- **Hebrew:** **Not tested at all**, although it ships in the same release.

---

**For you, not part of the ticket:**
- **Minus sign:** your notes don't say which side it appears on or where it should be. A screenshot, or one "shows X, should show Y" line, would help the team fix and verify it.
- **Hebrew:** it is also written right to left, so I'd check it for issues 1, 3 and 4. That is my inference, not a test result.
