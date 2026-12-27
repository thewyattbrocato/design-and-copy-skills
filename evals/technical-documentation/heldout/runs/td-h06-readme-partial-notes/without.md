Here is a clean `README.md` draft built strictly from what you shared. Unfinished or unconfirmed details use visible `TODO` placeholders so nothing gets published as fact—and Homebrew is intentionally left out since there is no formula yet.

````markdown
# crane-diff

A small Go CLI that compares two Kubernetes YAML manifest files and highlights changed container ports and environment variables, while ignoring noisy metadata fields like `resourceVersion` and `uid`.

## Requirements

- Go `[TODO: minimum Go version from go.mod]`

## Installation

### From source

```sh
git clone <repo-url>
cd crane-diff
go build . # TODO: adjust path if main lives under cmd/
```

`[TODO: add a go install command once the module path and v0.1 tag are published]`

## Usage

```sh
# TODO: replace with the finalized invocation syntax and flags
crane-diff <first-manifest.yaml> <second-manifest.yaml>
```

`[TODO: document finalized CLI flags and exit codes]`

### Example output

`[TODO: paste actual output from comparing two sanitized sample manifests]`

## What's ignored

Ignores noisy metadata fields such as `resourceVersion` and `uid`.

`[TODO: list the complete set of ignored fields once confirmed]`

## Scope and limitations

`[TODO: note v0.1 boundaries (e.g., other changed fields, multi-document YAML, or unsupported structures)]`

## License

`[TODO: choose a license, add a LICENSE file to the repo root, and state it here]`
````

## Before tagging `v0.1`

- Check `go.mod` and fill in the minimum Go version.
- Replace `<repo-url>`, verify the `go build` target path, and add the exact `go install` line once tagged.
- Finalize and document CLI flags, argument order, and exit codes.
- Replace the example placeholder with real output from two sanitized manifests.
- Confirm and list every metadata field ignored beyond `resourceVersion` and `uid`.
- Clarify v0.1 scope/limitations.
- Pick a license, commit a `LICENSE` file, and update the License section.
- Keep Homebrew out of the README until a formula or tap is actually published.
- Confirm no `TODO` strings remain before tagging.

If you paste your `go.mod`, finalized flags/help output, a sanitized example run, repo URL, and license choice, I can tighten this into the final `v0.1` README.
