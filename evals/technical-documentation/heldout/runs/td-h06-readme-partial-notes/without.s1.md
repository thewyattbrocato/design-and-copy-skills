Here is a clean `README.md` draft built strictly from what you have confirmed so far, with placeholders and `<!-- TODO -->` comments for everything that still needs to be finalized before tagging `v0.1`:

```markdown
# crane-diff

Compare two Kubernetes YAML manifest files and highlight changes to container ports and environment variables, ignoring noisy metadata fields.

> **Status:** Pre-`v0.1` draft. CLI flags and output format are not yet finalized.

## What It Does

- Compares two Kubernetes YAML manifest files.
- Highlights changed container ports and environment variables.
- Ignores noisy metadata fields such as `resourceVersion` and `uid`.

<!-- TODO: Confirm the full scope of what is compared (e.g., whether other spec fields are reported) and whether multi-document YAML files are supported. -->

## Requirements

- Go `<go-version>` or later <!-- TODO: Verify the minimum Go version in go.mod. -->

## Installation

Install with Go:

```sh
go install <module-path>@latest
```

Or build from source:

```sh
git clone <repo-url>
cd crane-diff
go build <package-path>
```

<!-- TODO: Replace <module-path>, <repo-url>, and <package-path> (e.g., `.` or `./cmd/crane-diff`). Pin a release tag if desired once v0.1 is published. -->

## Usage

```sh
crane-diff <old-manifest.yaml> <new-manifest.yaml>
```

<!-- TODO: Confirm argument order, supported input paths, and exit code behavior before tagging v0.1. -->

### Flags

<!-- TODO: Document finalized CLI flags and defaults here. -->

### Example Output

<!-- TODO: Add a minimal before/after example and paste real output from running crane-diff. -->

## Ignored Metadata Fields

- `resourceVersion`
- `uid`

<!-- TODO: Add any other metadata fields that crane-diff ignores. -->

## Development

<!-- TODO: Add build/test instructions and issue/PR guidelines once repo conventions are settled. -->

## License

TBD — a license has not been selected yet.

<!-- TODO: Choose a license, add a LICENSE file, and update this section before tagging v0.1. -->
```

### Before tagging `v0.1`

- Fill in `<go-version>` from `go.mod`, plus `<module-path>`, `<repo-url>`, and `<package-path>`.
- Confirm the CLI invocation (`old` vs. `new` argument order), finalized flags, defaults, and exit codes.
- List the complete set of ignored metadata fields (and clarify whether multi-document YAML or other manifest fields are covered).
- Paste actual command output into **Example Output** instead of a mock snippet.
- Pick a license, commit a `LICENSE` file, and replace the `TBD` line.
- Leave Homebrew out of **Installation** until a formula or tap is actually published.
- Remove the pre-`v0.1` status note and remaining `<!-- TODO -->` comments once filled in.
