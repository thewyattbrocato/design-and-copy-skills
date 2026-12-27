Both prevent silent data loss in multiplayer:

*Cmd+Z:* Users expect undo to revert _their_ last change, not erase a teammate's edit off-screen. A global stack wipes work they never touched and causes users to revert each other. Scope undo per user so it only inverts their own edits, preserving concurrent ones.

*Restore snapshot:* Deleting newer versions makes recovery irreversible. Pick the wrong snapshot, or need a line from a later draft, and that work plus its audit trail are gone. Instead, append a new version matching the old snapshot so the restore itself stays reversible and history remains intact.
