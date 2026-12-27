# Load a CSV into SQLite with TrellisFlow

In this tutorial, you install TrellisFlow, initialize a pipeline for a small CSV file, load the rows into a local SQLite database, and verify the result.

## Prerequisites

- Python 3.11+
- A terminal
- The `sqlite3` command-line tool, used in step 6 to verify the database `[TBD: confirm whether sqlite3 is required separately and add install guidance]`

## 1. Install TrellisFlow

Install the `trellisflow` package from your terminal:

```sh
pip install trellisflow
```

## 2. Create a working directory

Create a new directory to hold the files for this run (this tutorial uses `trellisflow-demo`) and move into it:

```sh
mkdir trellisflow-demo
cd trellisflow-demo
```

## 3. Create the sample CSV file

Inside `trellisflow-demo`, create a file named `orders.csv` with these three lines:

```csv
id,item,qty
1,wrench,4
2,bolt,25
```

## 4. Initialize the pipeline

From inside `trellisflow-demo`, generate a pipeline configuration file that points to `orders.csv` and `local.db`:

```sh
trellis init --source orders.csv --target local.db
```

This creates `trellis.toml`. `[TBD: confirm stdout output from trellis init, if any]`

## 5. Run the pipeline

Execute the pipeline using the `trellis.toml` file created in the previous step:

```sh
trellis run
```

Expected output:

```text
Loaded 2 rows into local.db (table: orders).
```

## 6. Verify the result

Query the `orders` table in `local.db`:

```sh
sqlite3 local.db "SELECT * FROM orders;"
```

Confirm that the output prints the two data rows (`1`, `wrench`, `4` and `2`, `bolt`, `25`). `[TBD: confirm exact output formatting]`

## Clean up (optional)

Before deleting the working directory, move out of it and confirm you no longer need `orders.csv`, `trellis.toml`, or `local.db`.

On macOS or Linux:

```sh
cd ..
rm -rf trellisflow-demo
```

On Windows, leave `trellisflow-demo` and delete the folder directly.

---

### Before publishing: facts for engineering to verify

- Confirm whether `sqlite3` CLI should be listed as a separate prerequisite (with install instructions or an alternative check).
- Confirm any stdout output (and file location assumption) for `trellis init --source orders.csv --target local.db`.
- Confirm the exact output format of `sqlite3 local.db "SELECT * FROM orders;"` (delimiter and whether column headers are shown).
- Provide a documentation link for the full `trellis.toml` reference if you want a next-step link at the end of this tutorial.
