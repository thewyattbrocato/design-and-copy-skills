# Getting Started with TrellisFlow: Load a CSV into SQLite

This tutorial walks you from zero to loading a small CSV file (`orders.csv`) into a local SQLite database (`local.db`) using TrellisFlow.

## Prerequisites

- Python 3.11+
- A terminal

## 1. Install TrellisFlow

Open your terminal and install `trellisflow`:

```bash
pip install trellisflow
```

## 2. Create a Working Folder and Sample CSV

Create a new directory for this walkthrough and move into it:

```bash
mkdir trellisflow-demo
cd trellisflow-demo
```

Create `orders.csv` with the following three lines:

```bash
cat <<'EOF' > orders.csv
id,item,qty
1,wrench,4
2,bolt,25
EOF
```

This gives you one header line (`id,item,qty`) and two data rows (`1,wrench,4` and `2,bolt,25`).

## 3. Initialize the Pipeline File

From inside `trellisflow-demo`, initialize TrellisFlow with `orders.csv` as the source and `local.db` as the target:

```bash
trellis init --source orders.csv --target local.db
```

This creates `trellis.toml` in your working folder.

## 4. Run the Pipeline

Execute the pipeline:

```bash
trellis run
```

Expected output:

```text
Loaded 2 rows into local.db (table: orders).
```

## 5. Verify the Result

Query the `orders` table in `local.db` with `sqlite3`:

```bash
sqlite3 local.db "SELECT * FROM orders;"
```

This prints the two data rows (`1`, `wrench`, `4` and `2`, `bolt`, `25`).

## 6. Clean Up (Optional)

When you are done, move back out of the working directory and remove it (along with `orders.csv`, `trellis.toml`, and `local.db`):

```bash
cd ..
rm -rf trellisflow-demo
```

## Summary

In one run, you installed `trellisflow`, created `orders.csv`, generated `trellis.toml` with `trellis init`, loaded the 2 rows into the `orders` table in `local.db` with `trellis run`, and verified the loaded rows with `sqlite3`.
