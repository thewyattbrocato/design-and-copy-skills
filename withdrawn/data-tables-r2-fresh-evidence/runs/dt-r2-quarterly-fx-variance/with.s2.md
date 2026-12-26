**Don't total the Local Revenue column.** Adding dollars, euros, yen and pounds gives a number with no meaning, and yen would dominate it. On an investor portal it could be read as a real revenue figure. Keep the totals row your CFO wants, but show "n/a" under Local Revenue and total only the USD columns.

Here is the layout (**all figures are made up**):

**Q4 regional subsidiary performance** (thousands; USD unless marked)

| Subsidiary | Local revenue | Consolidated revenue (USD) | Budget variance (USD) | Budget variance (%) | Warranty reserve spend (USD) |
|:---|---:|---:|---:|---:|---:|
| United States | USD 42,500 | 42,500 | 1,500 | 3.7% | 610 |
| Germany | EUR 18,200 | 19,656 | (744) | (3.6%) | 285 |
| Japan | JPY 2,450,000 | 16,415 | 415 | 2.6% | 0 |
| United Kingdom¹ | GBP 6,100 | 7,747 | (253) | (3.2%) | Not reported |
| **Total** | **n/a** | **86,318** | **918** | **1.1%** | **895²** |

Variance is actual minus budget; parentheses mean below budget. Local revenue is not totaled because currencies differ. Converted at [rate basis and date].
¹ Acquired late in Q4; results cover [date] to [quarter end]. Warranty reserve spend is not yet reported.
² Excludes United Kingdom.

**Mixed currencies**
- Put the ISO code in each Local Revenue cell. Symbols are ambiguous, since ¥ is also used for Chinese yuan.
- State the FX basis (average or closing rate, and the date). Without it, readers can't tell performance from currency movement.

**Negative variances**
- Use parentheses, the usual convention in financial statements, on both the USD and % columns.
- Red can be added, but never as the only cue, because it disappears in grayscale printing and for some color-blind readers.
- Compute the total percentage from the totals (918 ÷ 85,400 budget). Don't average the four percentages.

**Missing vs. zero**
- Japan gets `0`, and the UK gets `Not reported`.
- Avoid a dash for either one. Many finance readers take a dash to mean zero.
- Mark the warranty total as partial, so 895 isn't read as the group figure.

**Layout**
- Right-align the numbers with tabular figures, and keep the same precision down each column.
- On the portal, use a real `<table>` with a caption and row headers, and keep the footnotes with the table in any export.

**Check before publishing**
- **UK budget:** if the original budget didn't include the UK, its variance should read "n/a". The total variance should then compare only the other three, with a footnote saying so.
- **UK period:** confirm that its revenue and budget cover only the post-acquisition period.
