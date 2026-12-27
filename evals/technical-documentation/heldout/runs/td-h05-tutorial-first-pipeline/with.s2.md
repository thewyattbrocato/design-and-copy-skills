# Load a CSV into SQLite with TrellisFlow

In this tutorial, you install TrellisFlow, create a small CSV file, initialize a pipeline file, load the CSV into a local SQLite database, and verify the loaded rows.

## Prerequisites

- Python 3.11+
- A terminal
- `sqlite3` CLI for Step 5 (`[TBD: confirm whether sqlite3 should be listed as a required prerequisite or how readers should install it]`)

## 1. Install TrellisFlow

Install TrellisFlow with `pip`:

```sh
pip install trellisflow
```

## 2. Create a working folder and sample CSV

Create a new working folder (for example, `trellisflow-demo`) and move into it:

```sh
mkdir trellisflow-demo
cd trellisflow-demo
```

In that folder, create a file named `orders.csv` with these three lines:

```csv
id,item,qty
1,wrench,4
2,bolt,25
```

## 3. Initialize the pipeline file

Run `trellis init` from inside your working folder, passing `orders.csv` as the source and `local.db` as the target:

```sh
trellis init --source orders.csv --target local.db
```

This creates a pipeline file named `trellis.toml` in your working folder.

## 4. Run the pipeline

Run the pipeline:

```sh
trellis run
```

Expected output:

```text
Loaded 2 rows into local.db (table: orders).
```

## 5. Verify the result in SQLite

Confirm you are still in the working folder that contains `local.db`, then query the `orders` table:

```sh
sqlite3 local.db "SELECT * FROM orders;"
```

Expected result: the command prints the two data rows from `orders.csv` (`1`, `wrench`, `4` and `2`, `bolt`, `25`). `[TBD: confirm exact sqlite3 output formatting]`

## 6. Clean up (optional)

Before removing the working folder, leave it first and make sure it contains only the files from this tutorial. Removing the folder permanently deletes `orders.csv`, `trellis.toml`, and `local.db`.

On macOS or Linux:

```sh
cd ..
rm -rf trellisflow-demo
```

On Windows, move out of the folder and delete `trellisflow-demo` from your shell or File Explorer.

## Next steps

You have completed one CSV-to-SQLite run. To configure pipelines beyond this example, see the `trellis.toml` reference (`[TBD: add link]`).

---

### Details to confirm before publishing

- Whether `sqlite3` CLI should be stated as a prerequisite alongside Python 3.11+ and a terminal (and any recommended install step if missing).
- Whether `trellis init --source orders.csv --target local.db` prints terminal output that readers should check.
- The exact literal output format of `sqlite3 local.db "SELECT * FROM orders;"`.
- The link URL for the `trellis.toml` reference.
