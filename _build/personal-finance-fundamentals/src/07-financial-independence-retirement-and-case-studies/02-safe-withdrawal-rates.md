title: Safe Withdrawal Rates
=== q twenty-five-times single compute
A couple plans to spend $48,000 a year in retirement. Social Security will cover $20,000 of it from the first day. Using a 4% initial withdrawal rate, how large a portfolio does the rule suggest?
--- explain
Only the part that the portfolio must supply is multiplied.

- Gap: $48,000 − $20,000 = $28,000.
- Portfolio: $28,000 ÷ 0.04 = $28,000 × 25 = $700,000.

"$1,200,000" multiplies the whole budget and ignores the other income.

"$500,000" multiplies the Social Security income instead of the gap.

"$112,000" multiplies the gap by 4 instead of dividing by 4%.
--- options
+ $700,000
- $1,200,000
- $500,000
- $112,000
--- checks
$28,000 = 48000 - 20000
$700,000 = 28000 / 0.04
$700,000 = 28000 * 25
$1,200,000 = 48000 * 25
$500,000 = 20000 * 25
$112,000 = 28000 * 4
given 0.04
=== q year-two-withdrawal single compute
A retiree starts with $1,000,000 and withdraws 4%, or $40,000, in the first year. During that year inflation is 3% and the portfolio falls to $880,000. Under the classic 4% rule, how much is withdrawn in the second year?
--- explain
The rule sets a percentage only once. After that it follows prices and not the portfolio.

$40,000 × 1.03 = $41,200.

This is now 4.7% of the smaller portfolio. That is the design: spending stays level in real terms, and the portfolio absorbs the shock. It is also the weakness, because the rule never reacts to bad news.

"$35,200" takes 4% of the new balance. That is a *different* strategy, a constant percentage. It cannot run out, and it makes income as volatile as the market.

"$40,000" forgets the inflation adjustment.

"$36,256" takes 4% of the new balance and then adds inflation.
--- options
+ $41,200
- $35,200
- $40,000
- $36,256
--- checks
$40,000 = 0.04 * 1000000
$41,200 = 40000 * 1.03
4.7% = 41200 / 880000
$35,200 = 0.04 * 880000
$36,256 = 35200 * 1.03
given 1.03
=== q horizon-and-real-return single compute
A $1,000,000 portfolio pays a level real amount at the end of each year for 30 years and ends at zero. The payment is `P * i / (1 - (1 + i)^-30)`. If the steady real return is 4%, a 1% yearly fee lowers it to about 3%. By how much does the fee cut the yearly payment, to the nearest dollar?
--- explain
- At 4%: $1,000,000 × 0.057830 = $57,830.
- At 3%: $1,000,000 × 0.051019 = $51,019.
- Cut: $6,811 a year, about 12% of the spending.

This is the mortgage formula from chapter 3, with the retiree in the role of the lender. It assumes a *steady* return, so it shows what fees do and not what is safe.

"$10,000" is 1% of the starting balance. The fee shrinks along with the balance, and the money it takes would partly have been spent down anyway.

"$578" is 1% of the payment.

"$51,019" is the new payment itself.
--- options
+ $6,811
- $10,000
- $578
- $51,019
--- checks
0.057830 = pmt(1, 0.04, 30)
0.051019 = pmt(1, 0.03, 30)
$57,830 = pmt(1000000, 0.04, 30)
$51,019 = pmt(1000000, 0.03, 30)
$6,811 = pmt(1000000, 0.04, 30) - pmt(1000000, 0.03, 30)
12% = 1 - pmt(1, 0.03, 30) / pmt(1, 0.04, 30)
$10,000 = 0.01 * 1000000
$578 = 0.01 * pmt(1000000, 0.04, 30)
=== q ninety-five-percent-misread single mistake
An adviser says: "The Trinity Study proves that a 4% withdrawal has a 95% chance of lasting your lifetime." What is the most important correction?
--- explain
The 1998 study by Cooley, Hubbard and Walz counted how many *past* 30-year periods, using US data from 1926 on, a given withdrawal rate would have survived. For a half-stock, half-bond portfolio with withdrawals raised for inflation, 4% survived about 95% of them.

That is a historical frequency and not a probability for your future. The periods overlap, so there are few independent ones. All come from one unusually successful market. Fees and taxes were left out, and "lifetime" was fixed at 30 years.

"The study found a success rate of 50%" is false.

"The study tested only portfolios without stocks" is false. It tested mixes from all stocks to all bonds.

"The 95% applies to a constant percentage of the current balance" is false. It applies to an initial amount raised with inflation.
--- options
+ It is a count of past US periods, not a probability for the future
- The study found a success rate of 50%
- The study tested only portfolios without stocks
- The 95% applies to a constant percentage of the current balance
--- checks
given 50%
=== q guardrail-cut single compute
A retiree with $800,000 withdraws $40,000 in the first year. Her rule says: if the planned withdrawal ever exceeds 6% of the current portfolio, cut it by 10%. After a slump the portfolio is $640,000 and the planned withdrawal is still $40,000. What does she withdraw?
--- explain
- Current rate: $40,000 ÷ $640,000 = 6.25%, above the 6% guardrail.
- New withdrawal: $40,000 × 0.90 = $36,000, which is 5.6% of the portfolio.

Guardrail rules accept a small cut early in exchange for a lower risk of a large one later. In studies this flexibility supports a higher starting rate than a fixed plan. The trade is real: income is no longer constant.

"$40,000" ignores the rule.

"$38,400" cuts until the rate is exactly 6%, a different rule.

"$32,000" returns to the original 5% rate.
--- options
+ $36,000
- $40,000
- $38,400
- $32,000
--- checks
6.25% = 40000 / 640000
$36,000 = 40000 * 0.9
5.6% = 36000 / 640000
$38,400 = 0.06 * 640000
$32,000 = 0.05 * 640000
5% = 40000 / 800000
given 0.90
=== q what-shifts-the-rate multiple concept
Compared with a 30-year retirement on a low-cost balanced portfolio, which changes *lower* the sustainable starting withdrawal rate? Select all that apply.
--- explain
Correct:

- "Retiring at 40 and planning for 50 years": more withdrawals must come from the same money. In the steady 4% example, the rate falls from 5.8% to 4.7%.
- "Paying 1% more a year in fees": the real return falls, and the sustainable rate falls with it.

Wrong:

- "Being willing to cut spending after bad years" *raises* it, because flexibility removes some of the worst outcomes.
- "Having twice as large a portfolio" changes the amount in dollars, not the percentage.
- "Expecting Social Security to begin later in retirement" lowers the withdrawals needed in later years. That allows a somewhat higher rate at the start.
--- options
+ Retiring at 40 and planning for 50 years
+ Paying 1% more a year in fees
- Being willing to cut spending after bad years
- Having twice as large a portfolio
- Expecting Social Security to begin later in retirement
--- checks
5.8% = pmt(1, 0.04, 30)
4.7% = pmt(1, 0.04, 50)
given 4% 1%
=== body-checks
def_sus = lambda seq: 1 / sum(math.prod(1 / (1 + r) for r in seq[:k + 1]) for k in range(len(seq)))
given 4% 25× 95% 50% 75% 4.1% 90% 40% 3% $40,000 3.3%
5.8% = def_sus([0.04] * 30)
25 = 1 / 0.04
33.3 = 1 / 0.03
20 = 1 / 0.05
given 5%
G = (1.04 ** 30 / 0.98 ** 10) ** (1 / 20) - 1
4.2% = def_sus([-0.02] * 10 + [G] * 20)
7.5% = def_sus([G] * 20 + [-0.02] * 10)
given −2% 1%
assert abs(math.prod(1 + r for r in [-0.02] * 10 + [G] * 20) - 1.04 ** 30) < 1e-9
$1,000,000 = 40000 * 25
=== body
## Learning objectives

- Size a portfolio from a spending gap and an initial withdrawal rate.
- Apply the 4% rule correctly in the second year.
- State what Bengen's and the Trinity researchers' studies measured.
- Explain how horizon, fees, allocation and flexibility change the answer.

## The invariant

**Layer: universal math.** If you withdraw a share w of the starting portfolio in the first year, the portfolio must be 1 ÷ w times that withdrawal: 25× at 4%, 33.3× at 3%, 20× at 5%. The multiple applies to the *gap* between spending and other income.

With a steady real return the sustainable rate is the loan-payment formula. At a real 4% over 30 years it is 5.8%. Real markets are not steady, and that is why the famous number is lower.

**Layer: empirical evidence.** William Bengen (1994) asked a simple question of US history from 1926: what first-year withdrawal, then raised with inflation, would have survived *every* 30-year period? For portfolios with 50% to 75% in stocks the answer was about 4%. Cooley, Hubbard and Walz (1998, the "Trinity Study") reported the share of periods survived. At 4% with half in stocks it was about 95%. Both studies describe one country's past, before fees and taxes. Past performance does not guarantee future results.

**Layer: behavioral trade-off.** Few retirees spend a constant real amount for 30 years. A fixed rule protects your lifestyle and leaves the portfolio exposed. A flexible rule does the opposite. *Guardrails* sit between the two: spend steadily, and cut or raise by a set amount when the current rate crosses a line.

## Worked example

Why does history suggest about 4% when a steady 4% real return supports 5.8%? Sequence risk. The code compares three 30-year paths with the *same* compound return.

```python
def sustainable_rate(returns):
    factor, total = 1.0, 0.0
    for r in returns:
        factor /= 1 + r
        total += factor
    return 1 / total

weak = -0.02
good = (1.04 ** 30 / (1 + weak) ** 10) ** (1 / 20) - 1   # keeps the 30-year compound return at 4%
paths = {
    "steady 4%": [0.04] * 30,
    "10 weak years first": [weak] * 10 + [good] * 20,
    "10 weak years last": [good] * 20 + [weak] * 10,
}
for name, path in paths.items():
    print(f"{name:20s} {sustainable_rate(path):.1%}")
```

Output:

```bash
steady 4%            5.8%
10 weak years first  4.2%
10 weak years last   7.5%
```

Ten years at −2% a year at the start cut the sustainable rate from 5.8% to 4.2%, although the 30-year compound return is unchanged. A retiree cannot know in advance which path will come. A "safe" rate is one that would have survived the bad ones, which means that on most paths a large sum is left over. Bengen's own data showed the same.

So 4% is a planning estimate. Spending of $40,000 suggests about $1,000,000. It does not oblige anyone to raise withdrawals in a slump because a rule from 1994 says so.

## Where this shows up today

As of December 2026, Morningstar's latest annual study estimates a 4.1% starting rate for people retiring in 2027, for a portfolio with 40% in stocks, a 30-year horizon and a 90% modeled chance of success. Its estimate was as low as 3.3% in 2021. Such forward-looking figures move with bond yields, so the rate is a starting assumption to review and not a constant of nature.

## Pitfalls checklist

- Applying 4% to the *current* balance every year and calling it the 4% rule.
- Using a 30-year result for a 50-year retirement.
- Forgetting taxes. Withdrawals from a Traditional account must cover the tax as well.
- Ignoring a 1% fee, which uses up a sizable part of the safe rate.
- Reading a historical success rate as a personal probability.

## Key takeaways

- Portfolio ≈ (spending − other income) ÷ initial rate.
- The 4% rule fixes a first-year amount and then follows inflation.
- Longer horizons and higher fees lower the rate. Flexibility and other income raise it.
- Rule of thumb: plan around 4%, lower for early retirement, and decide in advance what you would cut after a bad start.

## Sources

- Bengen W. "Determining Withdrawal Rates Using Historical Data." *Journal of Financial Planning*, 1994.
- Cooley P, Hubbard C, Walz D. "Retirement Savings: Choosing a Withdrawal Rate That Is Sustainable." *AAII Journal*, 1998.
- Pfau W. [Sustainable Retirement Spending with Low Interest Rates: Updating the Trinity Study](https://financialplanningassociation.org/article/journal/AUG15-sustainable-retirement-spending-low-interest-rates-updating-trinity-study). *Journal of Financial Planning*, 2015.
- Guyton J, Klinger W. "Decision Rules and Maximum Initial Withdrawal Rates." *Journal of Financial Planning*, 2006 (guardrails).
- Morningstar. [Why Starting Safe Withdrawal Rates Are Looking Better for 2027 Retirees](https://www.morningstar.com/retirement/why-starting-safe-withdrawal-rates-are-looking-better-2027-retirees), December 2026.
