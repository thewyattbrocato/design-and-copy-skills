# Pierside 6.1.0

Released November 12, 2027

## API developers

### Deprecated

- The `offset` query parameter on `GET /v3/sensors` is deprecated. It still works today and will be removed on March 1, 2028. If your integration uses `offset`, switch to cursor pagination using the `after` and `limit` query parameters.

### Added

- `GET /v3/sensors` now supports cursor pagination with the `after` and `limit` query parameters. The default `limit` is 25, and the maximum `limit` is 100.

## IT admins

### Added

- You can now toggle "Require hardware key for sign-in" under Account > Access > Authentication. For newly created organizations, it is OFF by default. For existing organizations, it is unchanged.

### Unchanged

- Export history retention remains 180 days (unchanged).

## Delivery drivers

- When a trailer stays above 4°C for 5 minutes, the mobile app plays a chime and flashes an amber banner.
- When cellular signal drops, temperature readings queue on your phone and upload automatically once signal returns, so you no longer need to tap "Upload now" after a dead zone. Automatic offline upload requires mobile app version 6.1.0, released November 12, 2027 in the company app catalog.
