# Shelfmark 5.2.0 Release Notes

**Release date:** June 2, 2027

---

## API Developers

**Shelfmark 5.2.0 — June 2, 2027**

### Added
- **Cursor pagination on `GET /v2/stock-items`:** Added `cursor` and `limit` query parameters.
  - Default `limit`: `50`
  - Max `limit`: `200`

### Deprecated
- **`page_num` on `GET /v2/stock-items`:** The `page_num` query parameter is deprecated and will be removed on **October 1, 2027**.

---

## Workspace Admins

**Shelfmark 5.2.0 — June 2, 2027**

### Added
- **`"Auto-map SSO groups"` toggle:** Available under **Settings > Security > Single Sign-On**.
  - Newly created workspaces: **OFF** by default.
  - Existing workspaces: Unchanged.

### Requirement
- **Offline sync update:** Requires a minimum scanner app version of **5.2.0**, released **June 2, 2027** on the managed device portal.

### No Change
- **Audit-log retention:** Remains **90 days**. This release does not change audit-log retention.

---

## Warehouse Floor Staff

**Shelfmark 5.2.0 — June 2, 2027**

### Handheld Barcode Scanner App
- **Scanning an item already on the current pick list:** The scanner now beeps twice and shows an orange border.
- **When warehouse Wi-Fi drops:** Completed picks are queued on the device and upload automatically once the connection returns. You no longer need to tap **"Retry sync"** after a brief outage.
  - This update requires scanner app version **5.2.0** or later (minimum version **5.2.0**), released **June 2, 2027** on the managed device portal.
