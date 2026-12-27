````markdown
# crane-diff

`crane-diff` is a Go CLI that compares two Kubernetes YAML manifest files and highlights changes to container ports and environment variables while ignoring noisy metadata fields such as `resourceVersion` and `uid`.

> **Status:** Pre-release (`v0.1` not yet tagged). CLI flags, output format, and license are not finalized.

## Prerequisites

- Go `[TBD: minimum Go version from go.mod]`

## Install

`crane-diff` does not have a published Homebrew formula yet (`[TBD: add the Homebrew install command once published, or remove this line]`).

After the module path and release tag are published (`[TBD: confirm module path and Go module tag format]`):

```sh
go install <module-path>@<version-tag>
```

Or clone the repository and build locally (`[TBD: confirm repository URL and main package path]`):

```sh
git clone <repository-url>
cd crane-diff
go build <package-path>
```

Verify the install by running `[TBD: confirm verification command and expected output]`.

## Usage

Confirm whether the CLI accepts positional file arguments or flags before publishing this section (`[TBD: confirm exact synopsis and argument order]`):

```sh
crane-diff <old-manifest.yaml> <new-manifest.yaml>
```

Expected output:

```text
[TBD: paste actual output from comparing two sample manifests]
```

## Comparison behavior

- **Highlighted fields:** Changed container ports and environment variables (`[TBD: list any additional compared fields, and state whether multi-document YAML streams or stdin are supported]`).
- **Ignored metadata fields:** `resourceVersion`, `uid`, and `[TBD: list any remaining ignored metadata fields]`.

## Options and exit codes

CLI flags are not finalized.

| Flag | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `[TBD]` | `[TBD]` | `[TBD]` | `[TBD]` | `[TBD: finalize flags before v0.1]` |

Exit codes: `[TBD: confirm exit codes, including whether detected differences or invalid YAML return non-zero codes]`.

## License

`[TBD: choose a license and add a matching LICENSE file]`
````

### Confirm before tagging `v0.1`

- **Build and install metadata:** Minimum Go version from `go.mod`, repository URL, Go module path, `main` package path, and release tag format (`v0.1` vs. semver `v0.1.0`), plus a command to confirm the binary runs.
- **Homebrew:** Either publish the formula and add the install command, or remove the Homebrew line.
- **CLI contract:** Final synopsis (positional arguments vs. flags), complete flag table (type, required/optional, default, behavior), and exit codes.
- **Diff scope and output:** Any additional compared or ignored fields beyond `resourceVersion` and `uid`, multi-document YAML and stdin support, and real output copied from a two-manifest run.
- **License:** Chosen license name and a matching `LICENSE` file in the repository root.
