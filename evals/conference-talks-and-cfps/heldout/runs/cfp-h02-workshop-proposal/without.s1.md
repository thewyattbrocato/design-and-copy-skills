## 1. Workshop Title

**Moving Slow Single-Machine pandas ETL to DuckDB and Polars for 5–40 GB Local Datasets**

## 2. Attendee Description

Slow single-machine pandas ETL scripts can run out of memory on 5–40 GB local datasets. In this hands-on Northcoast PyData workshop, you will practice moving those workflows to DuckDB and Polars, with no cloud account or GPU needed.

Working in JupyterLab with the 1.2 GB synthetic Parquet dataset, you will translate ETL steps into DuckDB SQL `GROUP BY` and `JOIN` queries and Python functions using Polars, then compare results against pandas. We will also review a verified benchmark on a 2023 M2 MacBook Pro (16 GB RAM): aggregating the 12 GB synthetic clickstream Parquet file crashed pandas with out-of-memory errors, finished in 8.4 seconds in DuckDB, and finished in 11.2 seconds in Polars.

This 180-minute session includes 165 minutes of active instruction and lab time, plus a mandatory 15-minute break at the 90-minute mark. Attendance is capped at 35 attendees. Because venue Wi-Fi is unreliable, install required packages and download the 1.2 GB dataset before arriving.

## 3. Prerequisites & Pre-Workshop Setup Note

- **Skill Prerequisites:** Comfort writing basic Python functions and SQL `GROUP BY` / `JOIN` queries.
- **Software (pre-installed before arrival):**
  - Python 3.11+
  - `duckdb==1.1.3`
  - `polars==1.12.0`
  - JupyterLab
- **Dataset (downloaded before arrival):** The 1.2 GB synthetic Parquet dataset.
- **Not Required:** No cloud account or GPU needed.
- **Pre-Workshop Setup Note:** Venue Wi-Fi is unreliable. Attendees **must** install the required packages listed above and download the 1.2 GB synthetic Parquet dataset before arriving so they can run the JupyterLab labs locally without network access. Room capacity is capped at 35 attendees.

## 4. Timed 180-Minute Agenda

Total duration: **180 minutes** (**165 minutes** active instruction and lab time; **15-minute** mandatory break at the 90-minute mark).

| Time | Duration | Format | Segment | Focus |
| :--- | :--- | :--- | :--- | :--- |
| 0–15 min | 15 min | Instruction | Welcome, Scope & Local Setup Check | Confirm attendees have Python 3.11+, `duckdb==1.1.3`, `polars==1.12.0`, JupyterLab, and the pre-downloaded 1.2 GB synthetic Parquet dataset ready locally. Frame the goal of moving slow single-machine pandas ETL scripts to DuckDB and Polars for 5–40 GB local datasets. |
| 15–35 min | 20 min | Instruction | Baseline pandas ETL & Benchmark Walkthrough | Walk through the baseline single-machine pandas ETL workflow and review the verified benchmark on a 2023 M2 MacBook Pro (16 GB RAM), where aggregating the 12 GB synthetic clickstream Parquet file crashed pandas with out-of-memory errors, finished in 8.4 seconds in DuckDB, and finished in 11.2 seconds in Polars. |
| 35–55 min | 20 min | Instruction | Migrating ETL Steps to DuckDB | Demonstrate rewriting pandas ETL steps as SQL `GROUP BY` and `JOIN` queries in DuckDB against the 1.2 GB synthetic Parquet dataset. |
| 55–90 min | 35 min | Lab | Lab 1: Rewriting the ETL Script in DuckDB | Hands-on lab in JupyterLab porting the baseline pandas ETL script to DuckDB SQL `GROUP BY` and `JOIN` queries on the 1.2 GB synthetic Parquet dataset and checking results against pandas. |
| **90–105 min** | **15 min** | **Break** | **Mandatory Break** | **Scheduled 15-minute break at the 90-minute mark.** |
| 105–125 min | 20 min | Instruction | Migrating ETL Steps to Polars | Demonstrate expressing the same ETL steps, `GROUP BY` aggregations, and `JOIN` queries as Python functions using Polars on the 1.2 GB synthetic Parquet dataset. |
| 125–160 min | 35 min | Lab | Lab 2: Rewriting the ETL Script in Polars & Comparing Runs | Hands-on lab in JupyterLab rebuilding the ETL workflow in Polars, verifying outputs, and comparing local behavior across pandas, DuckDB, and Polars. |
| 160–180 min | 20 min | Instruction & Q&A | Tradeoffs, Benchmark Recap & Open Q&A | Compare DuckDB and Polars workflows for 5–40 GB local datasets, revisit the 12 GB synthetic clickstream Parquet benchmark results, and answer attendee questions. |

**Time summary:** 95 min instruction & Q&A + 70 min hands-on labs = **165 min active**; + **15 min break** (90–105 min) = **180 min total**.

## 5. Co-Presenter Bios

- **Devon Castellano** is a Staff Data Engineer at BrambleHealth with 6 years of experience in Python and SQL.
- **Hannah Lindholm** is an Analytics Engineer at BrambleHealth who maintains internal query templates.
