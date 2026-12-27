# Pierside 6.1.0 Release Notes

Released November 12, 2027

---

## API Developers

### Cursor pagination on `GET /v3/sensors`
- **Added:** `GET /v3/sensors` now supports cursor pagination with the `after` and `limit` query parameters.
- **`limit` bounds:** Default is `25`; maximum is `100`.
- **Deprecated:** The `offset` parameter is deprecated and will be removed on March 1, 2028. Update requests that use `offset` to cursor pagination (`after` and `limit`) before that date.

---

## IT Admins

### Hardware key sign-in setting
- **Added:** A **Require hardware key for sign-in** toggle is now available under **Account > Access > Authentication**.
- **Newly created organizations:** OFF by default.
- **Existing organizations:** Unchanged.

### Mobile app version 6.1.0 availability
- Pierside mobile app version **6.1.0** is released on November 12, 2027, in the company app catalog. This version is required for automatic offline upload of temperature readings.

### Export history retention (unchanged)
- Export history retention remains **180 days**. There is no change in version 6.1.0.

---

## Delivery Drivers

### Trailer temperature alert
- The mobile app now plays a chime and flashes an amber banner when a trailer stays above **4°C** for **5 minutes**.

### Automatic uploads after dead zones
- When cellular signal drops, temperature readings queue on your phone and upload automatically once signal returns.
- You no longer need to tap **Upload now** after a dead zone.
- **Version required:** Automatic offline upload requires mobile app version **6.1.0**, released November 12, 2027, in the company app catalog.
