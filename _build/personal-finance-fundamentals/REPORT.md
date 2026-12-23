# REPORT — personal-finance-fundamentals

Generated 2026-12-23 by an unattended run. Rule sources, decisions and the fact table are in NOTES.md.

## Summary

| Item | Result |
|---|---|
| Chapters / sections | 7 / 32 |
| Questions | 195 (163 single, 32 multiple) |
| Question kinds | 104 compute or trace, 34 spot-the-mistake, 47 concept, 10 scenario |
| Questions using a dated figure | 8, at most one per section, each with the figure in the prompt |
| Prose words (without code, tables, Sources) | 16,942 |
| Real ContentProcessor | 0 errors, 0 warnings; all 29 books compile |
| Math checks | 1,173 run, 0 failed; 0 numbers unaccounted for |
| Python snippets with shown output | 6 of 6 match exactly |
| Correct option strictly longest (single-answer) | 43 of 163 (26%); no section above 40% |
| Correct-answer positions | 0: 53, 1: 53, 2: 54, 3: 57, 4: 15 |

Delivered: `content/books/personal-finance-fundamentals/` (`book.yml`, 7 `chapter.yml`, 32 sections), one new row in
`README.md`, and this build folder. Nothing else in the repository was changed.

## Validation (validate.py)

```
stats: {'chapters': 7, 'sections': 32, 'questions': 195, 'type_single': 163, 'type_multiple': 32, 'single_longest': 43, 'longest_correct': 67, 'layer universal math': 27, 'prose_words': 16942, 'layer behavioral trade-off': 20, 'layer universal economics': 13, 'layer jurisdiction-specific rule': 10, 'layer empirical evidence': 4, 'kind_compute': 104, 'kind_mistake': 34, 'kind_concept': 47, 'dated': 8, 'kind_scenario': 10}
correct-answer positions (book): {0: 53, 1: 53, 2: 54, 3: 57, 4: 15}
0 error(s), 0 warning(s)
```

It checks every hard format rule, the position rule and 40% cap, option lengths, heading order, layer labels, word counts,
the size of the current-facts block, Markdig-sensitive characters, and the question mix. PyYAML and ruamel.yaml both
parse every file and agree.

## Real compiler

```
Processing book: personal-finance-fundamentals
  7 chapter(s), 32 subchapter(s), 195 question(s)
warnings: 0
errors: 0
Wrote book data: book-data (29 books)
Content processing complete.
compiled HTML: 32 sections, 195 questions, 41 tables, 0 problem(s)
```

The site's own ContentProcessor was built with .NET SDK 11.0.100, Markdig 1.8.0 and YamlDotNet 18.1.2 (see NOTES.md).
`check_html.py` then scanned the compiled HTML for accidental math, superscript or list markup. Three sections were also
rendered with the site's stylesheet and looked at.

## Math audit (check_math.py, run_snippets.py)

```
checks: 1173 run, 0 failed; 1064 distinct literals verified, 473 given (inputs and sourced facts), 0 uncovered; 32 source files
snippets: {'executed': 6, 'syntax_checked': 0} 0 failure(s)
```

Covered: savings rate, runway, net worth; simple and compound interest, APR/APY, annuities, exact doubling time against the
Rule of 72; Fisher real returns, TIPS and I bond arithmetic; amortization, extra principal, minimum payments, avalanche
against snowball; duration, CAGR, volatility drag, portfolio volatility; fee drag over 20 to 40 years; Traditional against
Roth, match, HSA, 529, deferral; deductibles and expected value; unrecoverable housing costs; money-weighted returns;
sequence traces; withdrawal rates; claiming-age break-even. The claim that avalanche never costs more interest than
snowball was also tested on 20,000 random debt sets without a counterexample.

Errors the audit caught and that were fixed: the safe-withdrawal example (two rates and the snippet output were wrong in
the first draft), several last-digit roundings, and superscript pairs in three explanations.

## Question audit

Every prompt and option was re-read after writing. `audit.py` confirms that each wrong option is named in its explanation
and that multiple-answer explanations separate correct from wrong. Options with absolute words were read one by one. Changes
made: an HSA eligibility statement that was too absolute, a refund question that ignored refundable credits, two prompts
that leaned on a neighboring question or a table, and one dated loan rate replaced by a neutral one.

## Per-section table

| s | File | Questions | Multiple | Dated | Correct strictly longest (single) |
|---|---|---|---|---|---|
| 1 | 01/01-net-worth-versus-cash-flow.md | 6 | 1 | 0 | 0 of 5 |
| 2 | 01/02-savings-rate-versus-investment-return.md | 6 | 1 | 0 | 1 of 5 |
| 3 | 01/03-fixed-costs-opportunity-cost-and-sunk-cost.md | 6 | 1 | 0 | 1 of 5 |
| 4 | 01/04-liquidity-and-emergency-runway.md | 6 | 1 | 1 | 2 of 5 |
| 5 | 01/05-budgeting-systems-and-lifestyle-creep.md | 6 | 1 | 0 | 1 of 5 |
| 6 | 02/01-simple-versus-compound-interest.md | 6 | 1 | 0 | 1 of 5 |
| 7 | 02/02-apr-apy-and-compounding-frequency.md | 6 | 1 | 0 | 2 of 5 |
| 8 | 02/03-future-value-present-value-and-annuities.md | 6 | 1 | 0 | 1 of 5 |
| 9 | 02/04-doubling-time-and-starting-early.md | 6 | 1 | 0 | 1 of 5 |
| 10 | 02/05-nominal-versus-real-returns.md | 7 | 1 | 1 | 0 of 6 |
| 11 | 03/01-amortization-and-extra-principal.md | 6 | 1 | 0 | 1 of 5 |
| 12 | 03/02-revolving-credit-and-minimum-payments.md | 6 | 1 | 0 | 1 of 5 |
| 13 | 03/03-avalanche-versus-snowball.md | 6 | 1 | 0 | 2 of 5 |
| 14 | 03/04-secured-debt-refinancing-and-prepaying.md | 6 | 1 | 0 | 1 of 5 |
| 15 | 04/01-asset-classes-by-cash-flow.md | 6 | 1 | 0 | 2 of 5 |
| 16 | 04/02-arithmetic-versus-geometric-returns.md | 6 | 1 | 0 | 1 of 5 |
| 17 | 04/03-diversification-and-compensated-risk.md | 6 | 1 | 0 | 2 of 5 |
| 18 | 04/04-active-management-arithmetic-and-index-funds.md | 6 | 1 | 1 | 2 of 5 |
| 19 | 04/05-fee-drag-rebalancing-and-lump-sums.md | 6 | 1 | 0 | 1 of 5 |
| 20 | 05/01-traditional-versus-roth.md | 6 | 1 | 0 | 2 of 5 |
| 21 | 05/02-employer-match-vesting-and-limits.md | 6 | 1 | 1 | 0 of 5 |
| 22 | 05/03-hsa-and-529-accounts.md | 6 | 1 | 1 | 2 of 5 |
| 23 | 05/04-taxable-accounts-and-asset-location.md | 6 | 1 | 0 | 1 of 5 |
| 24 | 06/01-expected-value-deductibles-and-tail-risk.md | 6 | 1 | 0 | 2 of 5 |
| 25 | 06/02-core-coverage-term-versus-whole-life-and-estate-basics.md | 6 | 1 | 0 | 2 of 5 |
| 26 | 06/03-renting-versus-buying.md | 6 | 1 | 0 | 2 of 5 |
| 27 | 06/04-behavioral-biases-and-fraud-red-flags.md | 6 | 1 | 1 | 1 of 5 |
| 28 | 06/05-human-capital-and-equity-compensation.md | 6 | 1 | 1 | 2 of 5 |
| 29 | 07/01-sequence-of-returns-risk.md | 6 | 1 | 0 | 1 of 5 |
| 30 | 07/02-safe-withdrawal-rates.md | 6 | 1 | 0 | 1 of 5 |
| 31 | 07/03-cross-chapter-diagnostic-cases.md | 7 | 1 | 0 | 2 of 6 |
| 32 | 07/04-life-stage-capstones.md | 7 | 1 | 1 | 2 of 6 |

## Unresolved items and uncertainties

1. **`dotnet test` was not run**: xUnit and bUnit cannot be downloaded here. CI will run it.
2. **Figures confirmed only through secondary sources**: the I bond rate (the TreasuryDirect page returned an older period;
   5.51% was recomputed from the published components), the 2026 catch-up for ages 60–63, the 2026 HSA limits, RMD age 75,
   the 529-to-Roth conditions, the NCUA cap, the 6.52% loan rate, and the FTC's 2025 totals. All agree across the reports read.
3. **Stated from general knowledge, not looked up in this run**: stable US tax rules (0/15/20% gains rates and the 3.8% surtax,
   wash-sale window, step-up, $3,000 loss limit, 22% supplemental withholding, HSA 20% penalty, 529 10% additional tax,
   HSA age-55 $1,000), index-fund costs below 0.10%, and US stocks growing by "roughly 10% a year" over the long run.
4. **Classic papers and books** are cited by title and were not opened. No page-level quotes are used. The Trinity figure
   comes from Pfau's 2015 article.
5. **Dropped for lack of a verified figure**: current savings, money market and Treasury bill yields, mortgage rates, and
   the share of cases in which lump-sum investing beat spreading. The text gives the mechanism.
6. **Judgment calls**: priority order of a spare dollar, 5% and 8% debt hurdles, months of reserves, and the five-year rule for
   buying a home are labeled as rules of thumb.
7. **Will age**: s21 (limits), s22, s24 (caps), s10 (I bond), s12 (card rate), s18 (SPIVA), s27 (fraud totals), s30
   (Morningstar) and s32 (COLA). Each carries "As of December 2026".
8. **Seen in passing, not changed**: the Technology table in `README.md` lists Markdig 1.6.0, YamlDotNet 18.1.0, Blazor 11.0.0
   and xUnit 4.0.3, while `Directory.Packages.props` pins 1.8.0, 18.1.2, 11.0.1 and 4.0.4.

## Rebuild

`./run_all.sh` rebuilds and re-checks everything (Python 3 with PyYAML and ruamel.yaml).
