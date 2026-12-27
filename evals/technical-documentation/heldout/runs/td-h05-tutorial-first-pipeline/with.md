# Load a CSV into SQLite with TrellisFlow

This tutorial walks you through installing TrellisFlow and loading a two-row CSV file into a local SQLite database.

## Prerequisites

- Python 3.11+
- A terminal
- The `sqlite3` CLI for the verification step `[TBD: confirm prerequisite wording and install guidance if not preinstalled]`

## 1. Install TrellisFlow

Install the package from your terminal:

```sh
pip install trellisflow
```

## 2. Create a working folder and sample CSV

Create a new folder and move into it. The folder name does not matter; this example uses `trellisflow-tutorial`:

```sh
mkdir trellisflow-tutorial
cd trellisflow-tutorial
```

In that folder, create a file named `orders.csv` with these three lines:

```csv
id,item,qty
1,wrench,4
2,bolt,25
```

## 3. Initialize the pipeline

Generate a pipeline configuration pointing to `orders.csv` as the source and `local.db` as the target:

```sh
trellis init --source orders.csv --target local.db
```

This creates `trellis.toml` in your working folder. `[TBD: confirm whether trellis init prints output.]`

You do not need to edit `trellis.toml` for this run.

## 4. Run the pipeline

Execute the pipeline from the same folder:

```sh
trellis run
```

Expected output:

```text
Loaded 2 rows into local.db (table: orders).
```

## 5. Verify the loaded data

Query the `orders` table in `local.db`:

```sh
sqlite3 local.db "SELECT * FROM orders;"
```

The command prints the two data rows from `orders.csv`: `1`, `wrench`, `4` and `2`, `bolt`, `25`. `[TBD: confirm literal output formatting if you want a verbatim expected-output block.]`

## 6. Clean up (optional)

If you do not want to keep `orders.csv`, `trellis.toml`, and `local.db`, move out of the working folder and confirm it contains only the files you created for this tutorial before deleting it (deletion cannot be undone):

```sh
cd ..
```

Then remove the working folder using your terminal or file manager.

---

**Before publishing — confirm with engineering:**
- Whether the `sqlite3` CLI should be listed as a prerequisite (and any supported install path if missing).
- Exact terminal output, if any, printed by `trellis init --source orders.csv --target local.db`.
- Exact literal output of `sqlite3 local.db "SELECT * FROM orders;"` if a verbatim output block is desired.
- Target URL for a separate `trellis.toml` schema reference page to link from here instead of documenting schema details in this tutorial.
