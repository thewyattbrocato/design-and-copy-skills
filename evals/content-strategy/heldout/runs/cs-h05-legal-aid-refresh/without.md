I'd leave out the bulk date change, and I won't write it. A tenant or benefits applicant who sees "updated December 2026" on an old page may rely on a wrong deadline or form and lose housing or benefits. It also isn't a good SEO move: Google's guidance specifically warns against changing dates to make unchanged content seem fresh. What can build trust is an honest review date, plus a clear notice on pages you haven't checked.

## Do first (early January)
New laws, court forms and benefit figures often change around January 1, and federal poverty guidelines usually follow later in January. So:

1. Put the "not reviewed" notice on every page. It comes off page by page.
2. List your pages with traffic figures.
3. Check the high-risk, high-traffic ones first: eviction, deadlines, benefit amounts, income limits, court forms.
4. If a page is badly wrong and can't be fixed soon, take it down and point to your intake line.

## Ongoing cycle

| Tier | What's in it | Review every | Who |
|---|---|---|---|
| A | Deadlines, dollar amounts, forms, eviction | 6 months | Paralegal, then lawyer |
| B | General process and rights | 12 months | Paralegal; lawyer if the substance changes |
| C | Background, low traffic | 24 months, or retire | Paralegal |

With a guess of 40 A, 80 B and 80 C pages, that's about 200 reviews a year, or 4 a week. At roughly an hour each, that's 2 hours per paralegal per week, plus about an hour for the lawyer. The first pass will take longer, so merging and retiring pages is worth it.

For each review, check the citations, amounts, forms, links and phone numbers, then record who checked it and when. Also review a page immediately when a law or form it covers changes.

## Wording
**Not yet reviewed:**
> We have not recently checked this page. Laws, deadlines and forms may have changed. Confirm before you act, or contact us at [phone].

**Reviewed:**
> Last reviewed [date]. This is general information, not legal advice about your situation.

Change "last updated" only when the content changes. If your site sends `dateModified` to search engines, it should match.

## Script: what's due
Make `pages.csv` with the columns `url,tier,monthly_views,last_reviewed`. Use dates like `2027-01-15`, and leave the date blank if the page hasn't been reviewed.

```python
import csv
from datetime import date, timedelta

DAYS = {"A": 182, "B": 365, "C": 730}

with open("pages.csv", newline="", encoding="utf-8-sig") as f:
    pages = list(csv.DictReader(f))

def is_due(p):
    last = p["last_reviewed"].strip()
    if not last:
        return True
    return date.today() - date.fromisoformat(last) >= timedelta(days=DAYS[p["tier"]])

due = sorted(filter(is_due, pages),
             key=lambda p: (p["tier"], -int(p["monthly_views"] or 0)))

for p in due[:4]:  # this week's batch
    print(p["tier"], p["url"], p["last_reviewed"] or "never")
print(len(due), "pages due in total")
```

If you tell me what the site runs on (WordPress, Drupal, static files), I can write the code that adds the right notice to each page based on its review date.
