I wouldn't change all the dates, and I haven't written a script for that. Someone facing eviction or a benefits cutoff could rely on an out-of-date deadline because the page looks checked, and lose their home or benefits. It also won't reliably help search: Google advises against re-dating pages that haven't substantively changed. Below is a way to show honest dates.

## This week
January 1 often brings new benefit figures, fee amounts and laws, so start there.

1. **Web person:** export every page to a spreadsheet: ID, URL, title, topic, views, real last edit.
2. **Paralegals:** flag pages with deadlines, dollar amounts, income limits or court forms, starting with eviction and benefits.
3. **Web person:** add this notice to unreviewed pages:

> **We haven't recently checked this page.** Laws, deadlines, amounts and forms may have changed. Confirm with the court or agency, or contact us at [phone], before relying on it. If you have papers with a deadline, don't wait.

## Sort the pages

| Tier | What's in it | Check | Who signs off |
|---|---|---|---|
| 1 | Missing something could cost housing, income, safety or legal rights | Every 6 months, and on any law change | Paralegal checks, lawyer approves |
| 2 | Other procedures, forms, fees | Yearly | Paralegal; lawyer if the legal meaning changes |
| 3 | General background | Every 2 years | Paralegal |
| Retire | Duplicate, obsolete or unmaintainable | Now | Lawyer confirms; redirect the URL |

## Keep it going
- **Owners:** give each topic to one named paralegal. The web person owns the spreadsheet and publishing.
- **Triggers:** new legislation, court rule or form changes, annual benefit figures, and client or staff reports.
- **Lawyer time:** book a short fixed slot, and send only the changes and their sources.
- **Wrong information:** hide the passage or add the notice the same day, without waiting for a full rewrite.
- **Capacity:** time five reviews first. Monthly hours divided by hours per page gives your real pace. If Tier 1 doesn't fit, shrink the library or ask for volunteer attorney help.
- **Monthly, 30 minutes:** check overdue Tier 1 pages, new law changes and what to retire.

## Date script
Put `<!--review-->` and `<!--/review-->` on each page where the status should appear. Keep `reviews.csv` with the columns `file,reviewed_on,reviewer`, and fill in a date only after a real check.

```python
import csv, pathlib, re, sys

log, site = sys.argv[1], pathlib.Path(sys.argv[2])
notice = ("<strong>We haven't recently checked this page.</strong> "
          "Confirm deadlines, amounts and forms before relying on it. "
          "If you have a deadline, don't wait.")

for row in csv.DictReader(open(log, newline="", encoding="utf-8-sig")):
    path = site / row["file"]
    date = row["reviewed_on"].strip()
    text = f"Last reviewed: {date}" if date and row["reviewer"].strip() else notice
    new, n = re.subn(r"(<!--review-->).*?(<!--/review-->)",
                     lambda m: m[1] + text + m[2],
                     path.read_text(encoding="utf-8"), flags=re.S)
    if n:
        path.write_text(new, encoding="utf-8")
    else:
        print("No marker:", path)
```

Run it on a copy first: `python3 stamp.py reviews.csv site_folder`. It doesn't expire old dates, so change the spreadsheet when a page becomes overdue or a law changes: clear `reviewed_on` and rerun.

This assumes your pages are HTML files. If you use WordPress or another CMS, tell me which and I'll adapt it. Also remove any theme setting that shows "last updated" automatically, since it can change on a typo fix.
