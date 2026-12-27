# Shelfmark 5.2.0 Release Notes
**Released:** June 2, 2027

---

## API Developers

### Added
- **Cursor pagination on `GET /v2/stock-items`**: Added `cursor` and `limit` query parameters. `limit` defaults to `50` with a maximum of `200`.

### Deprecated
- **`page_num` on `GET /v2/stock-items`**: Deprecated in version 5.2.0 and scheduled for removal on **October 1, 2027**. Move requests to `cursor` and `limit` before October 1, 2027.

---

## Workspace Admins

### New
- **"Auto-map SSO groups" toggle**: Available under **Settings > Security > Single Sign-On**. It is **OFF** by default for newly created workspaces and unchanged for existing workspaces.

### Required Update
- **Scanner app version 5.2.0**: Minimum required version for the offline sync update (released **June 2, 2027** on the managed device portal).

### Unchanged
- **Audit-log retention**: Remains **90 days**. No change was made to audit-log retention in this release.

---

## Warehouse Floor Staff

### Scanning
- **Already-on-list scan alert**: When you scan an item that is already on the current pick list, your handheld barcode scanner beeps twice and shows an orange border.

### Wi-Fi & Syncing
- **Automatic upload after a Wi-Fi drop**: When warehouse Wi-Fi drops, your completed picks are queued on the scanner and upload automatically once the connection returns. You no longer need to tap **"Retry sync"** after a brief outage.
- **Required scanner app version**: This automatic upload update requires scanner app version **5.2.0** (released **June 2, 2027**).
