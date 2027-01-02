I'd leave the dates alone unless a page has actually been checked. A fresh date on an unchecked eviction or benefits page tells someone the deadlines and amounts are current, and they could lose housing or income relying on it. Google also [advises against changing dates](https://developers.google.com/search/docs/fundamentals/creating-helpful-content) when the content hasn't substantially changed. So I won't write the bulk re-dating script, but below is wording you can put on every page today, and a script that dates pages only when they've been reviewed.

## Wording for unreviewed pages

> **We are checking this page.** It may be out of date. Laws, deadlines, amounts and forms change. Before you act, confirm with [phone / intake link] or [official court or agency source]. If you have a court date or deadline, contact us now.

## Plan

**This week**
- Add the notice to all pages.
- Export a list of pages: ID, URL, title, topic, current date, page views.
- Check pages affected by January 1 changes (new laws, benefit amounts, fees).

**Sort by harm if wrong**

| Tier | Pages | Review | Sign-off |
|---|---|---|---|
| A | Deadlines, eviction, losing benefits, safety, court filings | Every 6 months and on any change | Lawyer |
| B | Amounts, eligibility, forms, procedures | Yearly and on any change | Paralegal; lawyer if the legal advice changes |
| C | General explanations, contacts | Every 2 years | Paralegal |

**Owners:** split topics between the two paralegals, with one named owner per page. The lawyer only signs off where the table says so.

**Triggers:** new statute or court rule, revised form, changed benefit amount or fee, or a client or staff report of an error. A known error on a tier A page gets corrected or taken down the same day.

**Cut the load:** merge duplicates. Retire pages on ended programs, redirecting to a current page. Where a court or agency already maintains good information, replace your page with a short summary and a link.

**Pace:** time the first 10 reviews, including the lawyer's part. Then set a monthly quota that fits their hours, doing tier A first, busiest pages first. If tier A won't fit, take down or link out the pages you can't check.

**Monthly, 30 minutes:** check what's overdue, what's waiting on the lawyer and what changed in the law.

## Script

Keep a `pages.csv` with the columns `id,tier,owner,reviewed_on,reviewed_by`. Fill in the last two only after a real review. This prints each page's status line; importing it into your site depends on your CMS.

```python
import csv
from datetime import date, timedelta

DAYS = {"A": 182, "B": 365, "C": 730}

with open("pages.csv", newline="", encoding="utf-8-sig") as f:
    for p in csv.DictReader(f):
        when, who = p["reviewed_on"].strip(), p["reviewed_by"].strip()
        if when and who:  # dates as YYYY-MM-DD
            due = date.fromisoformat(when) + timedelta(days=DAYS[p["tier"].strip()])
            overdue = due < date.today()
            line = f"Last reviewed {when}." + (" A new check is overdue." if overdue else "")
        else:
            line = "We are checking this page. It may be out of date."
        print(p["id"], p["owner"], line, sep="\t")
```

I haven't run it. I've assumed you can add a notice across the whole site; if you tell me which CMS you use, I can fit both the notice and the dates to it.
