# Rotate BrambleAuth Signing Keys

Rotate signing keys in a production BrambleAuth cluster with zero downtime. This guide is for on-call operators who already run BrambleAuth in production.

## Prerequisites

- `bramblectl` v3.2 or later
- Admin role on the cluster
- Network access to the control plane

Before making changes, record the current signing key ID as `<old-id>` (`[TBD: confirm the command to look up the active signing key ID]`).

## Procedure

### 1. Generate a staged key

Create a new key in the `signing` set:

```bash
bramblectl keys stage --set signing
```

Confirm the output includes the following fields, and record `<new-id>`:

```text
Key ID: <new-id>
State: staged
```

### 2. Confirm all API nodes see the staged key

Before promoting `<new-id>`, verify that every API node has the staged key in its verify ring:

```bash
bramblectl keys status --set signing
```

Wait until every listed node shows `verify: active` for `<new-id>`. `[TBD: confirm expected wait time and action if a node does not reach verify: active]`

### 3. Promote the staged key

Once every listed API node reports `verify: active` for `<new-id>`, promote `<new-id>` to sign new tokens:

```bash
bramblectl keys promote <new-id>
```

`[TBD: confirm expected output]`

The previous key (`<old-id>`) remains in verify-only state.

> **Rollback trigger:** If promotion causes verification errors before you retire `<old-id>`, go to [Rollback](#rollback).

### 4. Wait for the longest active token TTL

Before retiring `<old-id>`, check the cluster's `token_ttl` setting:

```bash
bramblectl config get token_ttl
```

`[TBD: confirm output format and units]`

Wait until the longest active token TTL has elapsed before proceeding to step 5.

### 5. Retire the previous key

Once the longest active token TTL has elapsed, retire `<old-id>`:

```bash
bramblectl keys retire <old-id>
```

`[TBD: confirm expected output and post-retirement verification command]`

## Rollback

If promotion causes verification errors **before** `<old-id>` is retired, resume signing with the previous key:

```bash
bramblectl keys promote <old-id>
```

`[TBD: confirm expected output and post-rollback verification check]`

## Confirm with engineering before publishing

- Command (and output field) to identify `<old-id>` before step 3, and the command to confirm `bramblectl` is v3.2 or later.
- Expected wait time or timeout in step 2, plus troubleshooting steps if any API node does not report `verify: active` for `<new-id>`.
- Exact output format and units of `bramblectl config get token_ttl`, and whether any extra buffer beyond `token_ttl` is required before step 5.
- Expected outputs and post-step verification checks for `bramblectl keys promote <new-id>`, `bramblectl keys retire <old-id>`, and rollback `bramblectl keys promote <old-id>`.
- Signals that indicate verification errors after promotion, and the recovery procedure if errors occur after `<old-id>` is retired.
