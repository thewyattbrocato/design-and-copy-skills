Routine backup success shouldn't interrupt users. A 3am push wakes them with nothing to act on, driving them to revoke notification permissions so real alerts get missed. A red blocking modal is worse: it steals focus (meant for irreversible or security choices) and signals an error when nothing broke.

Instead, keep successes silent: update a "Last backup" timestamp inline with a passive log or optional email digest. Reserve push, email, and persistent inline errors for *failed* backups, respecting quiet hours in their timezone. If anyone wants success pings, make them opt-in and passive.
