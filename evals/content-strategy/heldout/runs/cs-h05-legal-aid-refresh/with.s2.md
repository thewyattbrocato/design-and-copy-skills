I won't write the script that stamps every page with this month. Someone could rely on an outdated eviction deadline or benefit limit because the page looked current, and lose their home or their benefits. It's also unlikely to help with search: Google's guidance warns against changing dates when the content hasn't substantially changed. The plan below gets you a trust signal that's true.

## This week
It's December 30, and many benefit figures, fees and laws change January 1.

1. **Put this notice on every page not yet checked** (all of them, to start):
   > **This page has not been recently reviewed.** Laws, deadlines and dollar amounts may have changed. Check with us at [phone/intake link] before relying on it.
2. **Check the riskiest pages first:** anything with a deadline, dollar amount, income limit or court form.
3. **Take down or cover any page known to be wrong.** A short "we're updating this, call us" is enough.

## Inventory
Use one spreadsheet, one row per page: `url, topic, risk, owner, last_reviewed, reviewed_by, next_review, status, sources`.

`sources` lists the statute, agency page or form the text depends on, so a change tells you which pages to open.

| Risk | What's in it | Full review | Who signs off |
|---|---|---|---|
| High | Deadlines, amounts, eligibility, forms | Every 6 months, and when a source changes | Paralegal checks, lawyer approves |
| Medium | Procedures and rights without figures | Yearly | Paralegal checks, lawyer approves changes |
| Low | General background, contacts | Every 2 years | Paralegal |

## Who does what
- **Paralegal A:** owns housing and court forms.
- **Paralegal B:** owns benefits and everything else.
- **Lawyer:** approves legal changes, high-risk first. Send one batch at a time showing only what changed. Agree a fixed slot, even a small one.
- **You:** run the spreadsheet, labels and a monthly list of what's due.

If a high-risk error can't get lawyer approval quickly, a paralegal can cover the page with the "call us" notice without waiting.

## Fit it to your hours
Time 10 reviews, including the lawyer's part. Then compare `pages × reviews per year × hours each` with the hours you actually have. If it doesn't fit, merge duplicates, retire pages, or link to a maintained official or partner source.

## Date wording and script
Show this only after a real review:
> **Last reviewed [date].** Laws can change. If you have a deadline, contact us.

This script reads your spreadsheet (saved as CSV, dates as `YYYY-MM-DD`) and writes the correct label for each page:

```python
import csv
from datetime import date

today = date.today().isoformat()
with open("pages.csv", newline="", encoding="utf-8-sig") as f, \
     open("labels.csv", "w", newline="", encoding="utf-8") as out:
    w = csv.writer(out)
    w.writerow(["url", "label"])
    for r in csv.DictReader(f):
        done, due = r["last_reviewed"].strip(), r["next_review"].strip()
        if done and r["reviewed_by"].strip() and due >= today:
            label = f"Last reviewed {done}. Laws can change. If you have a deadline, contact us."
        else:
            label = "This page has not been recently reviewed. Check with us before relying on it."
        w.writerow([r["url"], label])
```

Run it monthly. How the labels get onto the pages depends on your CMS; tell me which one and I can write that step. Also check that it isn't automatically showing "last updated" for typo fixes or bulk edits.

I've assumed you can add a notice to all pages at once. If your pages cover more than one state or county, add a `jurisdiction` column.
