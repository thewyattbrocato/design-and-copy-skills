# Quarrybook 4.3.0 Release Notes

**Release Date:** July 16, 2027

## Breaking Changes
- **Recurring appointment imports now require JSON v2.** The legacy JSON v1 import format for recurring appointments has been removed. All imports now use JSON v2, which replaces the single `"pet"` string with separate `"pet_name"` and `"species"` fields and requires 24-hour times (`HH:MM`). Clinics importing schedules from spreadsheets or scripts must update their files before uploading.

## New Features
- **Automated vaccination-due reminders.** Available on Multi-Clinic plans only. Clinic admins must turn on `"Send vaccination reminders"` under **Settings > Reminders**.

## Bug Fixes
- **Exam room double-booking fix.** Fixed a double-booking bug when two receptionists confirmed the same exam room within 2 seconds of each other.

## Security
- **Staff invite link expiration and invalidation.** Staff invite links now expire after 24 hours instead of 7 days, and an invite link is invalidated as soon as it is accepted.

---

*Excluded from customer-facing notes: PR #601 (no behavior change), PR #607 (CI workflow bump), PR #614 and PR #615 (dark sidebar preference added and reverted — contrast bug in appointment tooltips), PR #622 (internal table column rename), and PR #624 (Prettier formatting).*
