# Quarrybook 4.3.0

**Release date:** July 16, 2027

## Breaking changes

- **Legacy JSON v1 import format removed:** We removed the legacy JSON v1 import format for recurring appointments. All imports now use JSON v2, which replaces the single `pet` string with separate `pet_name` and `species` fields and requires 24-hour times (`HH:MM`). Clinics importing schedules from spreadsheets or scripts must update their files before uploading.

## New features

- **Automated vaccination-due reminders:** Available on Multi-Clinic plans only. Clinic admins must turn on "Send vaccination reminders" under **Settings > Reminders**.

## Security

- **Staff invite links:** Staff invite links now expire after 24 hours instead of 7 days, and are invalidated as soon as they are accepted.

## Bug fixes

- **Exam room double-booking:** Fixed a double-booking bug that occurred when two receptionists confirmed the same exam room within 2 seconds of each other.

---
*Internal note (not for publication): Excluded internal-only changes (PR #601, #607, #622, #624) and the dark sidebar preference because it was reverted (PR #614, #615).*
