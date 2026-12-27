## 1. Workshop Title

**Recommended:** Outgrowing pandas on One Machine: Migrating 5–40 GB Local ETL to DuckDB and Polars

*Alternates:*
- Beyond Out-of-Memory pandas: Rewriting Local Parquet ETL in DuckDB and Polars
- Single-Machine ETL After pandas: Hands-On DuckDB and Polars for 5–40 GB Datasets

## 2. Attendee Description

*Approximate count (manual recount): ~148 words excluding bullet markers (~151 raw tokens including bullet markers) — within the 120–180 word limit.*

```text
Single-machine pandas ETL scripts can slow down or crash with out-of-memory errors on 5–40 GB local datasets. In this hands-on workshop (35-attendee cap), you will move those workflows to DuckDB and Polars with no cloud account or GPU.

A benchmark on a 2023 M2 MacBook Pro (16 GB RAM) frames the trade-offs: aggregating the 12 GB synthetic clickstream Parquet file crashed pandas with out-of-memory errors, finished in 8.4 seconds in DuckDB, and finished in 11.2 seconds in Polars. In JupyterLab, you will run labs offline on a pre-downloaded 1.2 GB synthetic Parquet dataset.

You will leave able to:
- Rewrite aggregation, JOIN, and GROUP BY steps in DuckDB 1.1.3 and Polars 1.12.0.
- Compare both approaches on readability and local behavior.
- Choose when DuckDB, Polars, or pandas fits your workload.

Prerequisites: basic Python functions, SQL GROUP BY and JOIN queries, and all setup finished before arriving (venue Wi-Fi is unreliable).
```

## 3. Prerequisites & Pre-Workshop Setup Note

**Skill Prerequisites**
- Comfort writing basic Python functions
- Comfort writing SQL `GROUP BY` and `JOIN` queries

**Software & Environment (Install Before Arriving)**
- Python 3.11+
- `duckdb==1.1.3`
- `polars==1.12.0`
- JupyterLab
- No cloud account or GPU is needed.

**Dataset & Offline Requirement**
- Venue Wi-Fi is unreliable. Before arriving, install all required packages above and download the **1.2 GB synthetic Parquet dataset** from `[add dataset download URL]` (plus workshop notebooks/materials from `[add workshop materials URL]`).
- Confirm locally that Python 3.11+ is active, `duckdb` version `1.1.3` and `polars` version `1.12.0` are importable inside JupyterLab, and the 1.2 GB Parquet file is saved on disk before the session begins.
- *Dataset note:* Workshop labs run on the 1.2 GB synthetic Parquet dataset. The separate 12 GB synthetic clickstream Parquet file cited in the benchmark was run on a 2023 M2 MacBook Pro (16 GB RAM); attendees do not need to download 12 GB.
- **Room cap:** 35 attendees.

## 4. Timed 180-Minute Agenda

*180 minutes total: 165 minutes of active instruction and lab time, plus a mandatory 15-minute break at the 90-minute mark.*

| Time | Duration | Block | Focus & Checkpoint |
| --- | ---: | --- | --- |
| 0–10 min | 10 min | Welcome & Offline Setup Check | Confirm attendees (up to 35) have Python 3.11+, `duckdb==1.1.3`, `polars==1.12.0`, JupyterLab, and the pre-downloaded 1.2 GB synthetic Parquet dataset ready without relying on venue Wi-Fi. **Checkpoint:** Local dataset opens in JupyterLab. |
| 10–25 min | 15 min | Framing & 12 GB Benchmark Walkthrough | Examine why slow single-machine pandas ETL scripts hit memory limits on 5–40 GB local datasets. Review the benchmark run on a 2023 M2 MacBook Pro (16 GB RAM) aggregating the 12 GB synthetic clickstream Parquet file: pandas crashed with out-of-memory errors, DuckDB finished in 8.4 seconds, and Polars finished in 11.2 seconds (explicitly scoped as a single-laptop synthetic test). |
| 25–35 min | 10 min | Briefing: SQL-First ETL with DuckDB 1.1.3 | Walk through expressing aggregation, `JOIN`, and `GROUP BY` ETL steps as DuckDB SQL called from basic Python functions. |
| 35–75 min | 40 min | Lab 1: DuckDB 1.1.3 ETL Exercise | Attendees implement and run the aggregation, `JOIN`, and `GROUP BY` workflow against the local 1.2 GB synthetic Parquet dataset in JupyterLab, with live presenter troubleshooting across the room. **Checkpoint:** Working DuckDB 1.1.3 notebook producing the expected local output. |
| 75–90 min | 15 min | Lab 1 Debrief & Trade-offs | Review the checkpoint output, unpack common SQL/Parquet migration snags, and confirm attendees are caught up before the break. |
| 90–105 min | 15 min | **Mandatory Break** | Scheduled 15-minute break at the 90-minute mark (active instruction pauses). |
| 105–115 min | 10 min | Briefing: DataFrame-First ETL with Polars 1.12.0 | Map the same aggregation, `JOIN`, and `GROUP BY` logic from Lab 1 into Polars 1.12.0 to prepare a direct comparison with the SQL-first version. |
| 115–155 min | 40 min | Lab 2: Polars 1.12.0 ETL Exercise | Attendees implement the same ETL steps in Polars 1.12.0 against the local 1.2 GB synthetic Parquet dataset in JupyterLab, with live presenter troubleshooting. **Checkpoint:** Working Polars 1.12.0 notebook matching the Lab 1 output. |
| 155–170 min | 15 min | Lab 3: Side-by-Side Comparison | Attendees compare their DuckDB 1.1.3 and Polars 1.12.0 notebooks on readability, SQL vs. Python function ergonomics, and observed local behavior on the 1.2 GB dataset. **Checkpoint:** Simple checklist mapping workload traits to DuckDB, Polars, or pandas. |
| 170–180 min | 10 min | Wrap-Up, Q&A & Troubleshooting Buffer | Answer remaining questions on migrating single-machine pandas scripts, address lingering lab snags, and close at 180 minutes. |

## 5. Co-Presenter Bios

- **Devon Castellano** is a Staff Data Engineer at BrambleHealth with six years of experience in Python and SQL.
- **Hannah Lindholm** is an Analytics Engineer at BrambleHealth who maintains internal query templates.

---

### Pre-Submit Verification Checklist
- Replace `[add dataset download URL]` and `[add workshop materials URL]` in Section 3 once hosted, and confirm whether you will offer an offline fallback (such as local transfer or pre-loaded drives) for attendees who arrive without the 1.2 GB file.
- Verify the **Attendee Description** word count inside Northcoast PyData's submission form box (manual count is ~148 words excluding bullet markers, ~151 including them).
- Confirm whether either presenter wants to add pronouns, verified profile/repo links, or one additional verified sentence (e.g., relevant internal work) to Section 5, and confirm BrambleHealth approval if required.
- Confirm whether attendees need `pandas` installed for anything in the workshop; it is intentionally omitted from Section 3 so prerequisites list only the confirmed packages.
