## 1. Workshop Title

**Outgrowing pandas on One Machine: Migrating 5–40 GB Local ETL to DuckDB and Polars**

*Alternate options:*
- *When pandas Runs Out of Memory: Porting 5–40 GB Local ETL to DuckDB and Polars*
- *Local ETL on 5–40 GB Datasets: Moving from pandas to DuckDB and Polars*

---

## 2. Attendee Description

*Manual word count (outside paste-ready text): approximately 149 words (within the 120–180 word limit; exact count should be confirmed in the CFP form box).*

> Slow single-machine pandas ETL scripts hit limits on 5–40 GB local datasets. In a benchmark on a 2023 M2 MacBook Pro (16 GB RAM), aggregating a 12 GB synthetic clickstream Parquet file crashed pandas with out-of-memory errors, finished in 8.4 seconds in DuckDB, and finished in 11.2 seconds in Polars.
>
> In this 180-minute hands-on workshop (capped at 35 attendees, with a 15-minute midpoint break), you will work locally in JupyterLab on a pre-downloaded 1.2 GB synthetic Parquet dataset. No cloud account or GPU is needed. You will leave able to:
>
> - Diagnose where pandas ETL hits memory limits on local Parquet workloads.
> - Rewrite `GROUP BY`, `JOIN`, and aggregation steps in DuckDB and Polars.
> - Compare DuckDB and Polars syntax, runtimes, and trade-offs on identical tasks.
> - Choose between DuckDB, Polars, and pandas for 5–40 GB local jobs.
>
> Designed for practitioners comfortable writing basic Python functions and SQL `GROUP BY` and `JOIN` queries.

---

## 3. Prerequisites & Pre-Workshop Setup Note

**Skill prerequisites**
- Comfort writing basic Python functions.
- Comfort writing SQL `GROUP BY` and `JOIN` queries.

**Required local environment (pre-installed before arrival)**
- Python 3.11+
- `duckdb==1.1.3`
- `polars==1.12.0`
- JupyterLab
- No cloud account or GPU needed.

**Offline / Pre-Workshop Setup (Required)**
Venue Wi-Fi is unreliable, so this workshop runs entirely offline once you arrive. **Before the session**, please:
1. Install Python 3.11+, `duckdb==1.1.3`, `polars==1.12.0`, and JupyterLab.
2. Download the **1.2 GB synthetic Parquet dataset** from `[dataset download URL]`.
3. Download the workshop materials from `[workshop repository URL]` and verify that JupyterLab launches and imports `duckdb` and `polars` without an internet connection.
4. Keep the 1.2 GB dataset on local disk at the path noted in the setup instructions.

*Attendance is capped at 35 attendees so both presenters can circulate for hands-on troubleshooting.*

---

## 4. Timed 180-Minute Agenda

*Total: 180 minutes — 165 minutes of active instruction and lab time, plus a mandatory 15-minute break at the 90-minute mark.*

| Time | Duration | Type | Block & Activity | Checkpoint |
|---|---|---|---|---|
| 0–15 min | 15 min | Active | **Welcome, Offline Setup Check & Benchmark Framing:** Verify attendees can launch JupyterLab offline, load `duckdb==1.1.3` and `polars==1.12.0`, and locate the 1.2 GB synthetic Parquet file. Frame the 5–40 GB single-machine ETL problem using the verified 12 GB synthetic clickstream benchmark (2023 M2 MacBook Pro, 16 GB RAM: pandas OOM crash, DuckDB 8.4s, Polars 11.2s) and explain how the 1.2 GB workshop file mirrors that workflow locally. | Local environment and 1.2 GB Parquet file confirmed readable. |
| 15–30 min | 15 min | Active | **Briefing — Reading the Baseline pandas ETL Script:** Walk through a slow single-machine pandas ETL workflow (filters, `JOIN`, `GROUP BY` aggregations) and identify which operations create memory pressure. Preview how DuckDB and Polars approach local Parquet workloads differently. | Attendees can pinpoint the memory-heavy steps in the baseline script. |
| 30–60 min | 30 min | Active | **Lab 1 — Rewriting the ETL Pipeline in DuckDB:** Port the baseline filters, `JOIN`, and `GROUP BY` aggregation steps to DuckDB (`1.1.3`) SQL queries over the 1.2 GB synthetic Parquet dataset inside JupyterLab. Record local runtime and check aggregated output. | Working DuckDB notebook with validated output and local timing. |
| 60–70 min | 10 min | Active | **Lab 1 Sync & Troubleshooting:** Walk through the reference DuckDB solution, compare output values, and resolve file-path or SQL errors across the 35-person room so everyone enters the next block aligned. | Room synced on the DuckDB checkpoint notebook. |
| 70–90 min | 20 min | Active | **Briefing — Polars Expressions & Lab 2 Prep:** Map the same Python/SQL `GROUP BY` and `JOIN` logic into Polars (`1.12.0`) expressions. Open the Lab 2 skeleton notebook and review verification checks before breaking. | Lab 2 notebook open with input path verified. |
| **90–105 min** | **15 min** | **Break** | **Mandatory Break (at the 90-minute mark):** 15-minute reset for attendees. Presenters remain available briefly for anyone catching up on setup or Lab 1. | Ready to start Lab 2 promptly at 105 min. |
| 105–140 min | 35 min | Active | **Lab 2 — Rewriting the Same Pipeline in Polars (with brief post-break sync):** Implement the identical filter, `JOIN`, and `GROUP BY` aggregation pipeline in Polars (`1.12.0`) against the 1.2 GB synthetic Parquet dataset. Verify parity against the Lab 1 DuckDB output and record local runtime. | Working Polars notebook matching DuckDB output, with local timing. |
| 140–155 min | 15 min | Active | **Side-by-Side Comparison & Tool Selection:** Compare Lab 1 and Lab 2 across SQL vs. Python-expression ergonomics, readability, and observed local runtimes. Revisit the 12 GB benchmark (8.4s vs. 11.2s vs. pandas OOM) as one hardware-specific data point—not a universal winner—and outline when to choose DuckDB, Polars, or pandas, plus where single-machine approaches still fall short. | Completed comparison checklist for 5–40 GB local jobs. |
| 155–170 min | 15 min | Active | **Lab 3 (Mini-Challenge) — Extending & Debugging a Step:** Add one follow-up `JOIN` or aggregation tweak in either DuckDB or Polars, check parity against the opposite engine, and diagnose a deliberately slow or broken query pattern. | Updated notebook passing the parity check. |
| 170–180 min | 10 min | Active | **Wrap-Up, Q&A & Troubleshooting Buffer:** Close with open Q&A on migrating existing pandas scripts, finish one-on-one help for any stuck laptops, and confirm where attendees can grab reference solutions for offline review. | Clean finish at 180 minutes. |

*Subtotal verification:* Active blocks = `15 + 15 + 30 + 10 + 20 + 35 + 15 + 15 + 10 = 165 min`. Break = `15 min` (`90–105 min`). Total = `180 min`.

---

## 5. Co-Presenter Bios

- **Devon Castellano** is a Staff Data Engineer at BrambleHealth with six years of Python and SQL experience.
- **Hannah Lindholm** is an Analytics Engineer at BrambleHealth who maintains internal query templates.

---

### Pre-Submit Verification Checklist

- **Replace setup placeholders:** Add the actual `[dataset download URL]` (plus a checksum if you want attendees to verify the 1.2 GB download) and `[workshop repository URL]` containing the baseline script, skeleton notebooks, and reference checkpoints.
- **Confirm whether `pandas` belongs in Prerequisites:** The verified setup list specifies Python 3.11+, `duckdb==1.1.3`, `polars==1.12.0`, and JupyterLab—not `pandas`. Above, the pandas baseline is scoped as a presenter walkthrough; if attendees will execute the pandas script locally, add a pinned `pandas` version to Section 3.
- **Confirm offline fallback & laptop specs:** Decide whether to bring local USB drives / a local hotspot backup for attendees who arrive without the 1.2 GB file, and confirm whether Northcoast PyData wants a recommended free disk space or RAM note for the 1.2 GB lab.
- **Confirm package versions on the benchmark:** If reviewers ask, confirm which `pandas`, `duckdb`, and `polars` versions produced the 12 GB synthetic clickstream benchmark on the 2023 M2 MacBook Pro (16 GB RAM).
- **Double-check attendee description word count:** Paste Section 2 into the Northcoast PyData form box to confirm the form's counter stays within 120–180 words (especially around hyphenated terms and decimal numbers).
- **Co-presenter details & approvals:** Confirm spelling, titles, optional pronouns or links, BrambleHealth approval for mentioning the employer name, and which presenter leads each agenda block.
