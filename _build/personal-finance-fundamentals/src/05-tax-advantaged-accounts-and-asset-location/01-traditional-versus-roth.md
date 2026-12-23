title: Traditional Versus Roth
=== q equal-rates-tie single compute
A US saver has $10,000 of pre-tax pay to put toward retirement. The marginal tax rate is 24% today and will be 24% at withdrawal. Investments grow to 4 times their starting value. How much can be spent after tax from a Traditional account and from a Roth account?
--- explain
- Traditional: $10,000 grows to $40,000. Tax at withdrawal: 24% × $40,000 = $9,600. Left: $30,400.
- Roth: tax first, 24% × $10,000 = $2,400. The remaining $7,600 grows to $30,400, with no tax later.

In symbols, 10,000 × 4 × (1 − 0.24) equals 10,000 × (1 − 0.24) × 4. The order of multiplication does not matter.

"Traditional $40,000, Roth $30,400" compares a balance before tax with one after tax.

"Traditional $30,400, Roth $40,000" pretends that a full $10,000 went into the Roth account. That would have needed $13,158 of pre-tax pay.

"Traditional $37,600, Roth $30,400" taxes only the original $10,000 at withdrawal. Traditional withdrawals are taxed in full, growth included.
--- options
+ $30,400 from each
- Traditional $40,000, Roth $30,400
- Traditional $30,400, Roth $40,000
- Traditional $37,600, Roth $30,400
--- checks
$40,000 = 10000 * 4
$9,600 = 0.24 * 40000
$30,400 = 40000 * 0.76
$2,400 = 0.24 * 10000
$7,600 = 10000 - 2400
$30,400 = 7600 * 4
$13,158 = 10000 / 0.76
$37,600 = 40000 - 2400
given 10,000 0.24
=== q falling-rate single compute
Someone in the 32% bracket today expects withdrawals to be taxed at 22%. Investments will triple. Starting from $10,000 of pre-tax pay, which account leaves more to spend, and by how much?
--- explain
- Traditional: $10,000 × 3 × (1 − 0.22) = $23,400.
- Roth: $10,000 × (1 − 0.32) × 3 = $20,400.
- Difference: $3,000 in favor of the Traditional account.

The gap is the difference in rates, 10 points, applied to the grown amount of $30,000. If the rates were reversed, the Roth account would win by the same $3,000.

"Roth, by $3,000" has the direction reversed.

"Roth, because its growth is never taxed" ignores that tax was paid on the seed at the higher rate.

"Traditional, by $1,000" applies the 10 points to the original $10,000 and not to what it grew into.
--- options
+ Traditional, by $3,000
- Roth, by $3,000
- Roth, because its growth is never taxed
- Traditional, by $1,000
--- checks
$23,400 = 10000 * 3 * 0.78
$20,400 = 10000 * 0.68 * 3
$3,000 = 23400 - 20400
$30,000 = 10000 * 3
$3,000 = 30000 * 0.10
$1,000 = 10000 * 0.10
given 0.22 0.32
=== q tax-free-growth-fallacy single mistake
A post says: "With a Roth you pay tax on a small seed. With a Traditional account you pay tax on the whole harvest. So the Roth always wins, and the more your money grows, the more it wins by." What is the error?
--- explain
The harvest tax is larger in dollars because the harvest is larger, and it is larger in *exactly* the same proportion as the untaxed seed that produced it. With the same rate t at both ends, both accounts leave P × G × (1 − t). Growth G multiplies both sides, so it cannot favor either.

Example at 24%, starting from $10,000 of pre-tax pay: with tenfold growth, Traditional gives $100,000 × 0.76 = $76,000 and Roth gives $7,600 × 10 = $76,000.

"Roth withdrawals are taxed as well, only at a lower rate" is false. Qualified Roth withdrawals are not taxed at all under current US law.

"Traditional accounts grow faster, because they are invested differently" is false. Both can hold the same funds.

"The post is right for growth above tenfold" is false. The equality holds for any growth factor.
--- options
+ At equal tax rates both accounts leave the same amount, whatever the growth
- Roth withdrawals are taxed as well, only at a lower rate
- Traditional accounts grow faster, because they are invested differently
- The post is right for growth above tenfold
--- checks
$100,000 = 10000 * 10
$76,000 = 100000 * 0.76
$7,600 = 10000 * 0.76
$76,000 = 7600 * 10
given 24% 0.76 $10,000
=== q marginal-versus-effective single compute
Suppose income tax is 10% on the first $12,000 of taxable income, 12% on the next $36,000 and 22% above that. A worker with $70,000 of taxable income puts $5,000 into a Traditional account. How much income tax does this save today?
--- explain
The deduction removes the *last* $5,000 of income, which lies in the 22% band (it starts at $48,000).

- Tax saved: 22% × $5,000 = $1,100.

The worker's total tax before the contribution is $1,200 + $4,320 + $4,840 = $10,360, an effective rate of 14.8%. That average includes income taxed at 10% and 12%, which the contribution does not touch.

"$740" uses the effective rate, 14.8% × $5,000. This is the most common mistake in the Traditional-or-Roth decision.

"$500" uses the lowest bracket. Deductions come off the top, not the bottom.

"$5,000" treats a deduction as if it were a credit.
--- options
+ $1,100
- $740
- $500
- $5,000
--- checks
$48,000 = 12000 + 36000
$1,100 = 0.22 * 5000
$1,200 = 0.10 * 12000
$4,320 = 0.12 * 36000
$4,840 = 0.22 * (70000 - 48000)
$10,360 = 1200 + 4320 + 4840
14.8% = 10360 / 70000
$740 = 0.148 * 5000
$500 = 0.10 * 5000
=== q what-tips-the-choice multiple concept
Which facts are sound reasons to lean one way or the other? Select all that apply.
--- explain
The comparison is the marginal rate today against the rate that the withdrawals will face.

Correct:

- "A much lower tax rate is expected in retirement, which favors Traditional": the deduction is worth the high rate, and the withdrawal costs the low one.
- "This year's income is unusually low, which favors Roth": tax is paid at a low rate now, and later withdrawals escape a higher one.

Wrong:

- "High investment returns are expected at unchanged tax rates, which favors Roth" is the harvest fallacy. Returns multiply both sides.
- "Retirement is 40 years away and not 10, which favors Roth" fails for the same reason. Time matters only through what it does to tax rates.
- "The Traditional account shows a larger balance, which favors Traditional" compares pre-tax dollars with after-tax dollars. Part of a Traditional balance belongs to the tax authority.
--- options
+ A much lower tax rate is expected in retirement, which favors Traditional
+ This year's income is unusually low, which favors Roth
- High investment returns are expected at unchanged tax rates, which favors Roth
- Retirement is 40 years away and not 10, which favors Roth
- The Traditional account shows a larger balance, which favors Traditional
=== q maxed-out-contribution single concept
A saver can afford to contribute the full yearly limit, which is the same dollar amount for both account types. Tax rates will be the same now and later. Why does the Roth account come out slightly ahead in this case?
--- explain
The tie assumes equal *pre-tax* pay, so the Roth contribution is smaller by the tax paid. If the same dollar limit goes into each account, a Roth dollar is already taxed and a Traditional dollar is not. The full Roth limit therefore shelters more after-tax wealth. The Traditional saver also has the tax saving to invest, but it has to go into a taxable account, where part of its growth is lost to tax.

"The IRS applies a lower tax rate to Roth accounts" is false. The rate is the one that applied to the income when it was earned.

"Roth accounts have a higher contribution limit" contradicts the question. The limit is the same number.

"Traditional withdrawals are taxed twice" is false. They are taxed once, at withdrawal.
--- options
+ The same limit holds more after-tax money when the dollars are already taxed
- The IRS applies a lower tax rate to Roth accounts
- Roth accounts have a higher contribution limit
- Traditional withdrawals are taxed twice
=== body-checks
T = lambda a, b: 10000 * 1.06 ** 30 * (1 - b)
R = lambda a, b: 10000 * (1 - a) * 1.06 ** 30
given $10,000 6% 24% 32% 22% 12%
$43,651 = T(0.24, 0.24)
$43,651 = R(0.24, 0.24)
$44,799 = T(0.32, 0.22)
$39,056 = R(0.32, 0.22)
$44,799 = T(0.12, 0.22)
$50,543 = R(0.12, 0.22)
$57,435 = 10000 * 1.06 ** 30
$5,743 = T(0.32, 0.22) - R(0.32, 0.22)
given $153,000 $168,000 $242,000 $252,000
=== body
## Learning objectives

- Prove that Traditional and Roth accounts tie when tax rates are equal.
- Compare the marginal rate today with the likely rate on withdrawals.
- Avoid the "tax on the seed or the harvest" fallacy.
- Use both account types as a hedge against unknown tax rates.

*Scope note.* This chapter explains how US accounts work and why. For how contributions, distributions and gains are reported on a return, see the companion book `taxes-for-dummies-2026`.

## The invariant

**Layer: universal math.** Start with pre-tax pay P, a growth factor G, a tax rate t₀ today and t₁ at withdrawal.

- Traditional (deduct now, pay later): P × G × (1 − t₁)
- Roth (pay now, never again): P × (1 − t₀) × G

If t₀ = t₁ the two are identical, because multiplication can be done in any order. Growth, time and the choice of investments cancel out. Only the *difference in rates* is left:

- t₀ higher than t₁ favors Traditional.
- t₀ lower than t₁ favors Roth.

**Layer: jurisdiction-specific rule.** In the US, t₀ is your *marginal* rate, federal plus state, because a deduction removes your last dollars of income. The rate t₁ is subtler. Withdrawals fill the brackets from the bottom, after other income. If they are your main income in retirement, part is covered by the standard deduction and part is taxed in low brackets, so the *average* rate on them is often below the marginal rate of the working years. A pension, Social Security or large required withdrawals push t₁ up.

**Layer: behavioral trade-off.** Nobody knows future tax law or their own future income. Holding some money in each type lets you choose later which one to draw on. This is *tax diversification*: a hedge, not a way to beat the arithmetic.

## Worked example

$10,000 of pre-tax pay grows at 6% for 30 years to $57,435 before tax.

| Rate now | Rate later | Traditional, after tax | Roth, after tax | Better |
|---|---|---|---|---|
| 24% | 24% | $43,651 | $43,651 | Tie |
| 32% | 22% | $44,799 | $39,056 | Traditional |
| 12% | 22% | $44,799 | $50,543 | Roth |

The second row could be an engineer in peak earning years who plans to live on less. The third could be the same engineer ten years earlier, or during a year of parental leave. In the second row the choice is worth $5,743. It is a real difference, and smaller than the difference between contributing and not contributing.

## Where this shows up today

As of December 2026, direct Roth IRA contributions for 2026 phase out between $153,000 and $168,000 of modified adjusted gross income for single filers, and between $242,000 and $252,000 for joint filers. Roth 401(k) contributions have no income limit. Traditional accounts require yearly withdrawals from age 73, or 75 for people born in 1960 or later. Roth IRAs and Roth 401(k)s do not during the owner's life.

## Pitfalls checklist

- Choosing Roth because "the growth is tax-free" without comparing rates.
- Comparing today's *effective* rate with a future marginal rate, or the reverse.
- Forgetting state tax when moving between states is likely.
- Counting a Traditional balance as entirely yours. The tax on it is a future bill.
- Waiting for certainty about future taxes and contributing to neither.

## Key takeaways

- Equal rates mean a tie. Growth and time do not change that.
- Compare your marginal rate now with the rate your withdrawals will face.
- At the contribution limit, Roth shelters slightly more.
- Rule of thumb: lean Roth in low-income years and Traditional in peak years, and hold some of each if unsure.

## Sources

- Internal Revenue Service. [IR-2026-136, 2027 limits](https://irs.gov/newsroom/401k-limit-increases-to-25500-for-2027-ira-limit-remains-7500) (also states the 2026 phase-out ranges).
- Internal Revenue Service. [Retirement topics: Required minimum distributions](https://www.irs.gov/retirement-plans/plan-participant-employee/retirement-topics-required-minimum-distributions-rmds).
- Internal Revenue Service. Publications 590-A and 590-B (contributions to and distributions from IRAs).
