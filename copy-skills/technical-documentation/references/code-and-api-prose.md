# Code, API, CLI, and protocol prose

Load this reference when documenting HTTP APIs, CLI commands, environment variables, code examples, or specialist protocol specifications.

## API endpoint references

Structure each endpoint for fast scanning:

- **Signature:** Method and path in code formatting (`POST /v1/jobs`, `GET /v1/jobs/{job_id}`).
- **One-line summary:** What the endpoint reads, creates, updates, or deletes.
- **Authentication and headers:** Document only confirmed headers; use `[TBD: auth scheme]` when unconfirmed.
- **Parameters / request body table:** Columns for Name, Type, Required, Default (if any), and Description.
- **Responses:** Confirmed status codes and payload fields only; never invent `429` rate limits, `503` retry-after headers, or pagination cursors unless supplied.
- **Minimal example:** Show a request/response pair using only confirmed fields, marking unconfirmed values clearly.

## CLI and environment-variable references

- **Synopsis first:** Show exact command syntax using conventional brackets for optional arguments (`tool subcmd [--flag <value>] <target>`).
- **Typed defaults table:** List flag or variable name, type, required/optional, default value, and concrete effect. If a default is unknown, write `[TBD]` rather than guessing a common number.
- **Exit codes:** List confirmed non-zero codes and their exact causes.
- **Safe examples:** Pair destructive subcommands with a read-only preview or dry-run example when the tool supports one.

## Code samples and command outputs

- Keep every sample self-contained and directly runnable from the stated prerequisites.
- Separate commands from their output (or clearly distinguish them) so readers can copy commands without pulling prompt characters or output lines.
- Show expected output after stateful commands so a reader can confirm success before moving to the next step.
- Use neutral, obviously placeholder tokens (`<token>`, `<project-id>`) instead of strings that resemble real secrets.

## Specialist specifications

When the stated audience is a specialist engineering group (for example firmware, networking, compiler, or database engineers):

- Keep standard domain terminology, byte layouts, bitfields, checksum identifiers, and numeric units verbatim.
- Prefer structured lookup tables (offset, size, type, endianness, description) and explicit state-transition or error-handling rules over narrative paragraphs.
- State exact boundaries (inclusive vs. exclusive length fields, maximum sizes, retry caps) and leave unspecified parameters (such as baud rates or timer intervals) out or explicitly marked unspecified rather than filling them in.
