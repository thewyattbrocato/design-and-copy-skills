Both come down to keeping recovery safe in a shared room:

*Cmd+Z:* People expect it to undo *their* last change, not silently erase a teammate's edit (often off-screen). Global undo causes accidental data loss and undo wars whenever two people edit at once. Keep a per-user undo stack that reverts only that user's edits.

*Restore snapshot:* Deleting newer versions makes recovery destructive. Pick the wrong snapshot, or restore while someone is editing, and that work vanishes with no audit trail. Append a new version with the old content instead so history stays intact and the restore is reversible.
