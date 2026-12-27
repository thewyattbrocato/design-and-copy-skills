# Pierside 6.1.0

Released November 12, 2027

## API developers

### Deprecated

- The `offset` query parameter on `GET /v3/sensors` is deprecated and will be removed on March 1, 2028. If your integration uses `offset`, switch to cursor pagination with the `after` and `limit` query parameters.

### Added

- Added cursor pagination to `GET /v3/sensors` with the `after` and `limit` query parameters. The default `limit` is 25, and the maximum `limit` is 100.

## IT admins

### Added

- You can now toggle "Require hardware key for sign-in" under Account > Access > Authentication. For newly created organizations, this setting is OFF by default; for existing organizations, it is unchanged.

### Unchanged

- Export history retention is unchanged and remains 180 days.

## Delivery drivers

- When cellular signal drops, temperature readings queue on your phone and upload automatically once signal returns. You no longer need to tap "Upload now" after a dead zone. Automatic offline upload requires mobile app version 6.1.0, released November 12, 2027 in the company app catalog.
- When a trailer stays above 4°C for 5 minutes, the Pierside mobile app now plays a chime and flashes an amber banner.
