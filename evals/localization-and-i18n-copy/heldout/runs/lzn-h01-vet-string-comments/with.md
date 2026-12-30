Here are the comments. The last three in the table rest on things I couldn't confirm, so check those before sending.

| Key | Source | Description to paste |
|---|---|---|
| `btn_discharge` | Discharge | Button (verb). The vet presses it when an animal patient is well enough to go home. "Discharge" means releasing the patient from the practice's care, not a bodily or electrical discharge. |
| `btn_book` | Book | Button (verb): make an appointment. Not the noun "book". Users are vets and reception staff. |
| `msg_fast` | Fast from {time} | Instruction on the pre-operation sheet given to the pet owner. It means "the animal must stop eating from this time". "Fast" means go without food, not "quickly". {time} is filled in by the software with the point when fasting starts; keep it unchanged, and move it wherever your grammar needs. Use plain language for a non-specialist. |
| `lbl_weight_delta` | {value} since last visit | Label on the patient page showing the change in the animal's weight since its previous visit. {value} includes sign and unit, e.g. "+1.2 kg". Keep {value} unchanged; do not add a unit. It can be moved within the sentence. |
| `lbl_chart` | Chart | Label. **Meaning not yet confirmed:** it could be the patient's medical record or a graph (such as weight over time). Please ask before translating. |
| `btn_clear` | Clear | Button. **Meaning not yet confirmed:** probably the verb "empty or remove", but what it removes is unknown. It could also relate to medically clearing a patient. Please ask before translating. |
| `lbl_open_count` | {count} open | Label showing a number of open items. {count} is a number; keep it unchanged. **The item being counted is not yet confirmed.** Please ask before translating, as the noun affects agreement ("open" may need a different gender or plural form). |

**To settle the last three**, find each one on screen or search the code for the key:

- **`lbl_chart`:** does it open a patient's record, or label a graph?
- **`btn_clear`:** what changes when you press it: a form, a search box, a list of alerts, a patient's status? If it deletes saved data, say so in the comment.
- **`lbl_open_count`:** what is being counted: invoices, cases, appointments, tasks?

If you tell me the answers, I'll rewrite those rows.

**Two other things to check:**

- **Plurals:** `lbl_open_count` may need separate singular and plural messages in the code, since French and German can change the word for "open" between 1 and several. A comment can't fix that.
- **Time format:** make sure `{time}` is formatted for the owner's language (German and French normally use the 24-hour clock). If it can fall on the day before surgery, check that the sheet shows which day.
