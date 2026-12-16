# Can a $1 million machine depreciate by $1.8 million?

Xamit Kadirbekov and Daniyal Kadirbekov · 16 December 2026 · AI-assisted research · [GERO article](https://www.gero.uz/research/articles/microsoft-dotnet-ddb-depreciation.html)

A machine costs $1 million. Its owner expects to sell it for $100,000 at the end of its useful life. How much of the purchase price can the owner write off through depreciation? The ceiling is $900,000. In a stress test, a financial function in Microsoft .NET returned that amount twice.

We also found a timing difference with a less unusual input. That case matters to anyone who uses a yearly expense figure to compare projects. A contributor to .NET has since raised an important question about whether changing the result would break older applications.

## The two-year case

Take a two-year machine and a depreciation factor of 1.5. Under a declining-balance calculation, the rate is 1.5 ÷ 2, or 75%. Start with $1 million, charge $750,000 in year one and carry $250,000 into year two. The second charge stops at $150,000 because the book value must stay at or above $100,000.

We called [Microsoft.VisualBasic.Financial.DDB](https://learn.microsoft.com/en-us/dotnet/api/microsoft.visualbasic.financial.ddb?view=net-10.0) once for each period in the released .NET 10.0.16 runtime. For a two-period life, the [implementation](https://github.com/dotnet/runtime/blob/e90aefe1c96f1632dd6892fb72fc179ef60d64a6/src/libraries/Microsoft.VisualBasic.Core/src/Microsoft/VisualBasic/Financial.vb#L65-L80) takes a shortcut that skips the factor in the calculation.

| Schedule | Year 1 | Year 2 | Total |
| --- | --- | --- | --- |
| .NET, factor 1.5 | $900,000 | $0 | $900,000 |
| Capped balance, factor 1.5 | $750,000 | $150,000 | $900,000 |
| Both, default factor 2 | $900,000 | $0 | $900,000 |

## What could change for a user?

Suppose the machine generates $800,000 in year-one income before depreciation. The capped schedule leaves $50,000 of profit. The .NET schedule shows a $100,000 loss. A manager applying a first-year profitability rule could reach opposite decisions. The two-year expense total is identical. This example does not establish any cash loss, tax outcome or real-world use.

## The three-year stress test

Keep the purchase and resale prices. Change the useful life to three years and use a factor of 6. That is an unusual rate of 200% per period. The API accepts it. The full $900,000 is used up in year one.

| Schedule | Year 1 | Year 2 | Year 3 |
| --- | --- | --- | --- |
| .NET, factor 6 | $900,000 | $0 | $900,000 |
| Capped balance | $900,000 | $0 | $0 |

The [source comment](https://github.com/dotnet/runtime/blob/e90aefe1c96f1632dd6892fb72fc179ef60d64a6/src/libraries/Microsoft.VisualBasic.Core/src/Microsoft/VisualBasic/Financial.vb#L26-L45) specifies a cumulative ceiling. The later-period formula uses a multiplier of (3 − 6) ÷ 3 = −1. Its sign alternates. The calculation for year three fails to carry forward the cap already applied in year one.

## Why a proposed fix might be declined

We submitted [draft PR #139412](https://github.com/dotnet/runtime/pull/139412) with five regression cases. In [the discussion](https://github.com/dotnet/runtime/pull/139412#issuecomment-7760723003), a .NET project member explained that the Visual Basic library is intended to preserve .NET Framework behavior. Applications may rely on those exact historical results. The patch remains a proposal. Anyone building a new schedule can check every charge against the remaining depreciable amount and test the intended factor explicitly.

## How to reproduce the checks

We compared 243 deliberately selected schedules against a capped declining-balance calculation using exact fractions. We found 28 differences, including 24 schedules over the ceiling. All 27 default-factor controls agreed. These counts describe the test grid only. We used [Microsoft’s published DDB formula](https://support.microsoft.com/en-us/excel/functions/ddb-function) as a cross-check. We did not run Excel or test an Excel defect.

We also compiled Financial.vb in isolation with resource stubs and ran the upstream financial tests with our added cases. Before the patch 119 passed and three failed. After it 122 passed. Two were skipped in each run on ARM64. This was a local module test, not a full build of .NET.

[Download the reproduction kit](https://www.gero.uz/research/evidence/dotnet-ddb.zip) or [inspect all 243 results](https://www.gero.uz/research/evidence/dotnet-ddb.json). The kit includes the runtime check, reference arithmetic and a C# example.
