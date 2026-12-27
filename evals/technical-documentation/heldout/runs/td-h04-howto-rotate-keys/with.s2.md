# Rotate BrambleAuth signing keys with zero downtime

Use this guide to rotate signing keys in a production BrambleAuth cluster without downtime. It assumes you are an on-call operator who already runs BrambleAuth in production.

## Prerequisites

- `bramblectl` v3.2 or later
- Admin role on the cluster
- Network access to the control plane

## Procedure

### 1. Stage a new signing key

Generate a staged key in the `signing` set:

```sh
bramblectl keys stage --set signing
```

Confirm the output includes both lines below, and record `<new-id>` for the remaining steps:

```text
Key ID: <new-id>
State: staged
```

### 2. Verify all API nodes load the staged key

Check the `signing` key set status across your API nodes:

```sh
bramblectl keys status --set signing
```

Wait until every listed node shows `verify: active` for `<new-id>`. Do not promote the key before all listed nodes report `verify: active`.

### 3. Promote the staged key

After every listed node reports `verify: active` for `<new-id>`, promote `<new-id>` to sign new tokens:

```sh
bramblectl keys promote <new-id>
```

The previous key (`<old-id>`) remains in verify-only state so active tokens signed with it continue to verify.

### 4. Wait for the longest active token TTL to elapse

Before retiring `<old-id>`, check the cluster's `token_ttl` setting:

```sh
bramblectl config get token_ttl
```

Wait until the longest active token TTL has elapsed, based on your cluster's `token_ttl` value.

### 5. Retire the previous key

After the longest active token TTL has elapsed, retire `<old-id>`:

```sh
bramblectl keys retire <old-id>
```

## Rollback

If promoting `<new-id>` causes verification errors **before** you retire `<old-id>`, resume signing with the previous key:

```sh
bramblectl keys promote <old-id>
```

---

**Before publishing, confirm with engineering:**

- Where operators look up `<old-id>` (and the exact field/output label).
- Exact output and units for `bramblectl config get token_ttl`, plus expected outputs for `bramblectl keys promote` and `bramblectl keys retire`.
- How to confirm success after promotion and retirement, and where to watch for verification errors during the post-promotion window.
- Escalation steps if a node fails to reach `verify: active` or if verification errors appear after retiring `<old-id>`.
