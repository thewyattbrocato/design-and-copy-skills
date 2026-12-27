# Shelfmark 5.2.0

**Released:** June 2, 2027

---

## API developers

### Deprecated

- **`page_num` on `GET /v2/stock-items` (removed October 1, 2027):** The `page_num` query parameter is deprecated. It still works today, and it will be removed on October 1, 2027. Migrate callers to the `cursor` and `limit` query parameters before that date.

### Added

- **Cursor pagination on `GET /v2/stock-items`:** Added `cursor` and `limit` query parameters. The default `limit` is `50`, and the maximum `limit` is `200`.

---

## Workspace admins

### Action required

- **Update handheld scanners to version `5.2.0` (minimum required):** The offline sync update requires scanner app version `5.2.0` or later. Version `5.2.0` was released June 2, 2027 on the managed device portal.

### New

- **"Auto-map SSO groups" toggle:** Available under **Settings > Security > Single Sign-On**. For newly created workspaces, this setting is **OFF** by default. For existing workspaces, it is unchanged.

### Unchanged

- **Audit-log retention remains 90 days.** This policy did not change in 5.2.0.

---

## Warehouse floor staff

### Action required

- **Scanner app version for offline sync:** To get the automatic upload update when Wi-Fi drops, your handheld barcode scanner app needs to be on version `5.2.0` or later (released June 2, 2027).

### New

- **Automatic upload after a Wi-Fi drop:** When warehouse Wi-Fi drops, completed picks are queued on your device and upload automatically once the connection returns. You no longer need to tap **"Retry sync"** after a brief outage.
- **Duplicate-scan alert:** When you scan an item already on the current pick list, the handheld barcode scanner app beeps twice and shows an orange border.

---

**Questions for engineering before publishing**

- **`GET /v2/stock-items`:** What happens to requests that pass `page_num` on or after October 1, 2027 (error response vs. ignored parameter), does removal take effect at a specific time/time zone, and which response field returns the `cursor` value for the next page?
- **Handheld barcode scanner app:** Is version `5.2.0` also required for the duplicate-scan alert (double beep and orange border), or only for the offline sync update?
- **Admin deployment note:** Is the scanner app version check enforced by Shelfmark, or only needed so devices receive the new offline sync behavior?
