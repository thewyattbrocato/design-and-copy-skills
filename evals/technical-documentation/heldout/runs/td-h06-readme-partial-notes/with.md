````markdown
# crane-diff

`crane-diff` is a small Go CLI that compares two Kubernetes YAML manifest files and highlights changed container ports and environment variables, ignoring noisy metadata fields such as `resourceVersion` and `uid`.

> Status: Pre-`v0.1` draft. Resolve every `[TBD: ...]` item and remove this line before tagging `v0.1`.

## Scope

- Compares two Kubernetes YAML manifest files.
- Highlights changes to container ports and environment variables.
- Ignores noisy metadata fields, including `resourceVersion` and `uid`. `[TBD: list all ignored metadata fields]`
- `[TBD: clarify how other changed manifest fields and multi-document YAML files are handled]`

## Prerequisites

- Go `[TBD: confirm minimum Go version from go.mod]`

## Installation

### Go install

Before running this command, ensure your installed Go version meets the minimum listed above.

`[TBD: confirm the module path and release version format, and whether prebuilt binaries or building from source are also supported]`

```sh
go install <module-path>@<version>
```

### Homebrew

A Homebrew formula is not published yet. `[TBD: replace with the install command after publishing, or remove this section for v0.1]`

## Usage

`[TBD: confirm exact synopsis, including argument order, any subcommands, and finalized flags]`

```sh
crane-diff <before.yaml> <after.yaml>
```

### Example

`[TBD: verify this invocation against the finalized CLI and replace the output block with real output from two sample manifests]`

```sh
crane-diff <before.yaml> <after.yaml>
```

Expected output:

```text
[TBD: paste exact stdout/stderr output for a sample container port and environment variable change]
```

## Options

`[TBD: fill in finalized flags once locked for v0.1, or remove if there are no flags]`

| Flag | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `[TBD]` | `[TBD]` | `[TBD]` | `[TBD]` | `[TBD]` |

## Exit codes

`[TBD: list confirmed exit codes and what triggers each]`

## License

`[TBD: pick a license, add a LICENSE file to the repository, and state the license name here]`
````

### Confirm before tagging `v0.1`

- **Go version and install path:** Minimum Go version from `go.mod`, exact module path and tag syntax for `go install`, and whether to list source builds or release binaries (plus a command to verify installation succeeded).
- **Homebrew:** Remove the Homebrew section for `v0.1` or replace it once the formula is published.
- **CLI contract:** Finalized command synopsis, argument order, flags (type, required/optional, default, description), and confirmed exit codes.
- **Diff behavior:** Complete list of ignored metadata fields beyond `resourceVersion` and `uid`, plus how non-port/non-env changes and multi-document YAML files are handled.
- **Sample output:** Exact stdout/stderr from running `crane-diff` on two sample manifests.
- **License:** Chosen license name and matching `LICENSE` file in the repository.
