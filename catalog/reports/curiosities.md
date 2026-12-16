# Curiosities

Xamit Kadirbekov and Daniyal Kadirbekov · 16 December 2026 · AI-assisted research · [GERO article](https://www.gero.uz/research/articles/curiosities.html)

A bank reports a holding worth almost seven times the company that issued the shares. One teachers’ retirement system appears to hold more Apple stock than its entire disclosed portfolio. Another corrects 3,002 entries with a single swap of columns.

We are opening Curiosities, a series about numbers in public records that deserve a second look. For this first installment, we checked three US Form 13F filings against prices, other managers’ holdings and amendments. The figures below describe public disclosures. None of the three checks establishes a loss to investors or pensioners.

## 01 · How Burford ranked above Microsoft and Amazon

In [Bank of Montreal’s March 2026 filing](https://www.sec.gov/Archives/edgar/data/927971/000092797126000078/MajorUS13FBMO20260331.xml), three rows for Burford Capital total 7,366,851 ordinary shares and $6,878,315,250. That put Burford fifth, ahead of Microsoft ($5.56 billion) and Amazon ($5.13 billion), when we grouped non-option share positions by security identifier.

The implied price was $933.685 a share. The [NYSE close](https://ca.finance.yahoo.com/quote/BUR/history/) was $4.52. As a second check, [Goldman Sachs](https://www.sec.gov/Archives/edgar/data/886982/000088698226000274/0000886982-26-000274-index.htm) reported $5,142,960 for 1,137,823 shares of the same security, also about $4.52 each.

| March 31, 2026 | Value |
| --- | --- |
| Bank of Montreal filing | $6,878,315,250 |
| Shares × $4.52 | $33,298,166.52 |
| Difference | $6,845,017,083.48 |

[Burford reported](https://www.sec.gov/Archives/edgar/data/1714174/000171417426000068/bur-20260331.htm) 219,069,315 shares outstanding. At $4.52, all of them together were worth about $990 million. Reprice only that 3.36% holding and it drops from fifth to 593rd. The ranking concerns positions reported by the bank. It tells us nothing about the market value of the bank itself.

The [September filing](https://www.sec.gov/Archives/edgar/data/927971/000092797126000111/MajorUS13FBMO20260930.xml) was much closer to the US closing price. Burford trades in more than one market. Neither the price source nor the cause of the March discrepancy is evident from the filing.

## 02 · New York teachers and a $3.6 billion Apple position

The [New York State Teachers’ Retirement System cover page](https://www.sec.gov/Archives/edgar/data/314969/000031496926000011/primary_doc.xml) and its [1,600 rows](https://www.sec.gov/Archives/edgar/data/314969/000031496926000011/r13fprod093026.xlsx.xml) agree on a September 2026 total of 52,889,873. Read in dollars, that is about $52.89 million. Yet the Apple row alone lists 10,836,904 shares.

The [California teachers’ filing](https://www.sec.gov/Archives/edgar/data/1081019/000108101926000023/13f_0926formatted.xml) implies $333.02 a share for Apple on the same date. That puts the New York holding at roughly $3.609 billion, about 68 times the literal dollar reading of its whole 13F table.

A unit change offers a plausible explanation. The [SEC switched from thousands to dollars in January 2023](https://www.sec.gov/rules-regulations/staff-guidance/frequently-asked-questions-about-form-13f). Multiply New York’s fields by 1,000 and the implied security prices agree with California’s within rounding for all 1,594 common September positions. These cover 99.41% of the New York table by value. The June comparison also matches across all 1,625 common securities.

That suggests a September table of about $52.89 billion. Form 13F covers a subset of investments. The fund’s total assets cannot be inferred from this table.

## 03 · California teachers and the two columns

The [initial June filing](https://www.sec.gov/Archives/edgar/data/1081019/000108101926000019/0001081019-26-000019-index.htm) of the California State Teachers’ Retirement System had a cover value of $108,615,536,242. The value column added up to just $782,014,439.

We matched each security to the [first amendment](https://www.sec.gov/Archives/edgar/data/1081019/000108101926000020/0001081019-26-000020-index.htm). On all 3,002 lines the old share count became the new dollar value and the old dollar value became the new share count. California had already corrected the transposition. The [November restatement](https://www.sec.gov/Archives/edgar/data/1081019/000108101926000022/0001081019-26-000022-index.htm) made further changes and reports 3,004 entries totaling $109,390,269,400. We used that restatement for our June cross-check.

## Three tests for anyone using the data

Divide the reported value by the share count and compare it with another filing for the same security and date. Check the unit before ranking managers or measuring concentration. Finally, compare the table sum to the cover total and look for amendments. In New York the cover and table agree, so a sum check alone would have missed the issue.

We checked the SEC submission lists for [Bank of Montreal](https://data.sec.gov/submissions/CIK0000927971.json), [New York](https://data.sec.gov/submissions/CIK0000314969.json) and [California](https://data.sec.gov/submissions/CIK0001081019.json) on December 16, 2026. We found no amendments for the March BMO or September New York examples by that check. We cannot infer intent or internal valuations from these records.

[Reproduce the bank calculation](https://github.com/kadyrbekovhamit-cyber/gero-numerical-observatory/tree/ea5ed1c577fed7bc6ff934031a72b0ee598d40eb/audits/2026-12-16-bmo-burford) · [Download the pension checks, original XML, links and CSV comparisons](https://www.gero.uz/research/evidence/teachers-13f.zip).
