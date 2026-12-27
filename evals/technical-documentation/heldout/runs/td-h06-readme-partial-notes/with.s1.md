````markdown
# crane-diff

`crane-diff` is a Go CLI that compares two Kubernetes YAML manifest files and highlights changed container ports and environment variables while ignoring noisy metadata fields such as `resourceVersion` and `uid`.

## Status

Pre-release draft prior to tagging `v0.1`. Flags, install channels, and license are not finalized yet.

## Prerequisites and install

- Go `[TBD: minimum Go version from go.mod]`

Once the module path and release tag are published, install with Go:

```sh
go install [TBD: module path]@[TBD: release tag]
```

[TBD: add a source-build command if users should clone and run `go build` directly.]

No Homebrew formula is published yet.

## Usage

[TBD: confirm final invocation syntax, argument order, and whether manifest paths are positional arguments or flags.]

```sh
crane-diff [TBD: flags] <old-manifest.yaml> <new-manifest.yaml>
```

Expected output:

```text
[TBD: paste real output from comparing two sample Kubernetes YAML manifests]
```

### Comparison scope

- **Highlighted changes:** container ports and environment variables.
- **Ignored metadata fields:** `resourceVersion`, `uid`, and `[TBD: list any other ignored metadata fields]`.

## Options

| Flag | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `[TBD: flag]` | `[TBD]` | `[TBD]` | `[TBD]` | `[TBD: finalize CLI flags before v0.1]` |

## Exit codes

| Code | Meaning |
| --- | --- |
| `[TBD]` | `[TBD: confirm exit codes for no changes, changes found, and errors]` |

## License

`[TBD: choose a license and add a LICENSE file before tagging v0.1.]`
````

### Pre-`v0.1` verification checklist

- **Minimum Go version:** Check `go.mod` and replace `[TBD: minimum Go version from go.mod]`.
- **Module and install command:** Confirm the Go module path, package path (for example root vs `cmd/...`), exact release tag format, and whether to add a `git clone` / `go build` option.
- **Homebrew:** Keep the "not published yet" note until the formula exists, or remove it if you do not plan to publish one yet.
- **CLI contract:** Finalize flags (names, types, required/optional, defaults, effects), argument order, and exit codes (no diff, diff found, error).
- **Sample output:** Replace the placeholder block with real output from comparing two sample manifests (and note what prints when there are no differences).
- **Comparison scope:** List all ignored metadata fields beyond `resourceVersion` and `uid`, and note any boundaries (for example multi-document YAML, `initContainers`, or `envFrom`) if relevant to callers.
- **License:** Pick a license, add a `LICENSE` file, and update the License section.
