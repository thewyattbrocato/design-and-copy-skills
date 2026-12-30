# Pierside 6.1.0 Release Notes

**Platform:** Pierside (cold-chain freight monitoring platform)  
**Release date:** November 12, 2027

---

## API Developers

- **New:** Added cursor pagination to `GET /v3/sensors` via the `after` and `limit` query parameters. `limit` defaults to `25`, with a maximum of `100`.
- **Deprecated:** The `offset` query parameter on `GET /v3/sensors` is deprecated and will be removed on **March 1, 2028**.

---

## IT Admins

- **New toggle:** Under **Account > Access > Authentication**, you can now toggle **Require hardware key for sign-in**. It is **OFF** by default for newly created organizations and **unchanged** for existing organizations.
- **Unchanged (for reference):** Export history retention remains **180 days**. This is not a new change.

---

## Delivery Drivers

- **Trailer temperature chime and banner:** The driver mobile app now plays a chime and flashes an amber banner when a trailer stays above **4°C** for **5 minutes**.
- **Automatic upload after dead zones:** When cellular signal drops, temperature readings queue on your phone and upload automatically once signal returns. You no longer need to tap **Upload now** after a dead zone.
- **App version required for automatic offline upload:** Automatic offline upload requires mobile app version **6.1.0**, released the same day (November 12, 2027) in the company app catalog.
