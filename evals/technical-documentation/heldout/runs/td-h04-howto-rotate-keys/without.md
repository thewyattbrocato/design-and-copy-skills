# Rotate BrambleAuth Signing Keys (Zero Downtime)

Procedure for on-call operators who already run BrambleAuth in production to rotate signing keys with zero downtime.

## Prerequisites

- `bramblectl` v3.2 or later
- Admin role on the cluster
- Network access to the control plane

## Procedure

### 1. Generate a staged key

```bash
bramblectl keys stage --set signing
```

Confirm the output includes `Key ID: <new-id>` and `State: staged`. Keep `<new-id>` for the steps below.

### 2. Confirm all API nodes see the staged key in their verify ring

```bash
bramblectl keys status --set signing
```

Wait until every listed API node shows `verify: active` for `<new-id>` before moving to Step 3.

### 3. Promote the staged key

```bash
bramblectl keys promote <new-id>
```

`<new-id>` begins signing new tokens. The old key (`<old-id>`) remains in verify-only state.

### 4. Wait for the longest active token TTL to elapse

Check the cluster's `token_ttl` setting:

```bash
bramblectl config get token_ttl
```

Wait until the longest active token TTL has elapsed before retiring the old key.

### 5. Retire the previous key

```bash
bramblectl keys retire <old-id>
```

## Rollback

If promotion causes verification errors before retirement, resume signing with the previous key:

```bash
bramblectl keys promote <old-id>
```
