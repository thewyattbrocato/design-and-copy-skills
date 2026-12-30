**Check `lbl_chart`, `btn_clear` and `lbl_open_count` in the app before sending.** Their comments below rest partly on guesses.

**btn_discharge**
```
Button (a command, verb). The vet presses it when an animal is well enough to go home. Medical "discharge a patient", not an electrical discharge or a bodily fluid. The patient is an animal. Users: vets and reception staff.
```

**btn_book**
```
Button (a command, verb): make an appointment. Not the noun "book". Users: vets and reception staff.
```

**lbl_chart**
```
Label. Assumed to be a noun meaning the animal's medical record, not a graph or diagram. Users: vets and reception staff.
```

**btn_clear**
```
Button (a command, verb). Assumed to mean "empty or reset what has been entered or selected". Not the adjective "clear", and not "medically cleared". Users: vets and reception staff.
```

**msg_fast**
```
Instruction to the pet owner on the pre-operation sheet: the animal must stop eating from this time. "Fast" means go without food, not "quick". It is the animal that fasts, not the owner. {time} is the time it starts, e.g. "20:00" (keep the placeholder unchanged). Use the formal address (vous / Sie) if you address the owner directly.
```

**lbl_weight_delta**
```
Label on the patient page showing how the animal's weight has changed since its previous visit. {value} already includes the sign and unit, e.g. "+1.2 kg", and may be a gain or a loss. Do not add a unit. Keep the placeholder unchanged.
```

**lbl_open_count**
```
Label showing how many items are open (unresolved or not yet closed; not "open" as in opening hours or a command to open). {count} is a number, e.g. 3. The item being counted is not confirmed: please ask before translating, as it affects agreement.
```

**To confirm**
1. **Chart:** is it the medical record, or a graph such as weight over time?
2. **Clear:** what gets cleared? If it removes saved data or marks something as cleared, the comment is wrong.
3. **Open:** open *what* (invoices, cases, appointments)? Put that noun in the comment in place of the last sentence.
4. **{time}:** what does it really print? If it includes a date, or "8 pm" rather than "20:00", change the example, since it affects the wording around it.

**Two things comments can't fix**
- `lbl_open_count` needs plural forms. French changes the adjective between 1 and several ("1 ouvert", "3 ouverts"), so a developer should add them in whatever plural format your app uses.
- `{value}` arrives already formatted, so check that French and German users see "+1,2 kg" with a decimal comma, not "+1.2 kg".

The formal address in `msg_fast` is my recommendation; change it if your practices address owners informally.
