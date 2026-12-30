**Title:** Firmware 4.2.0-rc1: German and Arabic layout bugs on wall thermostat (Arabic below-zero temperature can be misread)

**Product:** Varmli wall thermostat
**Firmware:** 4.2.0-rc1
**Screen width:** 320 px
**String freeze:** 14 March
**Tested:** Tuesday, by Sunniva and me, in German, French and Arabic

### Issues, worst first

**1. Arabic, home screen: minus sign is on the wrong side of the number**
- **Actual:** When the temperature is below zero, the minus sign lands on the wrong side of the number.
- **Expected:** The minus sign is placed correctly, so the temperature reads as below zero.
- **Impact:** This is the worst issue found. People could misread the temperature.

**2. German, home screen: mode button label is cut off**
- **Actual:** The button shows "Abwesenheits…" instead of "Abwesenheitsmodus".
- **Expected:** The label can be read in full.
- **Detail:** The button is fixed at 96 px wide. The English label, "Away", fits.

**3. Arabic, all settings screens: back arrow points the wrong way**
- **Actual:** The arrow points left.
- **Expected:** The arrow points right.

**4. Arabic, home screen: flame icon is mirrored**
- **Actual:** The flame icon is mirrored.
- **Expected:** The flame icon is not mirrored.

### Test coverage

| Language | Status |
|---|---|
| German | Home screen issue found (#2) |
| Arabic | Issues found on home and settings screens (#1, #3, #4) |
| French | Schedule and home screens fine. **Settings not tested.** |
| Hebrew | **Not tested at all**, although it ships in the same release |

---

Notes for you, not part of the ticket:
- **Hebrew:** It's also written right to left, so I'd check it for the three Arabic issues first. They may or may not appear there.
- **Owners:** Your notes don't say who will test Hebrew or French settings, so you may want to assign that before filing.
