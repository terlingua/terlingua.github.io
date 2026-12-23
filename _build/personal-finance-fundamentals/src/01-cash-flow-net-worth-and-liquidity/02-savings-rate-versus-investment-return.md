title: Savings Rate Versus Investment Return
=== q savings-rate-definition single compute
A worker takes home $6,200 a month, spends $4,650 of it and saves the rest. Using take-home pay as the base, what is the savings rate?
--- explain
Savings rate = savings ÷ income, with both measured over the same period and the same base.

- Savings: $6,200 − $4,650 = $1,550.
- Rate: $1,550 ÷ $6,200 = 0.25, or 25%.

"33%" divides savings by spending ($1,550 ÷ $4,650 = 33.3%). That ratio is useful, but it answers a different question: how much future spending each year of work pays for.

"75%" is the share spent, $4,650 ÷ $6,200.

"20%" would mean saving $1,240. It is a popular rule-of-thumb target, not the result for these numbers.
--- options
+ 25%
- 33%
- 75%
- 20%
--- checks
$1,550 = 6200 - 4650
25% = 1550 / 6200
33% = 1550 / 4650
33.3% = 1550 / 4650
75% = 4650 / 6200
$1,240 = 0.20 * 6200
given 20%
0.25 = 1550 / 6200
=== q first-year-lever-comparison single compute
An investor has $20,000 and adds $12,000 a year. Which change adds more to the balance during the next year: earning 8% instead of 6% on the $20,000, or raising contributions by 10%?
--- explain
Price each lever for one year.

- Higher return: (8% − 6%) × $20,000 = $400.
- Higher contributions: 10% × $12,000 = $1,200.

The contribution lever is worth three times as much, and it carries no market risk. A return acts only on money already invested, and early on there is little of it.

"The higher return, by $400" gets the first line right and never compares it with the second.

"The higher return, by $1,600" uses the whole 8% return on $20,000 instead of the two-point improvement.

"They are equal, because both are small percentages" compares the percentages and ignores the amounts they multiply.
--- options
+ Raising contributions, by $800
- The higher return, by $400
- The higher return, by $1,600
- They are equal, because both are small percentages
--- checks
$400 = (0.08 - 0.06) * 20000
$1,200 = 0.10 * 12000
$800 = 1200 - 400
$1,600 = 0.08 * 20000
assert 1200 / 400 == 3
=== q crossover-balance single compute
Someone contributes $18,000 a year and assumes a 6% yearly return. At what balance does one year of investment return equal one year of contributions?
--- explain
Set return equal to contributions: 6% × B = $18,000, so B = $18,000 ÷ 0.06 = $300,000.

Below that balance, saving is the larger engine of growth. Above it, the return on what is already there takes over.

"$108,000" multiplies $18,000 by 6, turning a 6% rate into a factor of six.

"$180,000" uses 10% instead of 6%: $18,000 ÷ 0.10.

"$450,000" is 25 × $18,000, a multiple used for retirement spending, which is a different question.
--- options
+ $300,000
- $108,000
- $180,000
- $450,000
--- checks
$300,000 = 18000 / 0.06
$108,000 = 18000 * 6
$180,000 = 18000 / 0.10
$450,000 = 25 * 18000
given 0.06 10% 0.10
=== q chasing-return-on-a-small-balance single mistake
A newsletter tells a beginner: "With $5,000 saved, your first job is to find a 20% return instead of 8%. Subscribe for $299 a year." The beginner could also cut spending by $100 a month. What does the pitch hide?
--- explain
Do the arithmetic the pitch skips.

- Extra return if the 20% actually happens: (20% − 8%) × $5,000 = $600.
- Minus the subscription: $600 − $299 = $301.
- Saving $100 a month: 12 × $100 = $1,200, with no market risk.

So the best case of the pitch is worth about a quarter of a modest spending cut, and the 20% is a hope, not a plan.

"A 20% return is impossible in any single year" is false. Stock markets have had such years. The trouble is that nobody can count on one.

"The subscription costs more than the extra return" is false for these numbers: $299 is less than $600.

"The 8% return would be guaranteed" is also false. An 8% return on risky assets is an assumption, not a promise.
--- options
+ On a small balance, saving a little more beats even a lucky return
- A 20% return is impossible in any single year
- The subscription costs more than the extra return
- The 8% return would be guaranteed
--- checks
$600 = (0.20 - 0.08) * 5000
$301 = 600 - 299
$1,200 = 12 * 100
assert 0.24 < 301/1200 < 0.26
=== q expenses-funded-per-year multiple concept
Ignore investment growth. A savings rate of s means each year of work funds s ÷ (1 − s) years of spending at the current level. Which statements follow? Select all that apply.
--- explain
Saving s and spending 1 − s of the same income, one year of work sets aside s ÷ (1 − s) years of spending.

Correct:

- "At 50%, one year of work funds one year of spending": 0.50 ÷ 0.50 = 1.
- "At 20%, it takes four years of work to fund one year of spending": 0.20 ÷ 0.80 = 0.25 years per year worked.

Wrong:

- "At 25%, one year of work funds a quarter of a year of spending" divides by the whole income. The answer is 0.25 ÷ 0.75 = 0.33, a third of a year, because 25% of income is saved but only 75% is spent.
- "Going from 10% to 20% helps as much as going from 50% to 60%" treats the relation as a straight line. The first step moves the ratio from 0.11 to 0.25, the second from 1.00 to 1.50.
- "At 40%, one year of work funds two years of spending" is upside down and rounded: 0.40 ÷ 0.60 = 0.67.
--- options
+ At 50%, one year of work funds one year of spending
+ At 20%, it takes four years of work to fund one year of spending
- At 25%, one year of work funds a quarter of a year of spending
- Going from 10% to 20% helps as much as going from 50% to 60%
- At 40%, one year of work funds two years of spending
--- checks
r = lambda s: s / (1 - s)
assert r(0.5) == 1 and abs(1 / r(0.2) - 4) < 1e-9
0.25 = r(0.2)
0.33 = r(0.25)
0.11 = r(0.1)
1.00 = r(0.5)
1.50 = r(0.6)
0.67 = r(0.4)
0.50 = 1 - 0.5
0.80 = 1 - 0.2
0.75 = 1 - 0.25
75% = 1 - 0.25
0.60 = 1 - 0.4
given 0.20 0.40 10% 20% 25% 40% 50% 60%
=== q consistent-denominators single compute
Ana saves $1,500 a month from gross pay of $7,500 and take-home pay of $5,600. Ben saves $1,200 a month from take-home pay of $4,800. Ben says: "I save 25% and you save 20%, so I save more of my income." Measured on take-home pay for both, what is true?
--- explain
A savings rate means nothing without its denominator. Ben used take-home pay for himself and gross pay for Ana.

- Ana on take-home pay: $1,500 ÷ $5,600 = 26.8%.
- Ben on take-home pay: $1,200 ÷ $4,800 = 25.0%.

Ana's rate is higher once both use the same base.

"Ben saves more: 25% against 20%" repeats the mixed comparison. Ana's 20% is $1,500 ÷ $7,500, a share of gross pay.

"They are equal, at 25% each" would need Ana to save $1,400.

"Ana saves more only because she earns more" confuses dollars with rates. The rates are 26.8% and 25.0% whatever the paychecks are.
--- options
+ Ana saves more: 26.8% against 25.0%
- Ben saves more: 25% against 20%
- They are equal, at 25% each
- Ana saves more only because she earns more
--- checks
26.8% = 1500 / 5600
25.0% = 1200 / 4800
20% = 1500 / 7500
$1,400 = 0.25 * 5600
=== body-checks
given $12,000 8% $15,000 6% $3,000 10%
a = lambda y: fva(12000, 0.08, y)
b = lambda y: fva(15000, 0.06, y)
$70,399 = a(5)
$84,556 = b(5)
$173,839 = a(10)
$197,712 = b(10)
$549,144 = a(20)
$551,784 = b(20)
$877,271 = a(25)
$822,968 = b(25)
$60,000 = 12000 * 5
$120,000 = 12000 * 10
$240,000 = 12000 * 20
$300,000 = 12000 * 25
$250,000 = 15000 / 0.06
given $40,000
$800 = 0.02 * 40000
25% = 3000 / 12000
=== body
## Learning objectives

- Define a savings rate and keep its denominator consistent.
- Compare one year of extra saving with one year of extra return.
- Find the balance at which returns overtake contributions.
- Explain why a savings rate works on both sides of the retirement equation.

## The invariant

**Layer: universal math.** For a balance B, a yearly contribution C and a return r, one year adds about

r × B + C

The return acts on B; saving *is* C. While B is small, r × B is small whatever r is, so the savings rate controls the outcome. The two engines are equal at the crossover balance B = C ÷ r. With $15,000 a year and a 6% return, that is $250,000.

A savings rate also works twice. Saving more adds to the pile and, because the money is not being spent, lowers the yearly spending the pile will one day have to support. Ignoring growth, a savings rate s funds s ÷ (1 − s) years of spending for each year of work. A higher return does only the first job.

**Layer: behavioral trade-off.** You control C directly. You do not control r. Taking more market risk raises the *expected* return, but the return that arrives is not yours to set. None of this makes returns unimportant: over decades r dominates, as the example shows. It decides what to work on *first*.

A definition note: people divide by gross pay, by take-home pay, or by take-home pay plus employer contributions. Any of them is fine if you use the same one every time and on both sides of a comparison.

## Worked example

Two people start from zero and contribute at the end of each year. The first saves $12,000 a year and earns 8%. The second saves $15,000 a year, 25% more, and earns 6%.

| After | $12,000 a year at 8% | $15,000 a year at 6% | Ahead |
|---|---|---|---|
| 5 years | $70,399 | $84,556 | Bigger saver |
| 10 years | $173,839 | $197,712 | Bigger saver |
| 20 years | $549,144 | $551,784 | Nearly tied |
| 25 years | $877,271 | $822,968 | Higher return |

Saving 25% more keeps the second person ahead for about twenty years against a return that is two points higher every single year. After that, the balance is large enough for the return gap to win.

Look at what the first person contributed: $60,000 of the $70,399 after 5 years, but only $300,000 of the $877,271 after 25. Early wealth is mostly deposits. Late wealth is mostly growth.

## Where this shows up today

As of December 2026, many payroll systems and US workplace plans offer automatic escalation: the contribution rate rises by a percentage point each year, often at the time of a raise. That is the savings-rate lever on autopilot. Check whether your plan has it, what rate it starts at, and where it stops, because plan defaults are often lower than the rate people need.

## Pitfalls checklist

- Spending hours choosing between similar funds while the balance is small and the savings rate is low.
- Quoting a savings rate on gross pay and comparing it with someone else's rate on take-home pay.
- Taking more investment risk to make up for saving little. Losses are also proportional to risk.
- Counting an employer match in the numerator but not in the denominator.
- Paying for stock tips with a balance so small that the fee exceeds any realistic gain.

## Key takeaways

- One year of growth is about r × B + C. While B is small, C decides.
- Returns match contributions at B = C ÷ r. Until then, saving more is the stronger lever.
- A higher savings rate both builds the portfolio and shrinks the portfolio you need.
- Rule of thumb: set the savings rate first, then keep investing simple and cheap.

## Sources

- Bogle J. *The Little Book of Common Sense Investing*. Wiley, 2017 (costs, contributions and compounding).
- Bernstein W. *The Four Pillars of Investing*. McGraw-Hill (saving as the first requirement).
- US Securities and Exchange Commission, Investor.gov. Compound interest calculator and savings goal calculator.
