# Quarrybook 4.3.0 Release Notes

**Release date:** July 16, 2027

## Breaking Changes

- **Recurring appointment imports require JSON v2.** This release removes the legacy JSON v1 import format for recurring appointments. All imports now use JSON v2, which replaces the single `pet` string with separate `pet_name` and `species` fields and requires 24-hour times (`HH:MM`). Clinics importing schedules from spreadsheets or scripts must update their files before uploading.

## New Features

- **Automated vaccination-due reminders.** Available on Multi-Clinic plans only. Clinic admins must turn on "Send vaccination reminders" under Settings > Reminders.

## Bug Fixes

- **Exam room double-booking.** Fixes a double-booking bug that occurred when two receptionists confirmed the same exam room within 2 seconds of each other.

## Security

- **Staff invite links.** Staff invite links now expire after 24 hours instead of 7 days, and an invite link is invalidated as soon as it is accepted.
