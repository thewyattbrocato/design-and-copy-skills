All four source strings are ready, so I haven't changed any keys or text. I only expanded the notes. The plural braces balance, and 0, 1, 2, 5 and 21 all read correctly in English. Danish and Dutch both use the same `one`/`other` split.

**General note for translators**
> Bike hire app. Source is British English; target languages are Danish and Dutch. Address the user informally (Danish "du", Dutch "je"). Use one term throughout for "ride" (one hire journey) and one for "lock" (the physical lock on the bike).

unlock_button
"Unlock bike"
Note: Button on the map screen. Verb (an instruction to open the bike's lock), not an adjective. Max 20 characters, including spaces.

ride_summary
"{count, plural, one {You rode # kilometre today.} other {You rode # kilometres today.}}"
Note: Shown after a ride ends. # is the total distance for the whole day, not only the ride just ended, rounded to a whole number. It can be 0. Translate the text inside both inner braces; keep `count`, `plural`, `one`, `other`, `#` and the braces unchanged.

end_ride_error
"We couldn't end your ride. Check that the lock is closed, then try again."
Note: Error message, read while standing next to the bike. "End your ride" means finishing the hire in the app. "Lock" is the physical lock on the bike. Keep it calm and clear.

pause_fee
"Pausing costs {price} per hour."
Note: Shown before the user pauses a ride. "Pausing" means putting the hire on hold, not parking in general or pausing media. {price} arrives formatted with its currency (e.g. "10 kr."); keep it unchanged and don't add a currency symbol.

The informal address is my assumption, so change that line if your app or brand uses the formal form.
