**All four are ready to send as written.** The British spelling is right, the wording is clear, and "Unlock bike" (11 characters) leaves room under the 20-character limit.

**One thing to check with a developer:** can `{count}` be 0? A day's total under half a kilometre would round to "You rode 0 kilometres today." If that can happen, use this:

```
ride_summary
"{count, plural, =0 {You rode less than 1 kilometre today.} one {You rode # kilometre today.} other {You rode # kilometres today.}}"
Note: Shown after a ride ends. {count} is the day's total distance (not just this ride), rounded to a whole number. 0 means less than half a kilometre.
```

This assumes ordinary rounding. If you can't confirm before 4, the original is still safe to translate.
