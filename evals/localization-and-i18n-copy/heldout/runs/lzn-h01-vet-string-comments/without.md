Four of these are ready to paste. `lbl_chart`, `btn_clear` and `lbl_open_count` need a quick look in the app first, because each could reasonably be translated in different ways.

**Ready to paste**

| Key | Description |
|---|---|
| `btn_discharge` | Button, verb (command). A vet presses it when an animal is well enough to go home. Means releasing a patient from the clinic, not electrical or bodily-fluid discharge. Users: vets and reception staff. |
| `btn_book` | Button, verb (command): to make an appointment. Not the noun "book". Users: vets and reception staff. |
| `msg_fast` | On the pre-op sheet given to the pet owner. "Fast" is a verb meaning stop eating (not "quick"): the animal must not eat from {time} onwards, before its operation. The instruction is to the owner about their animal, not about the owner's own eating. {time} is replaced with a time; keep the placeholder unchanged. Use clear, polite, non-technical language. |
| `lbl_weight_delta` | Label on the patient page showing the animal's change in weight since its last visit. {value} already includes the unit, e.g. "+1.2 kg", so don't add one. Keep the placeholder unchanged. Users: vets and reception staff. |

**Check these first**

- **`lbl_chart`:** is it the patient's medical record, or a graph (of weight, for example)?
  - Record: "Label, noun: the patient's medical record. Not a graph or diagram."
  - Graph: "Label, noun: a graph showing [what] over time. Not the medical record."
- **`btn_clear`:** what happens when you press it?
  - Empties a form or filter: "Button, verb: empties the [form/search/filter]. Does not delete saved records."
  - Marks something as OK or done: "Button, verb: marks [what] as [approved/resolved]. Not erasing."
- **`lbl_open_count`:** open *what*? Invoices, cases, appointments? French and German may need this to get the word ending right.
  - "Label: number of [items] not yet [completed/paid/closed]. 'Open' is an adjective, not a command. {count} is a number; keep the placeholder unchanged."

If you can't find out before sending, paste this for the unknown ones: "Meaning not yet confirmed. Please do not translate until we clarify."

**Also worth asking a developer:** does `lbl_open_count` support singular and plural forms? A single string may read wrongly in French or German when the count is 1.
