**All four source strings can go as they are.** Keys, text and placeholders are unchanged. I only added to the notes, so paste these in:

**unlock_button**
"Unlock bike"
Note: Button on the map screen. Verb: the user taps it to open the lock. Max 20 characters, **including spaces, in every language.**

**ride_summary**
"{count, plural, one {You rode # kilometre today.} other {You rode # kilometres today.}}"
Note: Shown after a ride ends. {count} is the day's distance, rounded to a whole number. **It is the total for today, not only the ride just ended. Translate the text inside both branches and keep "count", "plural", "one", "other", # and the braces as they are. The two branches may be identical if your language needs that.**

**end_ride_error**
"We couldn't end your ride. Check that the lock is closed, then try again."
Note: Error message. The user is standing next to the bike. Keep it calm and clear.

**pause_fee**
"Pausing costs {price} per hour."
Note: Shown before the user pauses a ride. {price} arrives already formatted with its currency, e.g. 10 kr. **Keep {price} unchanged. Because it may end in a full stop ("kr."), avoid putting it at the end of the sentence.**

**General note for the top of the file**
> British English source for a bike hire app. Use the same word for "ride", "lock" and "pause" throughout. Address the user informally (Danish "du", Dutch "je").

Change that last sentence if your brand uses the formal "u" or "De".

One thing to check in the code, which needn't hold up the handover: `{price}` should be formatted for the user's locale, so that Dutch and Danish users each get the right decimal mark and currency placement.
