title: Renting Versus Buying
=== q first-year-unrecoverable-cost single compute
A $400,000 home is bought with $80,000 down and a mortgage. In the first year, mortgage interest is $20,700, property tax $4,400, insurance $1,800 and maintenance $4,000. The down payment could have earned 5% elsewhere. Before any change in the home's price, what is the owner's unrecoverable cost per month, to the nearest dollar?
--- explain
Unrecoverable costs are those that leave nothing behind.

- Interest, tax, insurance, maintenance: $20,700 + $4,400 + $1,800 + $4,000 = $30,900.
- Opportunity cost of the down payment: 5% × $80,000 = $4,000.
- Total: $34,900 a year ÷ 12 = $2,908 a month.

This is the figure to set beside a rent. A rise in the home's price would lower it and a fall would raise it.

"$2,575" leaves out the opportunity cost of the down payment, the item that is easiest to miss because nobody sends a bill for it.

"$1,725" counts only the mortgage interest.

"$9,242" adds the whole $80,000 down payment as if it had been spent. It has been turned into home equity.
--- options
+ $2,908
- $2,575
- $1,725
- $9,242
--- checks
$30,900 = 20700 + 4400 + 1800 + 4000
$4,000 = 0.05 * 80000
$34,900 = 30900 + 4000
$2,908 = 34900 / 12
$2,575 = 30900 / 12
$1,725 = 20700 / 12
$9,242 = (30900 + 80000) / 12
=== q short-stay-transaction-cost single compute
Buying a $400,000 home costs 3% of the price in fees, and selling it later costs 6%. If the home is sold after exactly 3 years at the same price, how much do these transaction costs add to each month of ownership?
--- explain
- Buying: 3% × $400,000 = $12,000.
- Selling: 6% × $400,000 = $24,000.
- Total: $36,000 ÷ 36 months = $1,000 a month.

Spread over 10 years the same costs would be $300 a month. Transaction costs are why a short stay favors renting almost regardless of the other numbers.

"$333" counts only the buying costs.

"$3,000" divides the total by 12 months instead of 36.

"$300" spreads the costs over 10 years.
--- options
+ $1,000
- $333
- $3,000
- $300
--- checks
$12,000 = 0.03 * 400000
$24,000 = 0.06 * 400000
$36,000 = 12000 + 24000
$1,000 = 36000 / 36
$333 = 12000 / 36
$3,000 = 36000 / 12
$300 = 36000 / 120
=== q principal-is-not-a-cost single concept
A buyer compares a $2,400 rent with a $2,400 mortgage payment and concludes that the monthly costs are equal. What does this comparison get wrong?
--- explain
The two amounts contain different things. Part of the mortgage payment is principal, which the owner gets back as equity, so it is saving and not cost. On the other side, the owner also pays property tax, insurance and maintenance, and gives up the return on the down payment. None of these is in the mortgage payment, and the rent covers them. The errors run in opposite directions and there is no reason for them to cancel.

"It should compare the rent with the price of the home" is a rough screening ratio, not a correction of the monthly comparison.

"It ignores that rent is tax-deductible" is false for US federal tax on a personal residence.

"Nothing, because equal payments mean equal costs" is the error itself.
--- options
+ Principal is saving, and taxes, upkeep and the down payment's return are missing
- It should compare the rent with the price of the home
- It ignores that rent is tax-deductible
- Nothing, because equal payments mean equal costs
=== q throwing-money-away single mistake
A relative says: "Paying rent is throwing money away. When you buy, every payment builds your own wealth." What is the best reply?
--- explain
Rent buys a year of housing. Owners buy it too, through interest, property tax, insurance, maintenance and the return they give up on their equity. Only the principal part of a mortgage payment builds wealth, and early in a loan it is small. On a $320,000 loan at 6.5% over 30 years, just $3,577 of the first year's $24,271 in payments is principal, about 15%.

Which choice is cheaper depends on the price, the rent, the length of stay and what the renter does with the difference.

"Rent is cheaper than owning in every city" is false in general.

"Buying is right for anyone who can get a mortgage" lets the lender's risk limits stand in for the buyer's own decision.

"Rent is wasted, but so is all spending on housing" gives up the comparison instead of making it.
--- options
+ Owners have unrecoverable costs too, so compare those costs with the rent
- Rent is cheaper than owning in every city
- Buying is right for anyone who can get a mortgage
- Rent is wasted, but so is all spending on housing
--- checks
M = pmt(320000, 0.065 / 12, 360)
rows = amortize(320000, 0.065 / 12, M)[:12]
$3,577 = sum(r[1] for r in rows)
$24,271 = 12 * M
15% = sum(r[1] for r in rows) / (12 * M)
given $320,000 6.5%
=== q unrecoverable-list multiple concept
Which of an owner's payments are unrecoverable costs in a rent-versus-buy comparison? Select all that apply.
--- explain
Ask whether the money leaves something behind that the owner can later sell or spend.

Correct:

- "Mortgage interest" is the price of using the lender's money.
- "Property tax" pays for local services and creates no equity.
- "Routine maintenance" keeps the house from losing value. It does not add to it.

Wrong:

- "Mortgage principal" becomes home equity.
- "The down payment" is equity from the first day. What is unrecoverable is the *return* it could have earned elsewhere, not the sum itself.
--- options
+ Mortgage interest
+ Property tax
+ Routine maintenance
- Mortgage principal
- The down payment
=== q leveraged-equity single compute
A buyer puts 20% down on a home. The price then falls by 10%. Ignoring principal payments and fees, by what percentage has the buyer's equity changed?
--- explain
Use a $400,000 home as an example.

- Equity at the start: 20% × $400,000 = $80,000. Loan: $320,000.
- New price: $360,000. The loan is still $320,000.
- New equity: $40,000, a change of −50%.

A buyer with 20% down holds five times leverage, so a 10% move in price is a 50% move in equity. It works in both directions, which is why houses seem like brilliant investments in rising markets.

"−10%" applies the price change to the equity, which would be right only with no loan.

"−20%" confuses the share paid down with the loss.

"−100%" would need a price fall of 20%.
--- options
+ −50%
- −10%
- −20%
- −100%
--- checks
$80,000 = 0.2 * 400000
$320,000 = 400000 - 80000
$360,000 = 400000 * 0.9
$40,000 = 360000 - 320000
−50% = 40000 / 80000 - 1
50% = 5 * 0.10
20% = 80000 / 400000
100% = (0.2 * 400000) / 80000
given $400,000
=== body-checks
M = pmt(320000, 0.065 / 12, 360)
it = interest(amortize(320000, 0.065 / 12, M)[:12])
given 9% $400,000 $80,000 $320,000 6.5% $1,800 5% 3% 9% $2,400 $200
$20,695 = it
$4,400 = 0.011 * 400000
$4,000 = 0.01 * 400000
$4,000 = 0.05 * 80000
$34,895 = it + 4400 + 1800 + 4000 + 4000
$12,000 = 0.03 * 400000
$22,895 = 34895 - 12000
$1,908 = 22895 / 12
$36,000 = 0.09 * 400000
$1,500 = 36000 / 24
$600 = 36000 / 60
$300 = 36000 / 120
$3,408 = 1908 + 1500
$2,508 = 1908 + 600
$2,208 = 1908 + 300
$2,908 = 34895 / 12
13.9 = 400000 / (2400 * 12)
$28,800 = 2400 * 12
1.1% = 4400 / 400000
1% = 4000 / 400000
$3,208 = 2908 + 300
=== body
## Learning objectives

- List the unrecoverable costs of owning and compare them with rent.
- Include the opportunity cost of the down payment.
- Show how transaction costs depend on the length of stay.
- See how a mortgage magnifies changes in price.

## The invariant

**Layer: universal economics.** Everyone consumes housing. Renters pay for it openly, owners partly in ways that no statement shows. The fair comparison is between *unrecoverable costs*:

- **Renting:** rent plus renters insurance.
- **Owning:** mortgage interest, property tax, homeowners insurance, maintenance, the return given up on the equity, and transaction costs spread over the stay, minus the expected rise in the home's price.

Principal does not belong on the list. It is saving, which the renter can match by investing.

The last item, the change in price, is a forecast. The others are fairly well known. Do the comparison without it first. Then add a modest assumption and see whether the answer depends on it.

A quick screen is the **price-to-rent ratio**, the home's price divided by a year's rent for a similar home. A high ratio favors renting and a low one favors buying. No single cut-off works, because taxes and interest rates differ.

**Layer: behavioral trade-off.** Owning offers stability and control over the place. It also ties a large sum to one building in one local economy, often the same one that provides the job. Renting offers mobility. These preferences are legitimate and can outweigh a few hundred dollars a month. Know the amount before you decide.

## Worked example

A $400,000 home: $80,000 down, $320,000 borrowed at 6.5% for 30 years. A similar home rents for $2,400 a month, so the price-to-rent ratio is $400,000 ÷ $28,800 = 13.9.

| First-year cost of owning | Amount |
|---|---|
| Mortgage interest | $20,695 |
| Property tax, 1.1% | $4,400 |
| Insurance | $1,800 |
| Maintenance, 1% | $4,000 |
| Return given up on $80,000 at 5% | $4,000 |
| Total before price changes | $34,895 |
| Minus assumed price growth of 3% | −$12,000 |
| Net | $22,895, or $1,908 a month |

Now add transaction costs of 9% in total, or $36,000, spread over the stay:

| Stay | Transaction cost per month | Owning, per month | Renting |
|---|---|---|---|
| 2 years | $1,500 | $3,408 | $2,400 |
| 5 years | $600 | $2,508 | $2,400 |
| 10 years | $300 | $2,208 | $2,400 |

With these numbers owning wins only somewhere past the fifth year. Take away the 3% price growth and it costs $2,908 a month before any transaction costs, so renting wins at every horizon shown.

The table uses first-year costs throughout. Over time interest falls and rents tend to rise, which helps long-term owners. A full comparison updates each year.

## Where this shows up today

As of December 2026, listing sites show an estimated monthly payment next to each home. It usually includes principal, interest, taxes and insurance, and leaves out maintenance, transaction costs and the return on the down payment. Online rent-or-buy calculators ask for these. Change the assumed price growth first, since the default often decides the result.

## Pitfalls checklist

- Comparing the rent with the mortgage payment.
- Forgetting maintenance because nothing has broken yet.
- Buying with a stay of two or three years in mind.
- Assuming that the renter spends the difference. The comparison needs both sides to save.
- Emptying the emergency fund for the down payment.

## Key takeaways

- Compare unrecoverable costs: rent against interest, taxes, insurance, upkeep, forgone return and fees, minus expected price growth.
- Principal is saving. The down payment has a cost even though no bill arrives.
- Transaction costs punish short stays, and leverage magnifies every price change.
- Rule of thumb: if you may move within about five years, renting deserves the benefit of the doubt.

## Sources

- Poterba J. "Tax Subsidies to Owner-Occupied Housing: An Asset-Market Approach." *Quarterly Journal of Economics*, 1984 (user cost of housing).
- Himmelberg C, Mayer C, Sinai T. "Assessing High House Prices: Bubbles, Fundamentals and Misperceptions." *Journal of Economic Perspectives*, 2005.
- Consumer Financial Protection Bureau. *Buying a House* guide and Loan Estimate explainer.
