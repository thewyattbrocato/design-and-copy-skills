# Pierside 6.1.0 Release Notes

Released November 12, 2027

## API developers

- **Added:** Cursor pagination on `GET /v3/sensors` using the `after` and `limit` query parameters. Default `limit` is `25`; maximum `limit` is `100`.
- **Deprecated:** The `offset` parameter on `GET /v3/sensors` is deprecated and will be removed on March 1, 2028.

## IT admins

- **Added:** You can now toggle "Require hardware key for sign-in" under **Account > Access > Authentication**. It is OFF by default for newly created organizations and unchanged for existing organizations.
- **Mobile app requirement:** Automatic offline upload requires mobile app version 6.1.0, released November 12, 2027 in the company app catalog.
- **Unchanged:** Export history retention remains 180 days.

## Delivery drivers

- **Temperature alert:** The mobile app now plays a chime and flashes an amber banner when a trailer stays above 4°C for 5 minutes.
- **Automatic upload after dead zones:** When cellular signal drops, temperature readings queue on your phone and upload automatically once signal returns. You no longer need to tap "Upload now" after a dead zone.
- **App version needed:** Automatic offline upload requires mobile app version 6.1.0, released November 12, 2027 in the company app catalog.
