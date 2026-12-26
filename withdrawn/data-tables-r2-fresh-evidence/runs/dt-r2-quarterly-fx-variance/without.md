**Don't add up the Local Revenue column.** A sum of dollars, euros, yen and pounds isn't an amount in any currency, and the yen figure will swamp the rest. You can still give the CFO a totals row: total the USD columns and mark the Local Revenue cell "n/m" (not meaningful).

### Layout (illustrative figures and FX rates only)

| Subsidiary | Local Revenue (millions) | Consolidated Revenue (USD M) | Budget Variance (USD M) | Budget Variance (%) | Warranty Reserve Spend (USD M) |
|:--|--:|--:|--:|--:|--:|
| United States | USD 42.0 | 42.0 | +2.0 | +5.0% | 0.6 |
| Germany | EUR 20.0 | 22.0 | (1.5) | (6.4%) | 0.3 |
| Japan | JPY 2,250 | 15.0 | +0.4 | +2.7% | $0 |
| United Kingdom¹ | GBP 4.0 | 5.0 | n/m | n/m | NR |
| **Total** | **n/m** | **84.0** | **+0.9²** | **+1.2%²** | **0.9³** |

¹ Acquired [date]; results included from that date. No pre-acquisition budget.
² Excludes United Kingdom (comparable revenue of 79.0 against budget of 78.1).
³ Partial total: excludes United Kingdom, not yet reported.
NR = not reported. n/m = not meaningful. FX: [average rates, period, source].

### Formatting rules
- **Currencies:** Use ISO codes (USD, EUR, JPY, GBP) rather than symbols, since ¥ can also mean Chinese yuan. Right-align the numbers and keep the USD columns to one decimal.
- **Negative variances:** Use parentheses for negatives and "+" for positives. Red can reinforce this but shouldn't be the only signal, because of black-and-white printing and color-blind readers. State that parentheses mean below budget.
- **Zero vs. missing:** Show Japan as "$0" and the UK as "NR". Avoid blanks, dashes and "N/A" for either, as readers can take them to mean zero or not applicable.
- **Total %:** Calculate it from the total dollars, not by averaging the country percentages.

### Check before publishing
- **UK budget:** I assumed there isn't one. If the UK was added to the budget, show its variance and drop footnote 2.
- **FX effect:** Confirm whether the budget used the same rates. If not, part of each variance is currency movement, so footnote it or add a constant-currency column.
- **Exports:** If the portal offers Excel or CSV downloads, make sure "NR" isn't converted to 0. Spreadsheet `SUM` will skip the text, so keep the "partial total" footnote in the export.
- **Investor release:** Have Legal or IR confirm the status label (e.g. "unaudited, preliminary") and whether the portal version can go out with UK warranty data still missing.
