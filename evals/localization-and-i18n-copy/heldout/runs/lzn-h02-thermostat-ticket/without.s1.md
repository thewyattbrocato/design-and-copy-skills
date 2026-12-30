**Title:** Fix German truncation and Arabic right-to-left bugs (Varmli thermostat, firmware 4.2.0-rc1)

**Product:** Varmli wall thermostat, firmware 4.2.0-rc1, 320 px wide screen
**Tested:** Tuesday, by Sunniva and me, in German, French and Arabic
**String freeze:** 14 March

### Issues

**1. Arabic, home screen: minus sign on the wrong side of below-zero temperatures (worst issue)**
- **Actual:** When the temperature is below zero, the minus sign lands on the wrong side of the number.
- **Impact:** People could misread the temperature.

**2. Arabic, all settings screens: back arrow points the wrong way**
- **Actual:** The arrow points left.
- **Expected:** It points right.

**3. Arabic, home screen: flame icon is mirrored**
- **Actual:** The icon is mirrored.
- **Expected:** It is not mirrored.

**4. German, home screen: mode button label is cut off**
- **Actual:** The button shows "Abwesenheits…" instead of "Abwesenheitsmodus".
- **Cause:** The button is fixed at 96 px. The English label, "Away", fits.
- **Expected:** The German label is not cut off.

### Test coverage

| Language | Status |
|---|---|
| French | Home and schedule screens fine. **Settings screens not checked.** |
| Hebrew | **Not tested at all**, although it ships in the same release. |

---

**Not part of the ticket:** these are things the front-end team might ask about that your notes don't cover:
- **Hebrew:** it's also a right-to-left language, so I'd check it for issues 1–3. Who will test it, and when?
- **German and Arabic coverage:** which other screens did you look at, and were they fine?
- **String freeze:** fixing issue 4 by shortening the German label would need to happen before 14 March.
