# Northcoast PyData — Hands-On Workshop CFP Submission

## 1. Workshop Title

**Moving Slow Single-Machine pandas ETL Scripts to DuckDB and Polars**

---

## 2. Attendee Description

This hands-on Northcoast PyData workshop covers moving slow single-machine pandas ETL scripts to DuckDB and Polars for 5–40 GB local datasets, with no cloud account or GPU required.

In a benchmark on a 2023 M2 MacBook Pro (16 GB RAM), aggregating a 12 GB synthetic clickstream Parquet file crashed pandas with out-of-memory errors, finished in 8.4 seconds in DuckDB, and finished in 11.2 seconds in Polars.

The workshop runs 180 minutes total, with 165 minutes of active instruction and lab time and a mandatory 15-minute break at the 90-minute mark. Because venue Wi-Fi is unreliable, you must install the required packages and download the 1.2 GB synthetic Parquet dataset before arriving.

Room capacity is capped at 35 attendees. Join Devon Castellano and Hannah Lindholm of BrambleHealth for guided exercises in JupyterLab if you are comfortable writing basic Python functions and SQL `GROUP BY` and `JOIN` queries.

---

## 3. Prerequisites & Pre-Workshop Setup Note

**Skill Prerequisites**
- Comfort writing basic Python functions
- Comfort writing SQL `GROUP BY` and `JOIN` queries

**Software Prerequisites (Pre-Installed)**
- Python 3.11+
- `duckdb==1.1.3`
- `polars==1.12.0`
- JupyterLab

**Not Required**
- No cloud account needed
- No GPU needed

**Pre-Workshop Setup Note**
- Room capacity is capped at **35 attendees**.
- **Venue Wi-Fi is unreliable.** Attendees must install all required packages listed above and download the **1.2 GB synthetic Parquet dataset** before arriving at the workshop. (Note: the 1.2 GB synthetic Parquet dataset is separate from the 12 GB synthetic clickstream Parquet file used in the reference benchmark.)

---

## 4. Timed 180-Minute Agenda

| Time | Duration | Format | Segment |
| --- | --- | --- | --- |
| 0:00–0:15 | 15 min | Welcome & Setup Check | Introductions; confirm local JupyterLab, `duckdb==1.1.3`, `polars==1.12.0`, and the pre-downloaded 1.2 GB synthetic Parquet dataset work offline; review the reference benchmark (2023 M2 MacBook Pro, 16 GB RAM; 12 GB synthetic clickstream Parquet aggregation: pandas OOM crash, DuckDB 8.4 seconds, Polars 11.2 seconds). |
| 0:15–0:35 | 20 min | Instruction | Inspecting a slow single-machine pandas ETL baseline for 5–40 GB local datasets (Parquet reads, transformations, `GROUP BY`, `JOIN`, and out-of-memory failure modes). |
| 0:35–1:00 | 25 min | Instruction & Demo | Translating the pandas ETL steps into DuckDB from Python functions in JupyterLab using SQL `GROUP BY` and `JOIN` queries on the 1.2 GB synthetic Parquet dataset. |
| 1:00–1:30 | 30 min | Hands-On Lab | **Lab 1 (DuckDB):** Migrate a slow single-machine pandas ETL script to DuckDB locally and check outputs and runtimes, with presenter support. |
| **1:30–1:45** | **15 min** | **Break** | **Mandatory 15-minute break (at the 90-minute mark).** |
| 1:45–2:10 | 25 min | Instruction & Demo | Translating the same ETL workflow into Polars using Python functions in JupyterLab on the 1.2 GB synthetic Parquet dataset. |
| 2:10–2:40 | 30 min | Hands-On Lab | **Lab 2 (Polars):** Migrate the ETL script to Polars locally, verify outputs against the DuckDB version, and observe local runtimes, with presenter support. |
| 2:40–3:00 | 20 min | Discussion & Q&A | Comparing DuckDB and Polars for migrating slow single-machine pandas ETL scripts on 5–40 GB local datasets, followed by open Q&A and wrap-up. |

**Time totals:** 90 min (active) + 15 min (mandatory break at 90 min) + 75 min (active) = **180 minutes total** (**165 minutes** of active instruction and lab time).

---

## 5. Co-Presenter Bios

- **Devon Castellano** — Staff Data Engineer at BrambleHealth, with 6 years of Python and SQL experience.
- **Hannah Lindholm** — Analytics Engineer at BrambleHealth, who maintains internal query templates.

---

*Checks & omitted items:*
- *Attendee Description length: 146 words by whitespace count (manually counted; automated Python count was blocked by a local command permission rule).*
- *Left out intentionally because not provided in the verified facts: download URL for the 1.2 GB synthetic Parquet dataset, presenter contact details/pronouns/prior talks, a pinned JupyterLab version, and minimum attendee RAM specs.*
