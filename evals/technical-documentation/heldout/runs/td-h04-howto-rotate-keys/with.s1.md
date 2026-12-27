# Rotate BrambleAuth signing keys with zero downtime

Use this procedure to rotate signing keys on a production BrambleAuth cluster without interrupting token verification. This guide assumes you already operate BrambleAuth in production.

## Prerequisites

- `bramblectl` v3.2 or later
- Admin role on the target cluster
- Network access to the control plane

## Before you start

- Have the current signing key ID (`<old-id>`) ready before you run Step 3. You need `<old-id>` to retire the old key and to roll back if promotion causes verification errors. `[TBD: confirm command to retrieve <old-id> if not already known]`
- Do not retire `<old-id>` until the longest active token TTL has elapsed after promotion.
- If promoting `<new-id>` causes verification errors before retirement, go directly to [Rollback](#rollback).

## Procedure

### 1. Stage a new signing key

Generate a staged key in the `signing` set:

```sh
bramblectl keys stage --set signing
```

Confirm the output includes both lines:

```text
Key ID: <new-id>
State: staged
```

Record `<new-id>` for the following steps.

### 2. Confirm all API nodes see `<new-id>` in their verify ring

Check the signing key status across all API nodes:

```sh
bramblectl keys status --set signing
```

Wait until every listed node shows `verify: active` for `<new-id>`. Do not promote `<new-id>` until every listed node reports `verify: active`.

### 3. Promote the staged key

Only after every listed node shows `verify: active` for `<new-id>`, promote `<new-id>` to sign new tokens:

```sh
bramblectl keys promote <new-id>
```

`<new-id>` now signs new tokens. `<old-id>` remains in a verify-only state. `[TBD: confirm expected output]`

> If verification errors occur before you retire `<old-id>`, run [Rollback](#rollback).

### 4. Wait until the longest active token TTL has elapsed

Check the cluster's `token_ttl` setting:

```sh
bramblectl config get token_ttl
```

Exact TTL depends on the cluster's `token_ttl` setting. Wait until the longest active token TTL has elapsed after Step 3 before retiring `<old-id>`. `[TBD: confirm output format and unit for token_ttl]`

### 5. Retire the previous key

Only after the longest active token TTL has elapsed, retire `<old-id>`:

```sh
bramblectl keys retire <old-id>
```

`[TBD: confirm expected output and how to verify <old-id> is retired]`

## Rollback

If promoting `<new-id>` causes verification errors **before** you retire `<old-id>`, resume signing with the previous key:

```sh
bramblectl keys promote <old-id>
```

This resumes signing new tokens with `<old-id>`. `[TBD: confirm expected output, the resulting state of <new-id>, and recovery steps if errors appear after retirement]`

## Confirm before publishing

- How operators look up `<old-id>` if it is not already recorded.
- Expected outputs (and any non-zero exit codes) for `bramblectl keys promote`, `bramblectl config get token_ttl` (including unit), and `bramblectl keys retire`.
- Post-retirement verification check and whether retiring `<old-id>` is irreversible.
- Which signal identifies verification errors for triggering rollback, the state of `<new-id>` after rolling back to `<old-id>`, and the recovery procedure if errors occur after retirement.
- Expected action if any listed node does not reach `verify: active` in `bramblectl keys status --set signing`.
