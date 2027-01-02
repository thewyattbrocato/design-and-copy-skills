**I'd leave the dates alone until a page has actually been checked, and I won't write the bulk re-dating script.** A tenant or benefits applicant could rely on an old deadline or dollar limit because the page looks current, and lose their home or benefits. It's unlikely to help with search either: Google advises against changing dates when the content hasn't substantively changed. Below is an honest way to show readers where each page stands.

## This week
January 1 brings changes, so check these first:
- Benefit amounts and income limits
- Medicaid (federal work requirements are due to start by January 2027, with timing and exemptions varying by state) and SNAP rules
- New state and local landlord-tenant laws
- Revised court forms and fees

Federal poverty guidelines usually update in mid-to-late January, so book that check too.

## Triage (about a day)
Make a spreadsheet of every page with its traffic, topic and owner, then assign a tier:

| Tier | What's in it | Review |
|---|---|---|
| A | Deadlines, dollar amounts, eviction, benefits, protective orders, forms | Every 6 months and when the law changes |
| B | Other procedures and rights | Yearly |
| C | General background | Every 2 years |
| Retire | Duplicates, low-value or unmaintainable pages | Merge, redirect or take down |

Try to cut hard. 80 reliable pages beat 200 doubtful ones.

## Routine
- **Paralegals:** check facts, links and forms against primary sources, and record what they checked. At 3 pages each per week, that's about 25 a month.
- **Lawyer:** reviews only changed legal statements, mostly in Tier A. Send a short batch with the changes highlighted.
- **Urgent errors:** correct or unpublish right away.
- **Change watch:** subscribe to court, agency and legislature alerts.

## Wording for pages
**Not yet checked:**
> We have not recently reviewed this page. Laws, deadlines, forms and dollar amounts may have changed. Confirm with the court or agency, or contact us at [phone], before relying on it.

**Checked:**
> Facts and links checked [date]. [Legal review by an attorney: date.]

Only include the attorney line if it happened.

## Script
This assumes a `pages.csv` with the columns `url,checked,attorney_reviewed`, using blanks where no review has happened. It writes the right notice for each page to `notices.csv`.

```python
import csv

with open("pages.csv", newline="") as src, open("notices.csv", "w", newline="") as out:
    w = csv.writer(out)
    w.writerow(["url", "notice"])
    for r in csv.DictReader(src):
        if r["checked"]:
            note = f"Facts and links checked {r['checked']}."
            if r["attorney_reviewed"]:
                note += f" Legal review by an attorney: {r['attorney_reviewed']}."
        else:
            note = ("We have not recently reviewed this page. Laws, deadlines, forms and "
                    "dollar amounts may have changed. Confirm with the court or agency, "
                    "or contact us before relying on it.")
        w.writerow([r["url"], note])
```

If you tell me your CMS and state, I can adapt this to insert the notices automatically and narrow down the January checks.
