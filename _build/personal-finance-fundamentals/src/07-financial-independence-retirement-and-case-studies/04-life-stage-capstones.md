title: Life-Stage Capstones
=== q early-career-first-dollar single compute
Noor is 25 and earns $95,000. Her employer matches 100% of contributions up to 4% of pay, vested at once. She also has a student loan at 6.5%. Compare the first-year benefit of putting 4% of pay into the plan with sending the same amount to the loan. Ignore taxes and market returns.
--- explain
- 4% of pay: $3,800.
- In the plan, the match adds $3,800.
- On the loan, a year's interest saved is 6.5% × $3,800 = $247.

The match wins by a factor of 15. After the match is captured, the comparison changes. A certain 6.5% on the loan is a respectable return, and splitting further savings between the loan and a Roth account is a sensible judgment call at her age and tax rate.

"Plan $3,800, loan $3,800" credits the loan with the whole payment. Paying down debt does not raise net worth by itself; only the interest saved does.

"Plan $247, loan $3,800" has the two uses reversed.

"Plan $152, loan $247" takes 4% of the contribution, confusing the percentage of pay with a rate of return.
--- options
+ Plan $3,800, loan $247
- Plan $3,800, loan $3,800
- Plan $247, loan $3,800
- Plan $152, loan $247
--- checks
$3,800 = 0.04 * 95000
$247 = 0.065 * 3800
$152 = 0.04 * 3800
assert round(3800 / 247) == 15
given 100%
=== q rsu-stack single scenario
Sam, 32, is in the 32% federal bracket. RSUs worth $6,000 vest every quarter, with 22% withheld. He has kept all of them for three years, and his employer's stock is now 70% of his savings. He has no plan for the tax or the shares. What is the soundest default from now on?
--- explain
Two problems are building up.

- *Tax*: each year $24,000 vests, and withholding is 10 points too low, which is $2,400 due in April.
- *Concentration*: his job and 70% of his savings depend on one company, an uncompensated risk.

Selling at vesting creates almost no further tax, because the value at vesting is already taxed as wages. The old shares can be reduced in steps, starting with those that have a small gain or a loss.

"Keep the shares until each has long-term status, then decide" puts a tax rate on a small gain ahead of the risk to the whole amount.

"Stop the vesting until the stock is higher" is not something an employee can do.

"Hold everything, since he knows the company well" mistakes familiarity for information that the market lacks.
--- options
+ Sell new shares as they vest, set aside the extra tax, and trim the old ones by schedule
- Keep the shares until each has long-term status, then decide
- Stop the vesting until the stock is higher
- Hold everything, since he knows the company well
--- checks
$24,000 = 4 * 6000
$2,400 = 24000 * (0.32 - 0.22)
=== q college-or-retirement single scenario
Grace and Tom are 46, with $90,000 saved for retirement, a child aged 13 and no college savings. They can save $1,000 a month beyond their employer match. Relatives urge them to "put the child first" and send all of it to a 529 plan. What is the strongest argument against doing so?
--- explain
The two goals have different backups. For college there are federal student loans, grants, cheaper schools, work and current income. For retirement there is mainly Social Security. Money moved into retirement accounts at 46 still has about 20 years to compound, while a 529 opened now has five.

Parents who arrive at 67 without savings may end up depending on the child they wanted to help. A split is reasonable. Sending *everything* to the 529 is what the argument opposes.

"A 529 plan loses its tax advantage after the child turns 13" is false.

"Retirement accounts guarantee a higher return than 529 plans" is false. Both hold similar funds.

"College costs are certain to fall by the time the child enrolls" is a forecast without support.
--- options
+ College can be financed in several ways, and retirement mostly cannot
- A 529 plan loses its tax advantage after the child turns 13
- Retirement accounts guarantee a higher return than 529 plans
- College costs are certain to fall by the time the child enrolls
=== q mid-career-refi single compute
A family owes $280,000 at 7% with 27 years left. It can refinance at 6% over the same 27 years for $5,600 in costs. The payment would fall from $1,925.88 to $1,747.16. The family expects to move in about two years. What should it conclude?
--- explain
- Monthly saving: $1,925.88 − $1,747.16 = $178.72.
- Break-even: $5,600 ÷ $178.72 = 31.3 months.
- Savings over 24 months: 24 × $178.72 = $4,289, less than $5,600.

Because the end date is the same, the simple break-even is a fair test here. At a stay of two years the refinancing loses about $1,300, apart from a slightly lower balance at sale. If the plan to move became uncertain, the answer could change.

"Refinance, because the rate falls by a full point" uses a rule of thumb that leaves out costs and time.

"Refinance, because it saves $178.72 a month from the start" ignores that $5,600 is paid first.

"Do not refinance, because total interest would rise" is false. With the same end date and a lower rate, total interest falls.
--- options
+ Do not refinance: breaking even takes about 31 months
- Refinance, because the rate falls by a full point
- Refinance, because it saves $178.72 a month from the start
- Do not refinance, because total interest would rise
--- checks
$1,925.88 = pmt(280000, 0.07 / 12, 324)
$1,747.16 = pmt(280000, 0.06 / 12, 324)
$178.72 = 1925.88 - 1747.16
31.3 = 5600 / 178.72
$4,289 = 24 * 178.72
$1,300 = round(5600 - 4289, -2)
=== q claiming-breakeven single compute dated
Under Social Security rules for people born in 1960 or later, a benefit of $2,000 a month at full retirement age 67 becomes 70% of that at 62 or 124% at 70. In today's dollars, and ignoring taxes and investment returns, at about what age has the person who waits until 70 received as much in total as the person who claims at 62?
--- explain
- At 62: 70% × $2,000 = $1,400 a month. At 70: 124% × $2,000 = $2,480.
- Head start by age 70: 96 months × $1,400 = $134,400.
- Catch-up: $2,480 − $1,400 = $1,080 a month.
- $134,400 ÷ $1,080 = 124.4 months, or 10.4 years after 70: about age 80.

Break-even is not the whole decision. The larger, inflation-adjusted payment lasts for life, so it insures against living long, the outcome that empties portfolios. It can also raise a surviving spouse's benefit. Poor health or a need for cash argues for claiming earlier.

"About 75" forgets that the early claimer keeps receiving checks during the catch-up. It divides $134,400 by the full $2,480, which gives 54 months.

"About 90" would need a catch-up of about $560 a month.

"Never, because the early claimer always stays ahead" ignores that the later check is 77% larger.
--- options
+ About 80
- About 75
- About 90
- Never, because the early claimer always stays ahead
--- checks
$1,400 = 0.7 * 2000
$2,480 = 1.24 * 2000
$134,400 = 96 * 1400
$1,080 = 2480 - 1400
124.4 = 134400 / 1080
10.4 = 134400 / 1080 / 12
assert 80 < 70 + 134400 / 1080 / 12 < 80.5
assert round(134400 / 2480) == 54 and 74.4 < 70 + 134400 / 2480 / 12 < 75.5
$560 = 134400 / 240
77% = 2480 / 1400 - 1
=== q near-retiree-levers multiple scenario
Ines, 61, is slightly short of her retirement goal. Which options improve her position without relying on higher market returns? Select all that apply.
--- explain
Correct:

- "Working one more year" adds savings, removes a year of withdrawals and shortens the period the portfolio must cover.
- "Delaying Social Security while drawing on savings" buys a larger income that is adjusted for inflation and paid for life.
- "Lowering planned spending by 5%" shrinks the required portfolio in proportion, about 25 dollars for each dollar a year at a 4% rate.

Wrong:

- "Raising the stock share to 100% to catch up" relies on higher returns, and it adds sequence risk at the worst time.
- "Buying a private note that guarantees 10%" relies on a promise that no honest borrower needs to make.
--- options
+ Working one more year
+ Delaying Social Security while drawing on savings
+ Lowering planned spending by 5%
- Raising the stock share to 100% to catch up
- Buying a private note that guarantees 10%
--- checks
assert 1 / 0.04 == 25
given 4% 5% 10% 100%
=== q retiree-funding-gap single mistake
A couple aged 62 will spend $72,000 a year. They plan to claim Social Security at 67, when it will pay $30,000 a year in today's dollars. An adviser says: "You need 25 × $72,000 = $1,800,000." Ignoring growth during the first five years, what is a better estimate?
--- explain
The adviser treats the whole budget as a permanent need from the portfolio. Split it into two periods.

- Bridge, ages 62 to 66: 5 × $72,000 = $360,000.
- After 67: ($72,000 − $30,000) × 25 = $42,000 × 25 = $1,050,000.
- Total: $1,410,000, which is $390,000 less.

Keeping the bridge money in short-term bonds and cash also protects against a bad sequence in the first years. The estimate still rests on a 4% rate over a long horizon, so a margin is sensible.

"$1,050,000" covers the years from 67 and forgets the bridge.

"$2,160,000" adds the bridge to the adviser's figure and counts the full budget twice.

"$750,000" multiplies Social Security by 25, the part that the portfolio does *not* have to supply.
--- options
+ About $1,410,000
- About $1,050,000
- About $2,160,000
- About $750,000
--- checks
$1,800,000 = 25 * 72000
$360,000 = 5 * 72000
$42,000 = 72000 - 30000
$1,050,000 = 42000 * 25
$1,410,000 = 360000 + 1050000
$390,000 = 1800000 - 1410000
$2,160,000 = 1800000 + 360000
$750,000 = 25 * 30000
given 4%
=== body-checks
given $2,000 70% 124% 3.6%
$1,400 = 0.7 * 2000
$2,480 = 1.24 * 2000
$16,800 = 12 * 1400
$24,000 = 12 * 2000
$29,760 = 12 * 2480
assert 1400 * 60 / 600 == 140 and 2000 * 36 / 480 == 150
78.7 = 67 + 1400 * 60 / 600 / 12
82.5 = 70 + 2000 * 36 / 480 / 12
80.4 = 70 + 1400 * 96 / 1080 / 12
=== body
## Learning objectives

- Apply the whole book to three complete households.
- See how the same principles give different answers at 25, 46 and 62.
- Compute a claiming-age break-even and say what it leaves out.
- Build a retirement estimate in periods and not with a single multiple.

## The invariant

**Layer: universal math.** Over a lifetime, spending is paid for by earnings, by returns on what was saved, and by transfers such as Social Security. Human capital falls with age as financial capital rises, so what matters most changes:

| Stage | Largest asset | Largest risk | Strongest lever |
|---|---|---|---|
| Early career | Future pay | Losing the ability to earn, costly debt | Savings rate, match, career moves |
| Mid-career | Pay and home equity | One income, competing goals | Priorities, insurance, fees |
| Near retirement | Portfolio and benefits | Bad sequence, long life | Retirement date, claiming age, spending |

The rules do not change with age. The inputs do.

**Layer: jurisdiction-specific rule.** Social Security adjusts the monthly benefit for the age at which you claim. For people born in 1960 or later, full retirement age is 67. The benefit is 70% of the full amount at 62 and 124% at 70, and it then rises with consumer prices. Waiting is like buying an inflation-linked income for life, on terms set by law.

**Layer: behavioral trade-off.** Break-even ages invite people to bet on their own life expectancy. A better question is which mistake would hurt more: having claimed too early and living to 95, or having waited and dying at 72. Married couples should ask it about the longer of two lives.

## Worked example

A worker's benefit at 67 would be $2,000 a month in today's dollars.

| Claim at | Monthly | Yearly | Total catches up with |
|---|---|---|---|
| 62 | $1,400 | $16,800 | – |
| 67 | $2,000 | $24,000 | the age-62 claim at about 78.7 |
| 70 | $2,480 | $29,760 | the age-62 claim at about 80.4, the age-67 claim at 82.5 |

Someone in average health at 62 has a fair chance of passing each of these ages, and one member of a couple has a better one. Against that, the person who waits must live on something for up to eight years. That is the bridge: savings spent early in exchange for a larger floor later.

The bridge connects the claiming decision to sequence risk. Withdrawals are highest in the first years, just when a slump does the most damage. Holding the bridge in short-term bonds removes much of the danger. After 70 the higher benefit covers more of the budget, and the portfolio can withstand more.

Seen from the other end, Noor at 25 faces the mirror image. She has decades of pay ahead, little saved and every reason to welcome low prices. Grace and Tom at 46 stand in between, where the scarce resource is attention: three goals, one paycheck, and no slack for leaks.

## Where this shows up today

As of December 2026, the Social Security Administration has announced a 3.6% cost-of-living adjustment for 2027. Personal estimates for every claiming age are free at ssa.gov. Use those and not an online average, and check your earnings record while you are there, since errors in it lower the benefit. Changes to the program are debated regularly. Plan with current law and keep a margin.

## Pitfalls checklist

- Copying a plan that suits another life stage.
- Claiming at 62 because "it may not be there later", without running the numbers.
- Multiplying the whole budget by 25 when other income will start later.
- Paying for college with money that retirement needs.
- Leaving employer stock to grow into the largest line on the balance sheet.

## Key takeaways

- Early: protect and grow future pay, take the match, avoid costly debt.
- Middle: rank the goals, insure the income, cut the leaks.
- Late: manage the first ten years, treat claiming age as insurance, spend flexibly.
- Rule of thumb: at any age, ask what could ruin the plan, what earns a certain return, and what is leaking.

## Sources

- Social Security Administration. [Effect of early or delayed retirement on benefits](https://www.ssa.gov/oact/progdata/ar_drc.html) and [2027 Cost-of-Living Adjustment fact sheet](https://www.ssa.gov/news/en/cola/factsheets/2027.html).
- Shoven J, Slavov S. "Does It Pay to Delay Social Security?" *Journal of Pension Economics and Finance*, 2014.
- Bodie Z, Merton R, Samuelson W. "Labor Supply Flexibility and Portfolio Choice in a Life Cycle Model." *Journal of Economic Dynamics and Control*, 1992.
