title: APR, APY and Compounding Frequency
=== q monthly-apy single compute
A savings account quotes a 6% annual rate, compounded monthly. What is its APY, to two decimal places?
--- explain
APY = `(1 + r/m)^m - 1`, where r is the quoted annual rate and m the number of compounding periods a year.

- Monthly rate: 6% ÷ 12 = 0.5%.
- One year: 1.005 multiplied by itself 12 times = 1.061678.
- APY: 6.17%.

"6.00%" is the quoted rate. It ignores that each month's interest earns interest in the later months.

"6.09%" compounds only twice a year: 1.03 × 1.03 = 1.0609.

"6.50%" adds the monthly rate to the annual one (6% + 0.5%), which is not how compounding works.
--- options
+ 6.17%
- 6.00%
- 6.09%
- 6.50%
--- checks
0.5% = 0.06 / 12
1.005 = 1 + 0.06 / 12
1.061678 = 1.005 ** 12
6.17% = apy(0.06, 12)
6.09% = apy(0.06, 2)
1.0609 = 1.03 ** 2
6.50% = 0.06 + 0.005
given 6.00% 1.03
=== q daily-card-apr single compute
A credit card has a 24% APR and compounds daily (365 days). If a balance were left alone for a year, what effective yearly rate would it be charged, to two decimal places?
--- explain
- Daily rate: 24% ÷ 365 = 0.065753%.
- One year: `(1 + 0.24/365)^365 - 1` = 27.11%.

US card agreements quote the APR, which leaves out compounding, so the effective cost of an untouched balance is about three percentage points higher.

"24.00%" is the APR itself, which would be the effective rate only with yearly compounding.

"26.82%" compounds monthly instead of daily.

"25.44%" compounds only twice a year: 1.12 × 1.12 = 1.2544.
--- options
+ 27.11%
- 24.00%
- 26.82%
- 25.44%
--- checks
0.065753% = 0.24 / 365
27.11% = apy(0.24, 365)
26.82% = apy(0.24, 12)
25.44% = apy(0.24, 2)
1.2544 = 1.12 ** 2
given 24.00% 1.12 0.24
=== q continuous-limit single concept
A 12% annual rate gives an effective 12.68% with monthly compounding and 12.75% with daily compounding. What happens if interest is compounded every second?
--- explain
As compounding becomes more frequent, `(1 + r/m)^m` approaches `e^r`. For r = 12% the limit is `e^0.12 - 1` = 12.75%. Daily compounding is already so close that the difference disappears at two decimals.

"It grows without limit, because there are more and more periods" is the natural guess. More periods are exactly offset by a smaller rate in each one.

"It falls back toward 12%, because each period's rate is tiny" has the direction wrong. More frequent compounding never lowers the effective rate.

"It doubles to about 25.5%" has no mechanism behind it. The whole gain from yearly to continuous compounding is 0.75 of a percentage point here.
--- options
+ It stays at about 12.75%, because the effective rate has a ceiling
- It grows without limit, because there are more and more periods
- It falls back toward 12%, because each period's rate is tiny
- It doubles to about 25.5%
--- checks
12.68% = apy(0.12, 12)
12.75% = apy(0.12, 365)
12.75% = math.exp(0.12) - 1
0.75 = 100 * (math.exp(0.12) - 1) - 12
25.5% = 2 * (math.exp(0.12) - 1)
given 0.12
=== q one-point-five-a-month-pitch single mistake
A lender advertises: "Just 1.5% a month. That is only 18% a year." Interest compounds monthly on whatever is unpaid. What does the claim understate?
--- explain
1.5% × 12 = 18% is the nominal annual rate. If nothing is paid for a year, the debt grows by a factor of 1.015 multiplied by itself 12 times, which is 1.1956. The effective rate is 19.56%.

The word "only" does the work in the advertisement. Small monthly rates sound harmless because people compare them with yearly ones.

"The monthly rate, which should be 1.8%" invents an arithmetic error. 18% ÷ 12 is 1.5%, so the nominal conversion is right.

"The nominal annual rate, which is really 15%" divides or drops something; 1.5% × 12 is 18%.

"Nothing, because rates are always added across months" is wrong when unpaid interest is added to the balance. Adding is right only for simple interest.
--- options
+ The effective yearly cost, which is 19.56% if nothing is paid
- The monthly rate, which should be 1.8%
- The nominal annual rate, which is really 15%
- Nothing, because rates are always added across months
--- checks
18% = 1.5 * 12 / 100
19.56% = 1.015 ** 12 - 1
1.1956 = 1.015 ** 12
1.015 = 1 + 0.015
given 1.8% 15%
=== q apr-apy-true-statements multiple concept
Which statements about APR and APY are true? Select all that apply.
--- explain
Correct:

- "At the same quoted annual rate, more frequent compounding gives a higher APY" follows from `(1 + r/m)^m - 1`, which rises with m for any positive r.
- "With yearly compounding and no fees, APR and APY are equal": with m = 1 the formula returns r.

Wrong:

- "The APR on a US mortgage always equals its note rate" is false. The APR also spreads certain upfront finance charges over the loan, so with fees it is higher than the note rate.
- "A loan's APR can be compared directly with a savings account's APY" is false. One leaves out compounding, the other includes it. Convert one of them first.
- "Going from monthly to daily compounding roughly doubles the APY" is false. At a 5% rate it moves the APY from 5.12% to 5.13%.
--- options
+ At the same quoted annual rate, more frequent compounding gives a higher APY
+ With yearly compounding and no fees, APR and APY are equal
- The APR on a US mortgage always equals its note rate
- A loan's APR can be compared directly with a savings account's APY
- Going from monthly to daily compounding roughly doubles the APY
--- checks
5.12% = apy(0.05, 12)
5.13% = apy(0.05, 365)
given 5%
=== q daily-apr-vs-apy-offer single compute
Bank A offers a 4.90% annual rate compounded daily (365 days). Bank B offers a 5.00% APY. On a $10,000 deposit held for one year, which pays more?
--- explain
Convert Bank A's rate to an APY before comparing.

- Bank A: `(1 + 0.049/365)^365 - 1` = 5.02%. Interest: $502.17.
- Bank B: 5.00%. Interest: $500.00.
- Difference: $2.17 in favor of Bank A.

The gap is tiny, which is worth knowing too. Convenience, fees and how often the rate changes matter more here.

"Bank B, by about $10" compares 5.00% with 4.90% as printed, a rate that includes compounding with one that does not.

"Bank B, by about $2" does the conversion and gets the direction wrong.

"They pay the same, because both are near 5%" stops before the arithmetic.
--- options
+ Bank A, by about $2
- Bank B, by about $10
- Bank B, by about $2
- They pay the same, because both are near 5%
--- checks
5.02% = apy(0.049, 365)
$502.17 = 10000 * apy(0.049, 365)
$500.00 = 10000 * 0.05
$2.17 = 10000 * apy(0.049, 365) - 500
$10 = 10000 * (0.05 - 0.049)
given $2 5% 0.049
=== body-checks
given 1% 12% 12.00% $1,000 $200,000 6% $4,000
12.55% = apy(0.12, 4)
12.68% = apy(0.12, 12)
12.75% = apy(0.12, 365)
12.75% = math.exp(0.12) - 1
$1,120.00 = 1000 * 1.12
$1,125.51 = 1000 * (1 + apy(0.12, 4))
$1,126.83 = 1000 * (1 + apy(0.12, 12))
$1,127.47 = 1000 * (1 + apy(0.12, 365))
$1,127.50 = 1000 * math.exp(0.12)
$1,199.10 = pmt(200000, 0.06 / 12, 360)
$196,000 = 200000 - 4000
6.19% = 0.0618947625712223
assert abs(pva(pmt(200000, 0.005, 360), 0.0618947625712223 / 12, 360) - 196000) < 0.01
assert 1127.50 - 1126.83 < 0.70 and 1126.83 - 1120 > 6.8
$0.67 = 1127.50 - 1126.83
$6.83 = 1126.83 - 1120
=== body
## Learning objectives

- Convert a nominal annual rate into an effective one for any compounding frequency.
- Explain why more frequent compounding has a ceiling.
- Compare loans with loans and deposits with deposits on the same basis.
- Read what US law requires APR and APY to include.

## The invariant

**Layer: universal math.** A quoted annual rate means nothing until you know how often it is applied. If a nominal annual rate r is split into m periods, then

effective annual rate = `(1 + r/m)^m - 1`

The effective rate is never below r when r is positive, and it equals r only when m = 1. As m grows the result rises toward a limit, `e^r - 1`, and stops there. Moving from yearly to monthly compounding matters. Moving from daily to every second does not.

**Layer: jurisdiction-specific rule.** In the United States two laws fix the labels. The Truth in Lending Act requires lenders to disclose an **APR** (annual percentage rate), a nominal rate that also spreads certain finance charges over the loan. The Truth in Savings Act requires banks to disclose an **APY** (annual percentage yield) on deposits, which is the effective rate, with compounding included. The result is convenient for sellers: borrowing costs are shown without compounding and savings yields are shown with it. Other countries have their own definitions, so check what a printed rate includes.

## Worked example

$1,000 for one year at a nominal 12%:

| Compounding | Effective rate | Balance |
|---|---|---|
| Yearly | 12.00% | $1,120.00 |
| Quarterly | 12.55% | $1,125.51 |
| Monthly | 12.68% | $1,126.83 |
| Daily | 12.75% | $1,127.47 |
| Continuous (the limit) | 12.75% | $1,127.50 |

The step from yearly to monthly is worth $6.83. The step from monthly to continuous is worth $0.67.

Fees are the other reason an APR differs from the rate in the contract. A $200,000 mortgage at 6% for 30 years costs $1,199.10 a month. If the borrower also pays $4,000 of finance charges upfront, the loan really delivers $196,000 for the same payments. The rate that makes those payments worth $196,000 today is 6.19%, and that is the APR. It assumes the loan is kept to the end; a borrower who sells after three years spreads the $4,000 over far less time and pays a higher effective cost.

## Where this shows up today

As of December 2026, comparison sites list savings accounts by APY and cards and loans by APR. Watch for three things: "up to" rates that apply only to part of a balance, introductory rates that expire, and "1% a month" style quotes from lenders that hide the yearly figure. A quote without a compounding period is incomplete.

## Pitfalls checklist

- Comparing an APR with an APY as if they were the same measure.
- Multiplying a monthly rate by 12 and calling it the effective cost.
- Choosing a mortgage by APR alone when you expect to sell or refinance early.
- Paying for "daily compounding" as if it were a large advantage over monthly.
- Ignoring fees on a small deposit that exceed the extra yield.

## Key takeaways

- Effective rate = `(1 + r/m)^m - 1`. Convert before you compare.
- Compounding frequency has a ceiling, `e^r - 1`; beyond monthly, little is left to gain.
- In the US, APR excludes compounding and includes certain fees. APY includes compounding.
- Rule of thumb: compare deposits by APY, loans by APR for the time you will really keep them.

## Sources

- Consumer Financial Protection Bureau. Regulation Z (Truth in Lending), 12 CFR Part 1026, and Regulation DD (Truth in Savings), 12 CFR Part 1030.
- Consumer Financial Protection Bureau. *What is the difference between a mortgage interest rate and an APR?* (Ask CFPB).
- Brealey R, Myers S, Allen F. *Principles of Corporate Finance*. McGraw-Hill (compounding intervals).
