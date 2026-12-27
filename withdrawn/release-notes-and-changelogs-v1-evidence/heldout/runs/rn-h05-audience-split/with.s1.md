# Shelfmark 5.2.0 — June 2, 2027

## API developers

### Deprecated
- **`page_num` query parameter on `GET /v2/stock-items` (scheduled for removal October 1, 2027):** `page_num` still works in 5.2.0, but it is deprecated and will be removed on October 1, 2027. Update integrations using `page_num` to use `cursor` and `limit` before that date ([migration guide link]). Starting October 1, 2027, requests passing `page_num` will `[behavior after removal]`.

### Added
- **Cursor pagination on `GET /v2/stock-items`:** Added `cursor` and `limit` query parameters. Default `limit` is `50`; maximum `limit` is `200`.

## Workspace admins

### Action required
- **Handheld barcode scanner app minimum version 5.2.0:** The offline sync update requires scanner app version **5.2.0** or later, released June 2, 2027 on the managed device portal.

### New
- **"Auto-map SSO groups" toggle:** Available under **Settings > Security > Single Sign-On**. This setting is **OFF** by default for newly created workspaces and unchanged for existing workspaces.

### Unchanged
- **Audit-log retention:** Remains 90 days (no change in 5.2.0).

## Warehouse floor staff

### Action required
- **Scanner app version 5.2.0 required:** Automatic upload after Wi-Fi drops requires handheld barcode scanner app version **5.2.0** or later, released June 2, 2027.

### New
- **Automatic upload after Wi-Fi drops:** When warehouse Wi-Fi drops, completed picks are queued on your scanner and upload automatically once the connection returns. You no longer need to tap **"Retry sync"** after a brief outage.
- **Duplicate-scan alert:** When you scan an item already on the current pick list, the handheld barcode scanner app beeps twice and shows an orange border.

---

**Questions for engineering before publishing**

- **API pagination (`GET /v2/stock-items`):** What response field returns the next cursor value, and does the API send any deprecation header or warning when `page_num` is passed?
- **`page_num` removal (October 1, 2027):** Will requests passing `page_num` on or after October 1, 2027 return an error or ignore the parameter? What happens before then if a caller sends both `page_num` and `cursor`?
- **Migration guide:** Is there a migration guide URL or before-and-after request example to replace `[migration guide link]`?
- **"Auto-map SSO groups":** What does enabling this toggle change (for example, which groups map to what), so admins can decide whether to turn it on?
- **Scanner app `5.2.0` scope:** Does the duplicate-scan alert (double beep and orange border) also require scanner app version `5.2.0`?
- **Offline sync limits and floor guidance:** Is there a queue limit or outage duration after which workers still need to tap **"Retry sync"**, and should the floor-staff note explain how to check their app version or who to contact if a scanner is below `5.2.0`?
