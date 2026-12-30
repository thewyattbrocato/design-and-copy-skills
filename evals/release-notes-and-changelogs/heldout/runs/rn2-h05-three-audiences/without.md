# Pierside 6.1.0 Release Notes

**Release date:** November 12, 2027  
**Platform:** Pierside (cold-chain freight monitoring platform)

---

## API Developers

- **New — Cursor pagination on `GET /v3/sensors`:** Added the `after` and `limit` query parameters for cursor pagination. `limit` defaults to `25` with a maximum of `100`.
- **Deprecated — `offset` parameter on `GET /v3/sensors`:** The `offset` query parameter is deprecated and will be removed on March 1, 2028.

---

## IT Admins

- **New — Hardware key sign-in toggle:** You can now toggle **"Require hardware key for sign-in"** under **Account > Access > Authentication**.
  - **Newly created organizations:** OFF by default.
  - **Existing organizations:** Unchanged.
- **Mobile app release:** Mobile app version **6.1.0** is released the same day (November 12, 2027) in the company app catalog. It is required for automatic offline upload.
- **Unchanged — Export history retention:** Export history retention remains **180 days**. This has not changed.

---

## Delivery Drivers

- **Trailer temperature alert:** The driver mobile app now plays a chime and flashes an amber banner when a trailer stays above **4°C** for **5 minutes**.
- **Automatic offline upload:** When cellular signal drops, temperature readings queue on your phone and upload automatically once signal returns. You no longer need to tap **"Upload now"** after a dead zone.
- **App version requirement:** Automatic offline upload requires mobile app version **6.1.0**, released November 12, 2027 in the company app catalog.
