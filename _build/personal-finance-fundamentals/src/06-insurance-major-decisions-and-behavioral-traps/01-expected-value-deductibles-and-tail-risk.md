title: Expected Value, Deductibles and Tail Risk
=== q negative-ev-premium single compute
A policy costs $420 a year and covers a loss of $15,000 that has a 2% yearly chance of happening. On average, how much more does the policyholder pay each year than the policy pays out?
--- explain
- Expected payout: 2% × $15,000 = $300 a year.
- Premium: $420.
- Average cost of being insured: $420 − $300 = $120 a year.

This is normal. The insurer has staff, claims costs and capital to pay for, so the average customer pays in more than comes back. The $120 is the price of not having to face the $15,000 alone.

"$300" is the expected payout.

"$14,580" subtracts the premium from the loss. That is the result in the one year in fifty when the loss happens.

"$0, because premiums are set equal to expected losses" describes an insurer that could not pay its own bills.
--- options
+ $120
- $300
- $14,580
- $0, because premiums are set equal to expected losses
--- checks
$300 = 0.02 * 15000
$120 = 420 - 300
$14,580 = 15000 - 420
$0 = 0
=== q deductible-breakeven single compute
Raising a car policy's deductible from $500 to $2,000 lowers the premium by $240 a year. Ignoring claims smaller than $2,000, below what yearly probability of a claim does the higher deductible pay off on average?
--- explain
A claim would cost the driver $2,000 − $500 = $1,500 more. The higher deductible pays off on average while

p × $1,500 is less than $240, that is, while p is below $240 ÷ $1,500 = 16%.

A driver with a claim every ten years (10% a year) saves $240 and expects to lose $150. The condition is having $2,000 available on the day of the accident. Without it, the higher deductible is a gamble and not a saving.

"12%" divides by the new deductible instead of the difference between the two.

"48%" divides by the old deductible, $500.

"6%" inverts the fraction: $1,500 ÷ $240 is about 6, a number of *years* and not a percentage.
--- options
+ 16%
- 12%
- 48%
- 6%
--- checks
$1,500 = 2000 - 500
16% = 240 / 1500
$150 = 0.10 * 1500
12% = 240 / 2000
48% = 240 / 500
6% = round(1500 / 240) / 100
given 10%
=== q why-insure single concept
If insurance costs more than it pays out on average, why is it still rational to insure a house against fire?
--- explain
Averages describe an insurer with a million houses. A household has one. Losing it could mean bankruptcy or decades of lost savings, and nothing in later good years makes up for that. Paying a small, certain cost to remove a small chance of ruin is sensible even at a negative expected value, because the last dollars a family has are worth far more to it than the dollars it spends on premiums.

"Because the policy is likely to pay out more than it costs over a lifetime" is false for the average owner, by the argument in the question.

"Because premiums are an investment that builds value" confuses insurance with saving. A fire policy pays nothing back if there is no fire.

"Because fires are more common than people think" would be a reason to question the premium. It is not the reason why insuring at a fair or slightly unfair price makes sense.
--- options
+ Because the loss would be ruinous, and avoiding ruin is worth more than the average cost
- Because the policy is likely to pay out more than it costs over a lifetime
- Because premiums are an investment that builds value
- Because fires are more common than people think
=== q extended-warranty single mistake
At the checkout: "Add a 3-year warranty to your $700 laptop for just $129. A repair could cost you the full $700!" Suppose there is a 5% chance a year of a covered failure, and each failure costs $700. What does the pitch leave out?
--- explain
- Expected cost of failures: 3 × 5% × $700 = $105, less than the $129 price.
- The worst case, buying a new laptop for $700, is unpleasant and not ruinous.

Both tests fail. The price is above the expected loss, and the loss is one that a household with an emergency fund can absorb. Manufacturer warranties, consumer law and some credit cards may already cover part of the risk. A buyer who declines every such offer and saves the money comes out ahead on average.

"That a repair never costs as much as the laptop" is not known, and the assumption grants the seller the worst case.

"That warranties are illegal on electronics" is false.

"That a 5% yearly chance means a 5% chance over three years" is a slip, but it is not the seller's. Over three years the chance is close to 14%.
--- options
+ That the price exceeds the expected cost of a loss the buyer could afford
- That a repair never costs as much as the laptop
- That warranties are illegal on electronics
- That a 5% yearly chance means a 5% chance over three years
--- checks
$105 = 3 * 0.05 * 700
14% = 1 - 0.95 ** 3
=== q insure-or-self-insure multiple scenario
A household has $25,000 in savings and a good income. Which risks should it transfer to an insurer and not carry itself? Select all that apply.
--- explain
Ask how large the loss could be compared with what the household can absorb. Frequency matters less.

Correct:

- "Being held liable for injuring someone in a car accident" can cost hundreds of thousands of dollars.
- "Being unable to work for years because of illness" can cost most of a lifetime's earnings.

Wrong:

- "A cracked phone screen" is annoying and affordable.
- "A suitcase lost on a flight" is limited in value, and the airline is often responsible for part of it.
- "A $400 plumbing repair" is routine upkeep. Insuring it means paying an insurer to process a predictable bill.
--- options
+ Being held liable for injuring someone in a car accident
+ Being unable to work for years because of illness
- A cracked phone screen
- A suitcase lost on a flight
- A $400 plumbing repair
--- checks
given $400
=== q plan-worst-case single compute
Health plan L costs $2,400 a year in premiums and has an out-of-pocket maximum of $6,000. Plan H costs $6,000 in premiums and has an out-of-pocket maximum of $2,500. Counting premiums, which plan costs less in a year without any care and which in a very bad year with covered, in-network care?
--- explain
- No care: L costs $2,400, H costs $6,000.
- Very bad year: L costs $2,400 + $6,000 = $8,400. H costs $6,000 + $2,500 = $8,500.

Plan L is cheaper at both ends. The "better" plan costs $3,600 more in premiums to lower the maximum by $3,500. This does not hold for every pair of plans, but it happens often enough that the sum is worth doing. In between, compare a few typical bills.

"L without care, H in a very bad year" compares only the out-of-pocket maximums in the second case and forgets the premiums.

"H in both cases" assumes that the plan with the higher premium must be the better deal.

"H without care, L in a very bad year" has both comparisons reversed.
--- options
+ L in both cases
- L without care, H in a very bad year
- H in both cases
- H without care, L in a very bad year
--- checks
$8,400 = 2400 + 6000
$8,500 = 6000 + 2500
$3,600 = 6000 - 2400
$3,500 = 6000 - 2500
=== body-checks
cost = lambda bill, prem, ded, cap: prem + min(min(bill, ded) + max(0, bill - ded) * 0.2, cap)
L = lambda b: cost(b, 2400, 3000, 6000)
H = lambda b: cost(b, 6000, 500, 2500)
$0 = 0
$2,400 = L(0)
$6,000 = H(0)
$4,400 = L(2000)
$6,800 = H(2000)
$6,800 = L(10000)
$8,400 = H(10000)
$8,400 = L(60000)
$8,500 = H(60000)
given $2,000 $10,000 $60,000 $3,000 $500 20% $2,500 $300,000 $30,000
$750 = 300000 / 400
$3,600 = 6000 - 2400
given $12,000 $24,000 $8,700 $17,400
=== body
## Learning objectives

- Compute the expected value of a policy and explain why it is negative.
- Find the claim probability at which a higher deductible pays off.
- Separate affordable losses from ruinous ones.
- Compare health plans by total cost across good and bad years.

## The invariant

**Layer: universal math.** The expected value of a policy is

probability × payout − premium

For the average buyer this is below zero, because premiums must cover claims *plus* the insurer's costs. Insurance is therefore not a way to come out ahead. If a policy looks like a winning bet, either your risk is higher than average or you have missed an exclusion.

**Layer: universal economics.** The expected value leaves out what a loss does to you. A 1 in 400 yearly chance of losing a $300,000 house costs $750 a year on average, but nobody lives through an average. They lose nothing, or they lose everything. Since a dollar matters more when you have few left, removing the chance of ruin is worth more than its expected cost. This gives a two-part rule:

- **Transfer** risks that are rare and too large to absorb.
- **Keep** risks that are small enough to pay from savings, through high deductibles and by declining small policies.

**Layer: behavioral trade-off.** People tend to do the reverse. They insure phones and flights, which are vivid and small, and go without disability or adequate liability cover, which are dull and enormous. They choose low deductibles to avoid a rare annoyance and pay for that every year.

## Worked example

Two health plans, both paying in full after the out-of-pocket maximum is reached:

- Plan L: premium $2,400, deductible $3,000, then 20% of costs, maximum $6,000.
- Plan H: premium $6,000, deductible $500, then 20% of costs, maximum $2,500.

| Medical bills in the year | Total cost, plan L | Total cost, plan H |
|---|---|---|
| $0 | $2,400 | $6,000 |
| $2,000 | $4,400 | $6,800 |
| $10,000 | $6,800 | $8,400 |
| $60,000 | $8,400 | $8,500 |

Plan L costs less in every row. Its deductible looks frightening and its premium makes up for it. The $3,600 of premium saved each year is certain, and the extra out-of-pocket cost is only possible. The one thing that can break the argument is cash: someone who could not find $3,000 in February should count that as a real cost of plan L.

The table changes with the numbers, so build it for your own options. Employers' contributions, networks and drug lists matter too.

## Where this shows up today

As of December 2026, US rules cap in-network out-of-pocket costs for most plans in 2027 at $12,000 for an individual and $24,000 for a family, although some bronze plans may go higher. Plans that qualify for an HSA have lower caps, $8,700 and $17,400. These are ceilings. Your plan's own maximum is printed in its Summary of Benefits and Coverage, and it is the number to build the worst case on.

## Pitfalls checklist

- Comparing health plans by premium or by deductible alone.
- Buying warranties and small policies while missing disability or liability cover.
- Setting a deductible higher than the cash you could find within a day.
- Filing small claims that raise future premiums by more than they pay.
- Judging last year's insurance as wasted because nothing happened.

## Key takeaways

- Insurance has a negative expected value on purpose. Buy it against ruin.
- A higher deductible pays off if the claim probability is below premium saved ÷ extra deductible.
- Compare plans by premium + likely costs, in a good year and in the worst one.
- Rule of thumb: if you could pay for the loss from savings without changing your plans, do not insure it.

## Sources

- Bernoulli D. "Exposition of a New Theory on the Measurement of Risk." 1738; English translation in *Econometrica*, 1954.
- Sydnor J. "(Over)insuring Modest Risks." *American Economic Journal: Applied Economics*, 2010.
- HealthCare.gov. [Out-of-pocket maximum/limit](https://www.healthcare.gov/glossary/out-of-pocket-maximum-limit/).
- Internal Revenue Service. [Rev. Proc. 2026-24](https://www.irs.gov/pub/irs-drop/rp-26-24.pdf) (HSA-eligible plan limits for 2027).
