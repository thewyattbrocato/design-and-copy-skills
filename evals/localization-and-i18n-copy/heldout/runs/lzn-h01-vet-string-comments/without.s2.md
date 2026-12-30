**btn_discharge**
> Button (verb, imperative action). A vet presses it when an animal is well enough to go home, to release the patient from the practice. Not a bodily discharge (fluid). Users: vets and reception staff.

**btn_book**
> Button (verb). Makes an appointment. Not the noun "book". Users: vets and reception staff.

**lbl_chart** ⚠️ confirm first
> Label. Believed to be the noun: the patient's medical record, not a graph and not the verb "to chart". Users: vets and reception staff.

**btn_clear** ⚠️ confirm first
> Button (verb): clear or reset something, not the adjective "clear". What it clears is not yet confirmed. Users: vets and reception staff.

**msg_fast**
> Instruction on the pre-op sheet given to the pet owner. "Fast" is a verb meaning the animal must stop eating; it does not mean "quick". {time} is the time from which the animal must not eat. The reader is the owner, so use plain, polite language. The subject is the animal, not the owner.

**lbl_weight_delta**
> Label on the patient page showing the animal's change in weight since its previous visit. {value} already includes the sign and unit, e.g. "+1.2 kg", so don't add a unit. It may be a loss as well as a gain, so avoid wording like "gained". Users: vets and reception staff.

**lbl_open_count** ⚠️ confirm first
> Label showing a number of items that are open (not yet closed or completed). "Open" is an adjective, not the verb. {count} is a number. The kind of item is not yet confirmed.

**Check these in the app before tomorrow**
- **lbl_chart:** does it lead to or head the patient record, or a graph such as weight over time?
- **btn_clear:** what disappears or resets when you press it? A form, a filter, a notification? German and French may pick a different verb for each.
- **lbl_open_count:** open *what*? This matters most, because the adjective has to agree with the noun's gender and number in both languages. Also ask your developers whether it handles singular and plural separately ("1 open" vs. "3 open").

Once you know, replace the "not yet confirmed" wording with the answer. If you can't find out, paste the comments as they are and ask the translators to flag those strings.
