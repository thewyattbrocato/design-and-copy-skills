# Rotating Signing Keys in BrambleAuth (Zero Downtime)

This guide is for on-call operators who already run BrambleAuth in production and need to rotate signing keys without downtime.

## Prerequisites

- `bramblectl` v3.2 or later
- Admin role on the cluster
- Network access to the control plane

## Procedure

### 1. Generate a staged key

```sh
bramblectl keys stage --set signing
```

Confirm the output includes:

```text
Key ID: <new-id>
State: staged
```

Note `<new-id>` for the next steps.

### 2. Confirm all API nodes see the staged key

```sh
bramblectl keys status --set signing
```

Wait until every listed API node shows `verify: active` for `<new-id>` in its verify ring before moving to the next step.

### 3. Promote the staged key

```sh
bramblectl keys promote <new-id>
```

`<new-id>` is promoted to sign new tokens. The previous key (`<old-id>`) remains in verify-only state.

### 4. Wait for the longest active token TTL to elapse

Check the cluster's `token_ttl` setting:

```sh
bramblectl config get token_ttl
```

Wait until the longest active token TTL has elapsed before retiring `<old-id>`.

### 5. Retire the previous key

```sh
bramblectl keys retire <old-id>
```

## Rollback

If promoting `<new-id>` causes verification errors **before** you retire `<old-id>`, resume signing with the previous key:

```sh
bramblectl keys promote <old-id>
```
