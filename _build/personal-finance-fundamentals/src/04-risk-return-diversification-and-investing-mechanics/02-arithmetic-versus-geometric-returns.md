title: Arithmetic Versus Geometric Returns
=== q plus-minus-fifty single compute
A portfolio gains 50% in one year and loses 50% in the next. What is the total change over the two years?
--- explain
Returns multiply: 1.50 × 0.50 = 0.75, so the portfolio ends 25% lower.

- $100 becomes $150, and then loses half of $150, which is $75.
- The loss is taken from a larger base than the gain was.

"No change, because the two cancel" adds the percentages. They have different bases, so they cannot be added.

"A loss of 50%" ignores the first year.

"A loss of 13.4%" is the compound rate *per year*: 0.75^(1/2) − 1. The question asks for the total.
--- options
+ A loss of 25%
- No change, because the two cancel
- A loss of 50%
- A loss of 13.4%
--- checks
0.75 = 1.5 * 0.5
25% = 1 - 0.75
$150 = 100 * 1.5
$75 = 150 * 0.5
13.4% = -geo(0.5, -0.5)
given 1.50 0.50 $100
=== q loss-recovery single compute
A portfolio falls by 40%. What gain is needed to get back to the starting value, to the nearest whole percent?
--- explain
After the loss, 60% of the money is left. It must grow by a factor of 1 ÷ 0.60 = 1.667, a gain of 67%.

"40%" would bring the balance to 0.60 × 1.40 = 0.84 of the start.

"60%" would bring it to 0.60 × 1.60 = 0.96, still 4% short.

"100%" is the gain needed after a 50% loss.
--- options
+ 67%
- 40%
- 60%
- 100%
--- checks
1.667 = 1 / 0.6
67% = 1 / 0.6 - 1
0.84 = 0.6 * 1.4
0.96 = 0.6 * 1.6
4% = 1 - 0.96
60% = 1 - 0.4
100% = 1 / 0.5 - 1
given 0.60 1.40 1.60 50%
=== q cagr-from-endpoints single compute
An account grew from $10,000 to $17,000 in 8 years without deposits or withdrawals. What was its compound annual growth rate (CAGR), to one decimal place?
--- explain
CAGR = `(end / start)^(1/years) - 1`.

- $17,000 ÷ $10,000 = 1.70.
- 1.70 raised to the power 1/8 = 1.0686.
- CAGR = 6.9%.

"8.8%" is 70% ÷ 8, which ignores compounding.

"6.6%" is ln(1.70) ÷ 8, the continuously compounded rate. A yearly rate of 6.6% would give only $16,675.

"70.0%" is the total gain over all eight years.
--- options
+ 6.9%
- 8.8%
- 6.6%
- 70.0%
--- checks
1.70 = 17000 / 10000
1.0686 = 1.7 ** (1/8)
6.9% = cagr(10000, 17000, 8)
8.8% = 0.7 / 8
70% = 0.7
70.0% = 0.7
6.6% = ln(1.7) / 8
$16,675 = fv(10000, 0.066, 8)
=== q average-return-advertisement single mistake
A fund advertises "an average annual return of 10%". Its last three years were +60%, −40% and +10%. What did an investor who held $10,000 throughout actually experience?
--- explain
The advertisement uses the arithmetic mean: (60% − 40% + 10%) ÷ 3 = 10%. Money compounds, so follow the balance.

- $10,000 × 1.60 = $16,000.
- $16,000 × 0.60 = $9,600.
- $9,600 × 1.10 = $10,560.

That is a compound rate of 1.8% a year. The 10% is a correct average of three numbers and a poor description of what happened to the money. US rules for fund advertisements require standardized compound returns for this reason; informal pitches often do not follow them.

"$13,310, a compound rate of 10% a year" is what the advertisement suggests: $10,000 × 1.10 × 1.10 × 1.10.

"$13,000, or 10% a year without compounding" adds the average three times.

"$9,600, an overall loss" stops after the second year.
--- options
+ $10,560, a compound rate of about 1.8% a year
- $13,310, a compound rate of 10% a year
- $13,000, or 10% a year without compounding
- $9,600, an overall loss
--- checks
10% = (0.6 - 0.4 + 0.1) / 3
$16,000 = 10000 * 1.6
$9,600 = 16000 * 0.6
$10,560 = 9600 * 1.1
1.8% = geo(0.6, -0.4, 0.1)
$13,310 = 10000 * 1.1 ** 3
$13,000 = 10000 * 1.3
given 1.60 0.60 1.10 60%
=== q daily-leverage-round-trip single compute
An index rises 10% on one day and falls 9.0909% the next, which returns it exactly to its starting value. A fund delivers twice the index's *daily* return, before costs. Where does the fund end, compared with its start?
--- explain
- Index: 1.10 × 0.909091 = 1.0000.
- Fund, day 1: +20%, factor 1.20.
- Fund, day 2: −18.1818%, factor 0.818182.
- Fund total: 1.20 × 0.818182 = 0.9818, a loss of 1.8%.

Doubling each daily return doubles the volatility, and volatility costs growth. The fund did what it promised on each day. Over longer periods its result depends on the path, which is why such funds do not deliver twice the index's yearly return.

"Unchanged, like the index" applies the multiple to the two-day return of zero.

"Up 1.8%" has the sign reversed.

"Down 9.1%" repeats the index's fall on the second day.
--- options
+ Down 1.8%
- Unchanged, like the index
- Up 1.8%
- Down 9.1%
--- checks
0.909091 = 1 / 1.1
1.0000 = 1.1 / 1.1
20% = 2 * 0.1
18.1818% = 2 * (1 - 1 / 1.1)
0.818182 = 1 - 2 * (1 - 1 / 1.1)
0.9818 = 1.2 * (1 - 2 * (1 - 1 / 1.1))
1.8% = 1 - 1.2 * (1 - 2 * (1 - 1 / 1.1))
9.1% = 1 - 1 / 1.1
given 1.10 1.20
=== q volatility-drag multiple concept
Which statements about arithmetic and geometric average returns are correct? Select all that apply.
--- explain
Correct:

- "The geometric average is never above the arithmetic average" is a mathematical inequality. They are equal only if every return is the same.
- "At the same arithmetic average, a more volatile portfolio grows less": roughly, geometric ≈ arithmetic − variance ÷ 2.

Wrong:

- "Volatility drag is a cost charged by fund managers" is false. It is a property of multiplication. Fees come on top of it.
- "A steady 8% and a volatile average of 8% build the same wealth" contradicts the inequality.
- "The geometric average is the arithmetic average after inflation" confuses compounding with the difference between real and nominal returns.
--- options
+ The geometric average is never above the arithmetic average
+ At the same arithmetic average, a more volatile portfolio grows less
- Volatility drag is a cost charged by fund managers
- A steady 8% and a volatile average of 8% build the same wealth
- The geometric average is the arithmetic average after inflation
--- checks
given 8%
=== body-checks
g = lambda s: geo(0.08 + s, 0.08 - s)
given 8% $10,000 10% 20% 30% 0%
8.0% = g(0)
7.5% = g(0.1)
6.1% = g(0.2)
3.7% = g(0.3)
$46,610 = 10000 * (1 + g(0)) ** 20
$42,764 = 10000 * (1 + g(0.1)) ** 20
$32,880 = 10000 * (1 + g(0.2)) ** 20
$20,880 = 10000 * (1 + g(0.3)) ** 20
7.5% = 0.08 - 0.1 ** 2 / 2
6.0% = 0.08 - 0.2 ** 2 / 2
3.5% = 0.08 - 0.3 ** 2 / 2
11% = 1 / 0.9 - 1
25% = 1 / 0.8 - 1
100% = 1 / 0.5 - 1
400% = 1 / 0.2 - 1
given 50% 80%
=== body
## Learning objectives

- Compound a series of returns instead of adding them.
- Compute a CAGR and the gain needed to recover from a loss.
- Estimate volatility drag.
- Spot advertisements that quote the wrong average.

## The invariant

**Layer: universal math.** Returns multiply. After returns r₁, r₂, … the money has been multiplied by (1 + r₁) × (1 + r₂) × …, and the constant yearly rate that gives the same result is the *geometric* average, also called the compound annual growth rate:

CAGR = `(end / start)^(1/years) - 1`

The *arithmetic* average adds the returns and divides by their number. It answers a different question: what is the best single guess for one random year? For money that stays invested, the geometric average is the one that matches the account balance.

The geometric average is never larger, and the gap grows with volatility σ:

geometric ≈ arithmetic − σ² ÷ 2

One line of algebra shows why. A gain and a loss of the same size r leave you with (1 + r)(1 − r) = 1 − r², which is always below 1. This is called *volatility drag*. Nobody charges it. It follows from multiplying.

## Worked example

Four portfolios have the same arithmetic average, 8%. Each alternates between a good year (8% plus the swing) and a bad year (8% minus the swing) for 20 years, starting from $10,000.

| Swing | Geometric average | σ² ÷ 2 estimate | After 20 years |
|---|---|---|---|
| 0% | 8.0% | 8.0% | $46,610 |
| 10% | 7.5% | 7.5% | $42,764 |
| 20% | 6.1% | 6.0% | $32,880 |
| 30% | 3.7% | 3.5% | $20,880 |

All four could print "average annual return: 8%" in a brochure. The last one ends with less than half the money of the first.

Large losses hurt for the same reason. A 10% loss needs an 11% gain to recover, a 20% loss needs 25%, a 50% loss needs 100%, and an 80% loss needs 400%. Avoiding ruinous losses is worth more than catching the best years, which is an argument for diversification and against borrowing to invest.

## Where this shows up today

As of December 2026, leveraged and inverse funds that reset daily are available in most US brokerage apps, including funds on single stocks. The SEC and FINRA have warned for years that they are built for one-day holding periods. In a market that moves sideways with large swings, a long-term holder can lose money while the index ends flat, exactly as the arithmetic predicts.

## Pitfalls checklist

- Accepting an "average return" without asking whether it is compound.
- Adding yearly returns to get a total.
- Believing that a 30% gain makes up for a 30% loss.
- Holding a daily-reset leveraged fund for months.
- Comparing two investments by average return and ignoring how much they swing.

## Key takeaways

- Money compounds at the geometric average. The arithmetic average is at least as high and often flattering.
- Volatility costs about σ² ÷ 2 a year in growth.
- The gain needed after a loss L is L ÷ (1 − L).
- Rule of thumb: ask for the starting value, the ending value and the years, and compute the CAGR yourself.

## Sources

- Bodie Z, Kane A, Marcus A. *Investments*. McGraw-Hill (arithmetic and geometric averages).
- Bernstein W. *The Intelligent Asset Allocator*. McGraw-Hill (volatility and compound returns).
- US Securities and Exchange Commission and FINRA. Investor alert on leveraged and inverse ETFs, Investor.gov.
- Securities Act Rule 482, 17 CFR 230.482 (standardized performance in fund advertisements).
