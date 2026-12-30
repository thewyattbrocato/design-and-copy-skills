Here are the descriptions to paste. `lbl_chart`, `btn_clear` and `lbl_open_count` need a quick check in the app first (below).

**btn_discharge**
```
Button (verb). The vet presses it when an animal is well enough to go home. Means releasing the patient from the clinic, not a bodily or electrical discharge. Users: vets and reception staff.
```

**btn_book**
```
Button (verb). Makes an appointment. Not the noun "book". Users: vets and reception staff.
```

**lbl_chart**
```
Label. Meaning not yet confirmed: could be a patient's medical record or a graph. Please query before translating.
```

**btn_clear**
```
Button, probably a verb. What it clears is not yet confirmed (e.g. a form, a search, a selection or an alert). Please query before translating.
```

**msg_fast**
```
Instruction on the pre-op sheet given to the pet's owner. "Fast" is a verb meaning stop eating (not "quick"). It tells the owner when the animal has to stop eating. {time} is the time that starts; keep the placeholder unchanged. Address the reader formally (Sie / vous).
```

**lbl_weight_delta**
```
Label on the patient page showing the animal's change in weight since its previous visit. {value} already includes the unit, e.g. "+1.2 kg", so do not add one. Keep the placeholder; you may move it within the sentence.
```

**lbl_open_count**
```
Label showing how many items are "open". {count} is a number. The item being counted is not yet confirmed, and it affects gender and agreement. Please query before translating.
```

**Check before sending**
1. **Chart:** is it the patient's record or a graph?
2. **Clear:** what disappears or changes when you press it?
3. **Open count:** open *what* (cases, invoices, appointments)? Once you know, replace the "not yet confirmed" sentence with it.

**Two things a description can't fix**
- **`lbl_open_count` needs plural forms.** "1 open" and "3 open" look the same in English, but French and German may need different endings. Ask whoever maintains the code to make it a plural message before translation if possible.
- **Check how `{time}` and `{value}` are formatted.** French and German readers expect "1,2 kg" and usually a 24-hour time. If the code always produces English formats, translators can't correct that.

I assumed formal address for owners, so change it if your practices use something else.
