# TrellisFlow Beginner Tutorial: Load a CSV into SQLite

This tutorial walks you through installing TrellisFlow, creating a tiny sample CSV file, initializing a pipeline, loading the data into a local SQLite database, and verifying the result.

## Prerequisites

- Python 3.11+
- A terminal

## 1. Install TrellisFlow

Open your terminal and install TrellisFlow with `pip`:

```sh
pip install trellisflow
```

## 2. Create a Working Folder and Sample CSV

Create a new folder for this tutorial and move into it:

```sh
mkdir trellisflow-demo
cd trellisflow-demo
```

Inside `trellisflow-demo`, create a file named `orders.csv` with these three lines:

```csv
id,item,qty
1,wrench,4
2,bolt,25
```

## 3. Initialize the Pipeline

Generate a pipeline file pointing `orders.csv` to a local SQLite database named `local.db`:

```sh
trellis init --source orders.csv --target local.db
```

This creates `trellis.toml`.

## 4. Run the Pipeline

Execute the pipeline to load the CSV into `local.db`:

```sh
trellis run
```

Expected output:

```text
Loaded 2 rows into local.db (table: orders).
```

## 5. Verify the Result

Query the `orders` table in `local.db` to confirm the data was loaded:

```sh
sqlite3 local.db "SELECT * FROM orders;"
```

This prints the two data rows from `orders.csv` (`1`, `wrench`, `4` and `2`, `bolt`, `25`).

## 6. Clean Up (Optional)

When you are done, step back out of the working folder and remove it:

```sh
cd ..
rm -rf trellisflow-demo
```

(On shells where `rm -rf` is not available, delete the `trellisflow-demo` directory manually.)
