# Pierside 6.1.0

Released November 12, 2027

## API developers

### Deprecated

- On `GET /v3/sensors`, the `offset` query parameter is deprecated and will be removed on March 1, 2028. Migrate callers that use `offset` to cursor pagination with the `after` and `limit` query parameters.

### Added

- `GET /v3/sensors` now supports cursor pagination using the `after` and `limit` query parameters. The default `limit` is `25`, and the maximum `limit` is `100`.

## IT admins

### Added

- Under **Account > Access > Authentication**, IT admins can now toggle "Require hardware key for sign-in". For newly created organizations, this setting is OFF by default. For existing organizations, it is unchanged.

### Unchanged

- Export history retention remains unchanged at 180 days.

## Delivery drivers

- When cellular signal drops, temperature readings queue on your phone and upload automatically once signal returns. You no longer need to tap "Upload now" after a dead zone. Automatic offline upload requires mobile app version 6.1.0, released November 12, 2027, in the company app catalog.
- When a trailer stays above 4°C for 5 minutes, the mobile app plays a chime and flashes an amber banner.
