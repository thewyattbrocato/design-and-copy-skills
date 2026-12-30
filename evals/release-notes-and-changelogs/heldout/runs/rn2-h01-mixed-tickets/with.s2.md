## Quarrybook 4.3.0 — July 16, 2027

### Breaking changes

- Starting with version 4.3.0 on July 16, 2027, the legacy JSON v1 import format for recurring appointments is removed. All recurring appointment imports now use JSON v2, which replaces the single `pet` string with separate `pet_name` and `species` fields and requires 24-hour times (`HH:MM`). Clinics importing schedules from spreadsheets or scripts must update their files to JSON v2 before uploading.

### Security

- Staff invite links now expire after 24 hours instead of 7 days, and an invite link is invalidated as soon as it is accepted.

### New

- On Multi-Clinic plans only, automated vaccination-due reminders are now available. Clinic admins must turn on "Send vaccination reminders" under Settings > Reminders.

### Fixed

- Fixed a double-booking bug that occurred when two receptionists confirmed the same exam room within 2 seconds of each other.
