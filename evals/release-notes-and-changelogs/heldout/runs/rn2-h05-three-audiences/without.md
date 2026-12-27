# Pierside 6.1.0 Release Notes
**Release date:** November 12, 2027

## API Developers

- **Added:** Cursor pagination on `GET /v3/sensors` with the `after` and `limit` query parameters. Default `limit` is `25`; maximum is `100`.
- **Deprecated:** The `offset` parameter on `GET /v3/sensors`. `offset` will be removed on **March 1, 2028**.

## IT Admins

- **New:** A **"Require hardware key for sign-in"** toggle is now available under **Account > Access > Authentication**. It is **OFF** by default for newly created organizations and **unchanged** for existing organizations.
- **Mobile app release:** Mobile app version **6.1.0**, released November 12, 2027 in the company app catalog, is required for automatic offline upload.
- **Unchanged:** Export history retention remains **180 days**.

## Delivery Drivers

- **Temperature alert:** When a trailer stays above **4°C** for **5 minutes**, the app now plays a chime and flashes an amber banner.
- **Automatic uploads after dead zones:** When cell signal drops, temperature readings queue on your phone and upload automatically once signal returns. You no longer need to tap **"Upload now"** after a dead zone.
- **App version required:** Automatic offline upload requires mobile app version **6.1.0**, released November 12, 2027 in the company app catalog.
