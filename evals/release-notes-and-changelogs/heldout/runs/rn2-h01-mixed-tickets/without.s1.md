# Quarrybook 4.3.0

**Release date:** July 16, 2027

## Breaking changes

- **Legacy JSON v1 import format removed for recurring appointments.** All imports now use JSON v2, which replaces the single `pet` string with separate `pet_name` and `species` fields and requires 24-hour times (`HH:MM`). Clinics importing schedules from spreadsheets or scripts must update their files before uploading.

## New

- **Automated vaccination-due reminders.** Available on Multi-Clinic plans only. Clinic admins must turn on "Send vaccination reminders" under Settings > Reminders.

## Fixes

- **Exam room double-booking.** Fixed a double-booking bug when two receptionists confirmed the same exam room within 2 seconds of each other.

## Security

- **Staff invite links.** Staff invite links now expire after 24 hours instead of 7 days, and are invalidated as soon as they are accepted.

---

*Excluded from customer-facing notes (internal or reverted): PR #601 (reminder SMS sender moved to a separate background worker package, no behavior change), PR #607 (CI Node bump), PR #614 and PR #615 (dark sidebar preference added and reverted due to a contrast bug in appointment tooltips), PR #622 (internal table column rename), and PR #624 (Prettier formatting across 31 frontend files).*
