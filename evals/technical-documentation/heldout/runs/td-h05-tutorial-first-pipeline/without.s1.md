# Getting Started with TrellisFlow: Load a CSV into SQLite

In this tutorial, you will go from zero to a working TrellisFlow run: creating a tiny `orders.csv` file, initializing a pipeline, loading it into a local SQLite database (`local.db`), and checking the loaded rows.

## Prerequisites

- Python 3.11+
- A terminal

## 1. Install TrellisFlow

Install TrellisFlow with `pip`:

```sh
pip install trellisflow
```

## 2. Create a working folder and `orders.csv`

Make a working directory and move into it:

```sh
mkdir trellisflow-demo
cd trellisflow-demo
```

Create a file named `orders.csv` in that folder with these three lines:

```csv
id,item,qty
1,wrench,4
2,bolt,25
```

You can create it directly from the terminal with:

```sh
cat <<'EOF' > orders.csv
id,item,qty
1,wrench,4
2,bolt,25
EOF
```

## 3. Initialize the pipeline file

Point TrellisFlow at your CSV source and local SQLite target:

```sh
trellis init --source orders.csv --target local.db
```

This creates `trellis.toml`, your pipeline file, in the working directory.

## 4. Run the pipeline

Execute the pipeline:

```sh
trellis run
```

Expected output:

```text
Loaded 2 rows into local.db (table: orders).
```

## 5. Verify the result

Query the `orders` table in `local.db`:

```sh
sqlite3 local.db "SELECT * FROM orders;"
```

This prints the two data rows loaded from `orders.csv` (`1,wrench,4` and `2,bolt,25`).

## 6. Clean up (optional)

When you are finished, leave the working directory and remove it (for example, on a POSIX shell):

```sh
cd ..
rm -rf trellisflow-demo
```

If you used a different folder name or shell, delete that working directory instead.
