title: Asset Classes by Cash Flow
=== q zero-coupon-repricing single compute
A bond pays nothing until it returns $1,000 in 10 years. The market yield for such bonds rises from 4% to 5%. By what percentage does its price change, to one decimal place?
--- explain
The price is the present value of the only payment.

- At 4%: $1,000 ÷ `1.04^10` = $675.56.
- At 5%: $1,000 ÷ `1.05^10` = $613.91.
- Change: $613.91 ÷ $675.56 − 1 = −9.1%.

The promised $1,000 has not changed. Someone who holds to maturity still receives it. Someone who sells today must match the new yield, and does that through a lower price.

"−1.0%" moves the price by the change in the yield. The change applies to every one of the ten years.

"+9.1%" has the direction reversed. Prices and yields move in opposite directions.

"0.0%, because the bond is held by the government's promise" confuses safety of repayment with stability of price.
--- options
+ −9.1%
- −1.0%
- +9.1%
- 0.0%, because the bond is held by the government's promise
--- checks
$675.56 = pv(1000, 0.04, 10)
$613.91 = pv(1000, 0.05, 10)
−9.1% = pv(1000, 0.05, 10) / pv(1000, 0.04, 10) - 1
9.1% = 1 - pv(1000, 0.05, 10) / pv(1000, 0.04, 10)
1.0% = 0.05 - 0.04
0.0% = 0
given 1.04 1.05
=== q duration-estimate single compute
A bond fund has a duration of 6 years. Using the duration rule, estimate the effect on its price if yields rise by 1.5 percentage points.
--- explain
Price change ≈ −duration × change in yield = −6 × 1.5% = −9%.

The estimate is a straight line, and the true curve bends slightly in the holder's favor, so the actual loss would be a little smaller. The fund then earns the higher yield on its reinvested money, which makes up for the fall over time.

"A gain of about 9%" has the sign reversed.

"A loss of about 1.5%" ignores duration.

"A loss of about 4%" divides 6 by 1.5 instead of multiplying.
--- options
+ A loss of about 9%
- A gain of about 9%
- A loss of about 1.5%
- A loss of about 4%
--- checks
9% = 6 * 0.015
4% = 6 / 1.5 / 100
1.5% = 0.015
given 1.5
=== q residual-claim single compute
A company earns $10 million before interest and owes $4 million of interest a year. Earnings before interest then fall by half. By how much does the profit left for shareholders fall? Ignore taxes.
--- explain
Lenders are paid first. Shareholders own the residual, what is left after everyone else.

- Before: $10 million − $4 million = $6 million.
- After: $5 million − $4 million = $1 million.
- Change: ($6 million − $1 million) ÷ $6 million = 83%.

The same structure works in good years. If earnings doubled to $20 million, the residual would grow from $6 million to $16 million. This is why shares are riskier than the same company's bonds, and why investors expect more from them.

"50%" assumes that the loss is shared in proportion with the lenders.

"40%" is interest divided by the old earnings.

"100%" would need earnings to fall to $4 million.
--- options
+ 83%
- 50%
- 40%
- 100%
--- checks
$6 = 10 - 4
$5 = 10 / 2
$1 = 5 - 4
83% = (6 - 1) / 6
$20 = 2 * 10
$16 = 20 - 4
40% = 4 / 10
50% = 5 / 10
100% = (6 - (4 - 4)) / 6
=== q dividend-is-not-free single concept
An investor owns 100 shares at $50. The company pays a dividend of $1 a share. Ignoring taxes and any other news, what happens to the investor's wealth on the day the shares trade without the dividend?
--- explain
The company hands out cash that it owned, so each share is worth about $1 less.

- Before: 100 × $50 = $5,000.
- After: 100 × $49 + $100 of cash = $5,000.

A dividend moves money from the company to your account. It is part of the total return, not an addition to it. In a taxable account it can even cost something, because the tax is due now.

"It rises by $100, because dividends are extra income" counts the cash and ignores the lower share price.

"It falls by $100, because the share price drops" counts the lower price and ignores the cash.

"It rises by 2%, the dividend yield" is the first mistake again, stated as a percentage.
--- options
+ It stays about the same: shares worth $4,900 plus $100 of cash
- It rises by $100, because dividends are extra income
- It falls by $100, because the share price drops
- It rises by 2%, the dividend yield
--- checks
$5,000 = 100 * 50
$49 = 50 - 1
$100 = 100 * 1
$4,900 = 100 * 49
$5,000 = 4900 + 100
2% = 1 / 50
=== q price-gain-is-not-yield single mistake
A video says: "This coin went up 60% last year. That is a 60% yield, far better than any bond." What is wrong with the statement?
--- explain
A yield is a payment that the asset produces for its holder: interest, rent, or a share of profits. The coin paid nothing. Its holders gained only because the next buyer paid more, and next year's buyer may pay less. The same is true of gold and other commodities. They may have a place in some portfolios, but their return comes entirely from the price.

"The gain should be stated after inflation" is good practice and does not touch the error. A real price gain is still not a yield.

"Bonds always return more than coins over one year" is false. In some years they return far less.

"A 60% gain in one year is impossible" is false. Volatile assets do rise by that much, and fall by as much.
--- options
+ A rise in price is not a payment, and the coin pays its holder nothing
- The gain should be stated after inflation
- Bonds always return more than coins over one year
- A 60% gain in one year is impossible
=== q contractual-cash-flows multiple concept
Which of these assets promise their holder specific payments by contract? Select all that apply.
--- explain
Correct:

- "A US Treasury note" promises fixed coupons and repayment on a fixed date.
- "A bank certificate of deposit" promises a stated rate for a stated term.
- "A corporate bond" promises the same kind of payments as a Treasury note, from a borrower that may default. A promise can be broken; it is still a promise.

Wrong:

- "A share of common stock" is a claim on whatever is left after lenders and others are paid. Dividends are decided by the board and can be cut without breaking any contract.
- "A gold bar" pays nothing. Its owner can only sell it.
--- options
+ A US Treasury note
+ A bank certificate of deposit
+ A corporate bond
- A share of common stock
- A gold bar
=== body-checks
def_price = lambda c, y, n: pva(100 * c, y, n) + 100 / (1 + y) ** n
$98.14 = def_price(0.04, 0.05, 2)
$92.28 = def_price(0.04, 0.05, 10)
$84.63 = def_price(0.04, 0.05, 30)
−1.9% = def_price(0.04, 0.05, 2) / 100 - 1
−7.7% = def_price(0.04, 0.05, 10) / 100 - 1
−15.4% = def_price(0.04, 0.05, 30) / 100 - 1
mod = lambda c, y, n: (sum(t * 100 * c / (1 + y) ** t for t in range(1, n + 1)) + n * 100 / (1 + y) ** n) / def_price(c, y, n) / (1 + y)
1.9 = mod(0.04, 0.04, 2)
8.1 = mod(0.04, 0.04, 10)
17.3 = mod(0.04, 0.04, 30)
given $100 4% 5%
15% = 1 - def_price(0.04, 0.05, 30) / 100
=== body
## Learning objectives

- Classify assets by who pays the holder and under what conditions.
- Price a simple bond after a change in yields.
- Use duration to estimate interest-rate risk.
- Separate assets that produce cash from assets that only change hands.

## The invariant

**Layer: universal economics.** An asset's long-run return comes from the cash it produces and from the price the next owner will pay. Asking "Who pays me, and why?" sorts the whole market:

| Asset | Source of return | What can go wrong |
|---|---|---|
| Cash and deposits | Interest that resets with market rates | Inflation |
| Bonds | Contractual interest and repayment | Default, rising yields, inflation |
| Stocks | The residual profit of businesses, with no contract | Profits fall, buyers pay less for them |
| Real estate | Rent, minus costs, plus changes in price | Vacancy, repairs, local decline, borrowing |
| Gold, commodities, crypto assets | Only a higher price later | No cash flow to fall back on |

The last row is not a moral judgment. It says that such assets cannot be valued by discounting payments, because there are none. Their price rests on what others will pay.

**Layer: universal math.** A bond's price is the present value of its fixed payments, so when market yields rise, prices of existing bonds fall. *Duration* measures how much:

price change ≈ −duration × change in yield

Longer bonds have higher durations, because more of their value lies far in the future.

## Worked example

Three bonds each pay a 4% yearly coupon and trade at $100 while the market yield is 4%. Then the yield rises to 5%.

| Maturity | Duration | New price | Change |
|---|---|---|---|
| 2 years | 1.9 | $98.14 | −1.9% |
| 10 years | 8.1 | $92.28 | −7.7% |
| 30 years | 17.3 | $84.63 | −15.4% |

All three issuers will make every payment. The loss comes only from the comparison with new bonds that pay 5%. It is also why "bonds are safe" is an incomplete sentence. A Treasury bond is very safe from default and can still lose about 15% of its price when yields jump. Match a bond's duration to the date when you need the money, and most of that risk disappears.

Stocks have no such formula, because no payment is promised. That uncertainty is exactly what investors expect to be paid for.

## Where this shows up today

As of December 2026, broker screens list Treasury bills, bond funds, stock funds and crypto funds side by side with the same one-year return column. The column hides the difference that matters. Look up a bond fund's duration and yield, and a stock fund's holdings. For a token, ask what, if anything, it pays its holder and who funds that payment.

## Pitfalls checklist

- Buying a long-term bond fund as a substitute for savings.
- Choosing stocks for their dividends as if the dividend were free money.
- Reading last year's price gain as a yield.
- Treating "backed by the government" as "cannot fall in price".
- Accepting a "yield" on an asset without asking who pays it.

## Key takeaways

- Ask who pays you and why. Bonds promise, stocks share what is left, gold and coins only change price.
- Bond prices fall when yields rise, by about duration × the change.
- A dividend is a transfer from the company to you, not a bonus.
- Rule of thumb: keep a bond's duration at or below the number of years until you need the money.

## Sources

- Bodie Z, Kane A, Marcus A. *Investments*. McGraw-Hill (bond pricing, duration, equity as a residual claim).
- US Securities and Exchange Commission, Investor.gov. Investor bulletins on interest-rate risk and on asset classes.
- Miller M, Modigliani F. "Dividend Policy, Growth, and the Valuation of Shares." *Journal of Business*, 1961.
