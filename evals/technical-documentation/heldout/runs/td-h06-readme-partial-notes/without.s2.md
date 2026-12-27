Here is a clean `README.md` draft based only on what you've confirmed, with explicit `TODO` markers for everything still unfinished.

````markdown
# crane-diff

A small Go CLI that compares two Kubernetes YAML manifest files and highlights changed container ports and environment variables.

> **Status:** Pre-`v0.1`. CLI flags and output formatting are not yet finalized and may change before the first tagged release.

## What it does

- Compares two Kubernetes YAML manifest files
- Highlights changes to container ports and environment variables
- Ignores noisy metadata fields such as `resourceVersion` and `uid` <!-- TODO: list the full set of ignored fields once finalized -->

## Installation

### Prerequisites

- Go `TODO: minimum version from go.mod`

### Build from source

```sh
git clone https://github.com/<owner>/crane-diff.git
cd crane-diff
go build -o crane-diff .
```

<!-- TODO: adjust `.` above if the entrypoint lives under `./cmd/crane-diff`, and replace `<owner>` with your GitHub username or org. -->

<!-- TODO: after tagging v0.1, optionally add: go install github.com/<owner>/crane-diff@v0.1.0 -->

<!-- TODO: add Homebrew instructions once a formula or tap is published. -->

## Usage

<!-- TODO: confirm exact argument order and finalized flags before tagging v0.1. -->

```sh
crane-diff <old-manifest.yaml> <new-manifest.yaml>
```

### Flags

`TODO: paste the finalized flag list (for example, from crane-diff --help).`

## Example

`TODO: paste a real invocation and sample output showing changed container ports, changed environment variables, and ignored metadata fields.`

## License

`TODO: pick a license, add a LICENSE file, and name it here.`
````

### Before tagging `v0.1`

- Replace `<owner>` (and adjust the `go build` package path if `main.go` isn't at the repo root).
- Fill in the minimum Go version from `go.mod` (`go` directive).
- List every ignored metadata field instead of just `resourceVersion` and `uid`.
- Confirm the positional argument syntax and paste the finalized flags.
- Add a real example command and output snippet.
- Pick a license, commit a `LICENSE` file, and update the License section.
- Leave Homebrew out of `v0.1` docs until a formula/tap is published (the HTML comment stays hidden when rendered on GitHub).
- Optionally add `go install` once the module path and `v0.1` tag exist.
