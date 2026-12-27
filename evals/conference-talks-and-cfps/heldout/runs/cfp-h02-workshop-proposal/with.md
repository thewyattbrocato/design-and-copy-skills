## 1. Workshop Title

**Recommended:**
*Outgrowing Single-Machine pandas: Migrating 5–40 GB Local ETL to DuckDB and Polars*

**Alternatives:**
- *When pandas Runs Out of Memory: Hands-On 5–40 GB Local ETL with DuckDB and Polars*
- *Rewriting Slow Local pandas ETL with DuckDB and Polars (No Cloud or GPU Needed)*

---

## 2. Attendee Description

*Approx. 158 words (counted manually; sits within 120–180 words — confirm exact count in the submission form box before pasting).*

Single-machine pandas ETL scripts slow down or crash once local datasets reach 5 to 40 GB. On a 2023 M2 MacBook Pro (16 GB RAM), aggregating a 12 GB synthetic clickstream Parquet file crashed pandas with out-of-memory errors, finished in 8.4 seconds in DuckDB, and finished in 11.2 seconds in Polars.

In this hands-on Northcoast PyData workshop, you will work locally on a 1.2 GB synthetic Parquet dataset in JupyterLab with no cloud account or GPU needed. The 180-minute session is capped at 35 attendees and includes 165 minutes of active instruction and lab time plus a mandatory 15-minute break at the 90-minute mark.

You will leave able to diagnose pandas memory limits, rewrite ETL pipelines in DuckDB SQL and Polars, and compare their speed and trade-offs on local files.

Prerequisites: comfort with basic Python functions and SQL `GROUP BY` and `JOIN` queries. Because venue Wi-Fi is unreliable, install all required packages and download the dataset before arriving.

---

## 3. Prerequisites & Pre-Workshop Setup Note

**Required prior knowledge**
- Comfort writing basic Python functions
- Comfort writing SQL `GROUP BY` and `JOIN` queries

**Software to install before arriving**
- Python 3.11+
- `duckdb==1.1.3`
- `polars==1.12.0`
- JupyterLab

**Hardware & environment**
- No cloud account or GPU is required.
- Workshop capacity is capped at 35 attendees.

**Mandatory offline preparation (unreliable venue Wi-Fi)**
Venue Wi-Fi is unreliable, so you **must** complete both steps before arriving at Northcoast PyData:
1. Install Python 3.11+, `duckdb==1.1.3`, `polars==1.12.0`, and JupyterLab, and confirm JupyterLab launches locally.
2. Download the **1.2 GB synthetic Parquet dataset** (`[dataset download URL]`) and workshop notebooks (`[workshop repository URL]`) to your laptop so every lab runs offline.

*(Note: The 12 GB synthetic clickstream Parquet file used in the presenters' M2 MacBook Pro benchmark is not required on attendee laptops; all live exercises use the 1.2 GB synthetic Parquet dataset.)*

---

## 4. Timed 180-Minute Agenda

*Total: 180 minutes (165 minutes active instruction and lab time + 15-minute mandatory break at the 90-minute mark).*

- **0–10 min (10 min) — Welcome, Offline Setup Check & Benchmark Framing**
  Confirm every attendee can launch JupyterLab and read the pre-downloaded 1.2 GB synthetic Parquet dataset locally without Wi-Fi. Frame the 5–40 GB single-machine ETL problem using the verified benchmark on a 2023 M2 MacBook Pro (16 GB RAM): aggregating the 12 GB synthetic clickstream Parquet file crashed pandas with out-of-memory errors, finished in 8.4 seconds in DuckDB, and finished in 11.2 seconds in Polars.
  *Checkpoint:* Starter notebook opens locally and confirms access to the 1.2 GB file.

- **10–25 min (15 min) — Briefing: Why Single-Machine pandas ETL Hits Memory Limits**
  Walk through why single-machine pandas workflows hit memory ceilings on 5–40 GB local datasets, outline how DuckDB and Polars process local Parquet queries differently, and introduce the read-only pandas ETL reference script (`GROUP BY`, `JOIN`, and filtering logic) used in Labs 1 and 2. Note that the 12 GB synthetic benchmark reflects one laptop and workload rather than a universal guarantee.

- **25–60 min (35 min) — Lab 1: Rewriting the ETL Pipeline in DuckDB SQL**
  Attendees rewrite the reference ETL script's `GROUP BY` and `JOIN` transformations using `duckdb==1.1.3` over the local 1.2 GB synthetic Parquet dataset, wrapping execution in basic Python functions and timing the run. Includes roughly 5 minutes of floor troubleshooting across the 35-seat room.
  *Checkpoint:* Working DuckDB notebook producing aggregated output locally with a recorded runtime.

- **60–75 min (15 min) — Lab 1 Debrief & SQL Migration Pitfalls**
  Compare attendee runtimes, verify output checks, and walk through common mistakes when porting pandas scripts to DuckDB SQL (unnecessary in-memory materialization, pulling unneeded columns, and join-key issues).

- **75–90 min (15 min) — Briefing: Translating SQL ETL Steps into Polars**
  Map the same `GROUP BY`, `JOIN`, and filtering pipeline from DuckDB SQL into `polars==1.12.0` expressions inside basic Python functions, previewing Lab 2 before the break.

- **90–105 min (15 min) — Mandatory Break**
  15-minute midpoint break at the 90-minute mark. Presenters remain available briefly for attendees finishing Lab 1 setup or output checks.

- **105–140 min (35 min) — Lab 2: Rewriting the Same ETL Pipeline in Polars**
  Attendees rebuild the same `GROUP BY` and `JOIN` pipeline in `polars==1.12.0` against the local 1.2 GB synthetic Parquet dataset, structured as clean Python functions, and record their local runtime. Includes roughly 5 minutes of floor troubleshooting across the 35-seat room.
  *Checkpoint:* Working Polars notebook whose output matches the Lab 1 DuckDB results.

- **140–160 min (20 min) — Lab 3: Side-by-Side Comparison & Migration Pick**
  Attendees compare their own DuckDB and Polars implementations on the 1.2 GB dataset across runtime, readability, and fit with existing Python and SQL workflows, then map one slow single-machine script they want to revisit later to DuckDB, Polars, or neither.
  *Checkpoint:* Completed side-by-side comparison table and one documented tool choice.

- **160–170 min (10 min) — Briefing: Trade-offs & When Not to Rewrite**
  Summarize where DuckDB fits cleanly (SQL-heavy workflows and query templates), where Polars fits cleanly (Python-first pipelines), and when re-benchmarking on non-synthetic workloads or leaving a working pandas script alone is the better call.

- **170–180 min (10 min) — Wrap-Up, Q&A & Finish Cushion**
  Open Q&A on moving 5–40 GB local ETL workloads off slow pandas scripts, final recap, and a 3-minute cushion before the 180-minute cutoff.

---

## 5. Co-Presenter Bios

**Devon Castellano** is a Staff Data Engineer at BrambleHealth with 6 years of Python and SQL experience.

**Hannah Lindholm** is an Analytics Engineer at BrambleHealth and maintains internal query templates.

---

### Pre-Submit Verification Checklist
- Replace `[dataset download URL]` and `[workshop repository URL]` in Section 3 with confirmed links before submitting (and verify both allow direct pre-event download).
- Confirm the Attendee Description word count directly in the Northcoast PyData form box (manually counted as ~158 whitespace-separated words; ~167 if hyphenated terms are split).
- Confirm whether `pandas` stays strictly a **read-only reference script / presenter-run benchmark** during the labs; if attendees will execute pandas locally, add `pandas` (with a pinned version) to Section 3.
- Add optional attendee hardware/RAM guidance, an offline fallback plan (if any) for attendees who arrive without the 1.2 GB file, and confirmed version pins for JupyterLab if Northcoast PyData asks for them.
- Optional for Section 5: add pronouns (if Devon and Hannah wish to list them), speaker profile links, or one sentence of additional relevant context (such as Hannah's years of experience or specific Python/SQL workflows maintained) if desired and verified.
- Confirm who leads each briefing/lab block and whether Devon and Hannah want a single final title selected rather than submitting options.
