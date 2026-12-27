# Shelfmark 5.2.0 — June 2, 2027

## API developers

### Deprecated

- **`page_num` query parameter on `GET /v2/stock-items` (removal: October 1, 2027):** `page_num` is deprecated and will be removed on October 1, 2027. It continues to work until then; move integrations to cursor pagination (`cursor` and `limit`) before October 1, 2027.

### Added

- **Cursor pagination on `GET /v2/stock-items`:** Added `cursor` and `limit` query parameters. `limit` defaults to `50` and has a maximum of `200`.

## Workspace admins

### Action required

- **Minimum scanner app version for the offline sync update:** The offline sync update requires handheld barcode scanner app version **5.2.0** or later (released June 2, 2027 on the managed device portal).

### Added

- **"Auto-map SSO groups" toggle:** Added under **Settings > Security > Single Sign-On**. It is **OFF** by default for newly created workspaces and unchanged for existing workspaces.

### Unchanged

- **Audit-log retention:** Remains **90 days**. This did not change in 5.2.0.

## Warehouse floor staff

### Action required

- **Scanner app version for offline sync:** The offline sync update (automatic upload after a Wi-Fi drop) requires handheld barcode scanner app version **5.2.0** or later, released June 2, 2027.

### Improved

- **Automatic upload when Wi-Fi drops:** When warehouse Wi-Fi drops, completed picks are queued on the device and upload automatically once the connection returns. You no longer need to tap **"Retry sync"** after a brief outage.
- **Duplicate-scan alert:** When you scan an item already on the current pick list, the handheld barcode scanner app now beeps twice and shows an orange border.

---

### Questions for engineering before publishing

- **`GET /v2/stock-items` deprecation:** What happens to requests that pass `page_num` after October 1, 2027 (error response vs. ignored), is there a cutoff time and time zone, what response field returns the cursor value, and is there a migration guide link or deprecation header to include?
- **Scanner app 5.2.0 scope and offline limits:** Does the duplicate-scan alert also require scanner app version 5.2.0? For offline sync, is there a queue limit or outage length after which workers still need to tap "Retry sync"?
- **"Auto-map SSO groups" wording:** Is there a one-line description of what toggling this setting on does (or any plan/role limitation) that admins need in the note?
