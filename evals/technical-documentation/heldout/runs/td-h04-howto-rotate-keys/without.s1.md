# Rotating Signing Keys in BrambleAuth (Zero Downtime)

How-to guide for on-call operators who already run BrambleAuth in production.

## Prerequisites

- `bramblectl` v3.2 or later
- Admin role on the cluster
- Network access to the control plane

In the commands below, replace `<new-id>` with the key ID returned in Step 1 and `<old-id>` with the ID of the previous signing key.

## Procedure

### 1. Generate a staged key

```sh
bramblectl keys stage --set signing
```

Confirm the output includes:

- `Key ID: <new-id>`
- `State: staged`

Record `<new-id>` for the following steps.

### 2. Confirm all API nodes see the staged key in their verify ring

```sh
bramblectl keys status --set signing
```

Wait until every listed node shows `verify: active` for `<new-id>` before moving to Step 3.

### 3. Promote the staged key

```sh
bramblectl keys promote <new-id>
```

This promotes `<new-id>` to sign new tokens. The old key remains in verify-only state.

### 4. Wait for the longest active token TTL to elapse

The wait duration depends on the cluster's `token_ttl` setting. Check it with:

```sh
bramblectl config get token_ttl
```

Wait until the longest active token TTL has elapsed before retiring the old key.

### 5. Retire the previous key

```sh
bramblectl keys retire <old-id>
```

## Rollback

If promoting `<new-id>` causes verification errors **before** retiring `<old-id>`, resume signing with the previous key:

```sh
bramblectl keys promote <old-id>
```
