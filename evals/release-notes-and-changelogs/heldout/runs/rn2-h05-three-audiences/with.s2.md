# Pierside 6.1.0 — November 12, 2027

## API developers

### Deprecated

- The `offset` query parameter on `GET /v3/sensors` is deprecated and will be removed on March 1, 2028. Use cursor pagination with the `after` and `limit` query parameters instead.

### Added

- `GET /v3/sensors` now supports cursor pagination with the `after` and `limit` query parameters. The default `limit` is 25, and the maximum is 100.

## IT admins

- You can now toggle "Require hardware key for sign-in" under Account > Access > Authentication. This setting is OFF by default for newly created organizations and unchanged for existing organizations.
- Export history retention is unchanged and remains 180 days.

## Delivery drivers

- When cellular signal drops, temperature readings queue on your phone and upload automatically once signal returns, so you no longer need to tap "Upload now" after a dead zone. This automatic offline upload requires mobile app version 6.1.0, released November 12, 2027, in the company app catalog.
- When a trailer stays above 4°C for 5 minutes, the mobile app now plays a chime and flashes an amber banner.
