Here is a Northcoast PyData CFP submission draft using only the verified facts provided.

---

### 1. Workshop Title

**Moving Slow Single-Machine pandas ETL Scripts to DuckDB and Polars**

---

### 2. Attendee Description *(144 words)*

Are your single-machine pandas ETL scripts slow on 5–40 GB local datasets? On a 2023 M2 MacBook Pro (16 GB RAM), aggregating a 12 GB synthetic clickstream Parquet file crashed pandas with out-of-memory errors, finished in 8.4 seconds in DuckDB, and finished in 11.2 seconds in Polars.

In this 180-minute hands-on workshop, you will move slow single-machine pandas ETL scripts to DuckDB and Polars. Across 165 minutes of active instruction and lab time (plus a mandatory 15-minute break at the 90-minute mark), Devon Castellano and Hannah Lindholm guide you through local workflows using basic Python functions, SQL `GROUP BY` and `JOIN` queries, and JupyterLab on a 1.2 GB synthetic Parquet dataset. No cloud account or GPU is needed.

This Northcoast PyData session is capped at 35 attendees. Because venue Wi-Fi is unreliable, you must install the required packages and download the dataset before arriving.

---

### 3. Prerequisites & Pre-Workshop Setup Note

**Required Skills**
- Comfort writing basic Python functions
- Comfort writing SQL `GROUP BY` / `JOIN` queries

**Required Software (pre-installed)**
- Python 3.11+
- `duckdb==1.1.3`
- `polars==1.12.0`
- JupyterLab

**Accounts & Hardware**
- No cloud account needed
- No GPU needed

**Pre-Workshop Setup & Logistics Note**
- **Room cap:** 35 attendees.
- **Offline prep required:** Venue Wi-Fi is unreliable, so attendees **must** install `duckdb==1.1.3`, `polars==1.12.0`, and JupyterLab (on Python 3.11+) and download the **1.2 GB synthetic Parquet dataset** before arriving.
- **Dataset vs. benchmark note:** The cited benchmark (pandas out-of-memory crash; 8.4 seconds in DuckDB; 11.2 seconds in Polars) ran on a 2023 M2 MacBook Pro (16 GB RAM) aggregating a 12 GB synthetic clickstream Parquet file. The workshop itself uses the 1.2 GB synthetic Parquet dataset.

---

### 4. Timed 180-Minute Agenda

| Time | Duration | Segment | Focus |
| --- | --- | --- | --- |
| 0–15 min | 15 min | Introduction & Benchmark Walkthrough | Welcome, check that attendees have Python 3.11+, `duckdb==1.1.3`, `polars==1.12.0`, JupyterLab, and the 1.2 GB synthetic Parquet dataset ready locally, frame the 5–40 GB local ETL topic, and walk through the verified 12 GB synthetic clickstream Parquet benchmark. |
| 15–40 min | 25 min | Instruction: DuckDB Approach | Moving slow single-machine pandas ETL logic to DuckDB using basic Python functions and SQL `GROUP BY` / `JOIN` queries in JupyterLab. |
| 40–80 min | 40 min | Hands-On Lab 1: DuckDB | Local lab in JupyterLab applying DuckDB SQL `GROUP BY` and `JOIN` queries to ETL tasks on the 1.2 GB synthetic Parquet dataset. |
| 80–90 min | 10 min | Lab 1 Check-In & Q&A | Review Lab 1 approaches, troubleshoot local questions, and close the first half before the break. |
| 90–105 min | 15 min | **Mandatory Break** | Scheduled 15-minute break at the 90-minute mark. |
| 105–130 min | 25 min | Instruction: Polars Approach | Moving single-machine pandas ETL logic to Polars using basic Python functions in JupyterLab, contrasted with the DuckDB SQL workflow. |
| 130–165 min | 35 min | Hands-On Lab 2: Polars | Local lab in JupyterLab implementing the ETL workflow in Polars on the 1.2 GB synthetic Parquet dataset and comparing the DuckDB and Polars implementations. |
| 165–180 min | 15 min | Wrap-Up & Q&A | Summarize takeaways for 5–40 GB local datasets alongside the verified benchmark results (pandas out-of-memory crash, 8.4 seconds in DuckDB, 11.2 seconds in Polars), followed by open Q&A. |

**Time Summary:** 90 minutes active (first half) + 15 minutes mandatory break + 75 minutes active (second half) = **165 minutes of active instruction and lab time / 180 minutes total**.

---

### 5. Co-Presenter Bios

- **Devon Castellano** is a Staff Data Engineer at BrambleHealth with 6 years of Python and SQL experience.
- **Hannah Lindholm** is an Analytics Engineer at BrambleHealth who maintains internal query templates.

---

*Note: No download links, installation commands, hardware minimums, presenter-specific bio details, or pronouns were added beyond your verified facts—drop in your dataset download link and any speaker contact/handle fields required by the CFP form before submitting.*
