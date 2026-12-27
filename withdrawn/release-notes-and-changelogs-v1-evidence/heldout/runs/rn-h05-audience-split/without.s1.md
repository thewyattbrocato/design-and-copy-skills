# Shelfmark 5.2.0 Release Notes

**Release date:** June 2, 2027

---

## API Developers

### Added
- **Cursor pagination on `GET /v2/stock-items`**: Added the `cursor` and `limit` query parameters.
  - Default `limit`: `50`
  - Maximum `limit`: `200`

### Deprecated
- **`page_num` on `GET /v2/stock-items`**: The `page_num` parameter is deprecated and will be removed on **October 1, 2027**.

---

## Workspace Admins

### New
- **Auto-map SSO groups**: Added an **"Auto-map SSO groups"** toggle under **Settings > Security > Single Sign-On**.
  - **Newly created workspaces:** OFF by default.
  - **Existing workspaces:** Unchanged.

### Requirement
- **Minimum scanner app version (offline sync update)**: Handheld scanner app version **5.2.0** or later is required for the offline sync update. Version **5.2.0** is released **June 2, 2027**, on the managed device portal.

### No Change
- **Audit-log retention**: Remains **90 days**. This did not change in 5.2.0.

---

## Warehouse Floor Staff

### What's New on Your Scanner
- **Item already on pick list**: When you scan an item that is already on the current pick list, the handheld barcode scanner app beeps twice and shows an orange border.
- **Automatic upload after Wi-Fi drops**: When warehouse Wi-Fi drops, completed picks are queued on the device and upload automatically once the connection returns. You no longer need to tap **"Retry sync"** after a brief outage. *(Requires scanner app version 5.2.0 or later, released June 2, 2027.)*
