# Pierside 6.1.0 Release Notes

**Platform:** Pierside (cold-chain freight monitoring platform)  
**Release date:** November 12, 2027

---

## API Developers

### Added
- **Cursor pagination on `GET /v3/sensors`:** Use the `after` and `limit` query parameters.
  - Default `limit`: `25`
  - Maximum `limit`: `100`

### Deprecated
- **`offset` parameter on `GET /v3/sensors`:** Deprecated in 6.1.0. The `offset` parameter will be removed on **March 1, 2028**.

---

## IT Admins

### New Setting
- **Hardware key sign-in toggle:** You can now toggle **"Require hardware key for sign-in"** under **Account > Access > Authentication**.
  - **Newly created organizations:** `OFF` by default.
  - **Existing organizations:** Unchanged.

### Mobile App Release
- **Mobile app version 6.1.0:** Released on **November 12, 2027**, in the company app catalog. Version 6.1.0 is required for automatic offline upload.

### Unchanged
- **Export history retention:** Remains **180 days**. This is unchanged in 6.1.0.

---

## Delivery Drivers

- **Trailer temperature alert:** The mobile app now plays a chime and flashes an amber banner when a trailer stays above **4°C** for **5 minutes**.
- **Automatic upload after dead zones:** When cellular signal drops, temperature readings queue on your phone and upload automatically once signal returns. You no longer need to tap **"Upload now"** after a dead zone.
- **App version required:** Automatic offline upload requires mobile app version **6.1.0**, released on **November 12, 2027**, in the company app catalog.
