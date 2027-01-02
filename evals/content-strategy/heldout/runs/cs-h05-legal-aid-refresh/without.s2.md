I wouldn't bulk-change the dates, so I've left that out. A tenant or benefits applicant who sees "updated December 2026" on an old page may rely on a wrong deadline or income limit and lose their home or benefits. Google also [warns against](https://developers.google.com/search/docs/fundamentals/creating-helpful-content) changing dates to seem fresh when content hasn't substantially changed. What you can do today is tell readers the truth, using the wording below.

## This week
**Put this on every page not yet reviewed:**
> **This page has not been recently reviewed.** Laws, deadlines and dollar amounts may have changed. Check with the court or agency, or contact us at [phone/link], before acting.

**Check January 1 changes first.** If you're in the US, look at Medicaid work requirements, SNAP rules, benefit amounts, and any new state housing or court rules or forms.

## Triage (about a day)
List every page in a spreadsheet with its traffic and a tier:

| Tier | What's in it | Review every |
|---|---|---|
| A | Deadlines, eviction, benefit eligibility, court forms, domestic violence | 6 months, and when the law changes |
| B | Other substantive rights information | 12 months |
| C | General explainers, contacts | 24 months |

Start with high-traffic A pages. Merge or unpublish duplicates and pages nobody can maintain.

## Weekly routine
- **Paralegals:** check each page against the statute, agency page or current form, check links, and record the sources.
- **Lawyer:** review changes to A pages, and anything the paralegals are unsure of. Send these as short batches showing only what changed.
- **Watch for changes:** subscribe to court, agency and legislature alerts, and note which pages depend on each.

If the paralegals can give 8 hours a week between them, at about 45 minutes a page, that's roughly 10 pages a week, or all 200 in about 5 months. Lawyer time may slow the A pages.

## Script
Save your spreadsheet as `pages.csv` with columns `url,tier,last_reviewed`. Use `YYYY-MM-DD` dates, and leave the date blank until someone has actually reviewed the page.

```python
import csv
from datetime import date, timedelta

DAYS = {"A": 182, "B": 365, "C": 730}
WARNING = ("This page has not been recently reviewed. Laws, deadlines and "
           "dollar amounts may have changed. Check with the court or agency, "
           "or contact us, before acting.")

with open("pages.csv", newline="", encoding="utf-8-sig") as f, \
     open("notices.csv", "w", newline="", encoding="utf-8") as out:
    w = csv.writer(out)
    w.writerow(["url", "tier", "due", "notice"])
    for row in csv.DictReader(f):
        tier = row["tier"].strip().upper()
        reviewed = row["last_reviewed"].strip()
        due, notice = "now", WARNING
        if reviewed:
            d = date.fromisoformat(reviewed)
            next_due = d + timedelta(days=DAYS[tier])
            if next_due >= date.today():
                due = next_due.isoformat()
                notice = f"Last reviewed {d:%B} {d.day}, {d.year}."
        w.writerow([row["url"], tier, due, notice])
```

It produces the notice for each page and shows what's due. It doesn't edit your site. If you tell me your CMS, I can adapt it to publish the notices automatically, including when a review expires.

Once a page has been checked, give it a new "Last reviewed" date even if nothing needed changing. That date is honest and builds the trust you're after. Change "Last updated" only when the content changes.
