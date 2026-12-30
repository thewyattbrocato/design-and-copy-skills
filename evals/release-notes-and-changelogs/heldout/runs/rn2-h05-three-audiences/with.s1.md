# Pierside 6.1.0 — November 12, 2027

## API developers

### Deprecated
- The `offset` query parameter on `GET /v3/sensors` is deprecated and will be removed on March 1, 2028. Callers using `offset` should move to cursor pagination using `after` and `limit` before that date.

### Added
- `GET /v3/sensors` now supports cursor pagination using the `after` and `limit` query parameters. The default `limit` is 25, and the maximum `limit` is 100.

## IT admins

### New
- You can now toggle "Require hardware key for sign-in" under Account > Access > Authentication. It is OFF by default for newly created organizations and unchanged for existing organizations.

### Unchanged
- Export history retention remains 180 days. This policy has not changed.

## Delivery drivers

- When cellular signal drops, temperature readings queue on your phone and upload automatically once signal returns. You no longer need to tap "Upload now" after a dead zone. Automatic offline upload requires mobile app version 6.1.0, released November 12, 2027, in the company app catalog.
- When a trailer stays above 4°C for 5 minutes, the mobile app now plays a chime and flashes an amber banner.
