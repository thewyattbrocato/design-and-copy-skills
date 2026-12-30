**Title:** Firmware 4.2.0-rc1: German and Arabic layout bugs on wall thermostat (Arabic below-zero temperature can be misread)

**Product:** Varmli wall thermostat
**Firmware:** 4.2.0-rc1
**Screen width:** 320 px
**Found:** Tuesday's test session (Sunniva and me), covering German, French and Arabic
**String freeze:** 14 March

### Issues

**1. Arabic, home screen: minus sign on the wrong side of the number (worst issue)**
- **Actual:** When the temperature is below zero, the minus sign appears on the wrong side of the number.
- **Impact:** People could misread the temperature.

**2. German, home screen: mode button label is cut off**
- **Actual:** The button shows "Abwesenheits…"
- **Expected:** The full label, "Abwesenheitsmodus"
- **Details:** The button is fixed at 96 px. The English label, "Away", fits fine.

**3. Arabic, all settings screens: back arrow points the wrong way**
- **Actual:** The arrow points left.
- **Expected:** It points right.

**4. Arabic, home screen: flame icon is mirrored**
- **Actual:** The icon is mirrored.
- **Expected:** It is not mirrored.

### Test coverage
- **French:** Home and schedule screens are fine. Settings screens were **not checked**.
- **Hebrew:** **Not tested at all**, although it ships in the same release.

---

Your notes don't say who will test Hebrew or the French settings screens. If someone has taken those on, add their name under "Test coverage".
