title: Revolving Credit and Minimum Payments
=== q daily-rate-charge single compute
A card has a 21.9% APR and charges interest on the average daily balance using APR ÷ 365 per day. The average daily balance over a 30-day billing cycle is $1,500 and there is no grace period in effect. What is the interest for the cycle?
--- explain
- Daily periodic rate: 21.9% ÷ 365 = 0.06%.
- One day of interest: 0.0006 × $1,500 = $0.90.
- 30 days: 30 × $0.90 = $27.00.

Issuers that compound daily would charge a few cents more, since each day's interest joins the balance.

"$27.38" uses one-twelfth of the APR. A 30-day cycle is slightly shorter than one-twelfth of a year.

"$328.50" is a full year of interest, 21.9% × $1,500.

"$0.90" is a single day.
--- options
+ $27.00
- $27.38
- $328.50
- $0.90
--- checks
0.06% = 0.219 / 365
0.0006 = 0.219 / 365
$0.90 = 0.0006 * 1500
$27.00 = 30 * 0.0006 * 1500
$27.38 = 1500 * 0.219 / 12
$328.50 = 1500 * 0.219
=== q grace-period single concept
A cardholder uses a typical US card only for purchases and currently carries no balance. Which habit avoids all purchase interest?
--- explain
A grace period is the time between the end of a billing cycle and the due date. On cards that offer one, purchases cost no interest if the *full statement balance* is paid by the due date. If any part is left unpaid, the grace period is usually lost: the remainder accrues interest, and so do new purchases, from the day each is made.

"Paying at least the minimum by the due date" keeps the account in good standing and avoids a late fee. It does not stop interest on the rest.

"Paying half of the statement balance early" still leaves a balance, however early the payment arrives.

"Keeping the balance below 30% of the credit limit" affects a credit score, not interest.
--- options
+ Paying the full statement balance by the due date
- Paying at least the minimum by the due date
- Paying half of the statement balance early
- Keeping the balance below 30% of the credit limit
--- checks
given 30%
=== q fixed-payment-payoff single compute
A $6,000 card balance accrues 2% a month. No new purchases are made and $200 is paid every month. How many months until it is gone? Use n = −ln(1 − iB/P) ÷ ln(1 + i) and round up.
--- explain
- iB/P = 0.02 × $6,000 ÷ $200 = 0.60.
- n = −ln(1 − 0.60) ÷ ln(1.02) = 0.916291 ÷ 0.019803 = 46.3, so 47 payments, the last one smaller.

Of the first $200, $120 is interest and only $80 reduces the debt. That is why it takes much longer than the balance suggests.

"30 months" is $6,000 ÷ $200 and ignores interest.

"38 months" adds one year of simple interest at 24% and divides: $7,440 ÷ $200 = 37.2.

"82 months" is the answer for $150 a month. The last $50 of payment cuts the time by almost three years.
--- options
+ 47 months
- 30 months
- 38 months
- 82 months
--- checks
0.60 = 0.02 * 6000 / 200
0.916291 = -ln(0.4)
0.019803 = ln(1.02)
46.3 = months_to_pay(6000, 0.02, 200)
assert len(amortize(6000, 0.02, 200)) == 47 and len(amortize(6000, 0.02, 150)) == 82 and 6000 / 200 == 30
$120 = 0.02 * 6000
$80 = 200 - 120
$7,440 = 6000 * 1.24
37.2 = 7440 / 200
24% = 0.02 * 12
$150 = 200 - 50
given 1.02 $50 0.02
=== q carry-a-balance-myth single mistake
A colleague advises: "Never pay your card in full. Leave a small balance each month, so the bank reports activity and your credit score grows." What is wrong with this?
--- explain
Issuers usually report the balance shown on the statement, whether or not you pay it in full afterwards. Using the card and paying the whole statement balance on time therefore reports both activity and on-time payment. Leaving part of it unpaid adds interest, usually ends the grace period, and raises reported balances. The Consumer Financial Protection Bureau lists this advice among common credit myths.

"Card activity is never reported to credit bureaus" is false. Most issuers report every month.

"Only the balance carried on store cards counts" invents a distinction that scoring models do not make.

"The advice works, but only for balances above $1,000" is false. Interest paid is not an input that raises a score at any balance.
--- options
+ A card paid in full each month already reports activity, so the interest buys nothing
- Card activity is never reported to credit bureaus
- Only the balance carried on store cards counts
- The advice works, but only for balances above $1,000
--- checks
given $1,000
=== q payment-below-interest single compute
A borrower owes $8,000 at 2% a month and pays $150 a month. What is the balance after the first month, and what does it show?
--- explain
- Interest: 2% × $8,000 = $160.
- Balance: $8,000 + $160 − $150 = $8,010.

The payment does not cover the interest, so the debt grows even though every payment is made. This is negative amortization. Any fixed payment at or below i × balance never clears a debt.

"$7,850, so the debt is shrinking" subtracts the payment and forgets the interest.

"$8,160, because the payment covers only fees" adds the interest and ignores the payment.

"$8,000, because interest and payment cancel out" would need a payment of exactly $160.
--- options
+ $8,010, so the debt is growing
- $7,850, so the debt is shrinking
- $8,160, because the payment covers only fees
- $8,000, because interest and payment cancel out
--- checks
$160 = 0.02 * 8000
$8,010 = 8000 + 160 - 150
$7,850 = 8000 - 150
$8,160 = 8000 + 160
=== q utilization-true-statements multiple concept
Credit utilization is the share of revolving credit limits that is reported as used. Which statements about it are correct? Select all that apply.
--- explain
Correct:

- "Reported balances of $2,400 on limits of $12,000 give 20% utilization": $2,400 ÷ $12,000 = 20%.
- "Paying a balance down before the statement closes can lower it": the issuer usually reports the statement balance, so an earlier payment means a smaller number is reported.

Wrong:

- "Closing an unused card lowers it" has the direction reversed. The limit disappears and the balances stay. Closing a card with a $6,000 limit would raise utilization here to 40%.
- "It compares card balances with monthly income" describes a different ratio. Income is not part of a credit report's balances and limits.
- "It stays high for years after the balances are paid off" is false for scores that use current balances. The ratio falls when the lower balance is reported.
--- options
+ Reported balances of $2,400 on limits of $12,000 give 20% utilization
+ Paying a balance down before the statement closes can lower it
- Closing an unused card lowers it
- It compares card balances with monthly income
- It stays high for years after the balances are paid off
--- checks
20% = 2400 / 12000
40% = 2400 / (12000 - 6000)
given $2,400 $12,000 $6,000
=== body-checks
mm, mi = minimum_payments(6000, 0.24)
assert mm == 219
$10,442 = mi
$180 = 0.02 * 6000 + 0.01 * 6000
assert len(amortize(6000, 0.02, 180)) == 56 and len(amortize(6000, 0.02, 250)) == 34
$3,987 = interest(amortize(6000, 0.02, 180))
$2,256 = interest(amortize(6000, 0.02, 250))
$6,455 = mi - interest(amortize(6000, 0.02, 180))
given $6,000 24% 1% 2% 0% $35 $250 22.36%
assert 3 < ln(2) / 0.2236 < 3.2
18.25 = 219 / 12
4.7 = 56 / 12
2.8 = 34 / 12
=== body
## Learning objectives

- Turn an APR into a daily rate and a monthly charge.
- Explain the grace period and how it is lost.
- Show why minimum payments stretch a debt over decades.
- Separate what builds a credit score from what only costs interest.

## The invariant

**Layer: universal math.** Revolving credit has no fixed schedule. Each cycle:

new balance = old balance + interest + purchases − payments

If the monthly rate is i and the payment P stays constant, a balance B is cleared in `-ln(1 - i * B / P) / ln(1 + i)` months, provided that P is larger than i × B. If it is not, the debt never ends.

A *minimum* payment is different. It is computed from the balance, so it shrinks as the balance shrinks. The debt decays by a small percentage a month and approaches zero very slowly.

**Layer: jurisdiction-specific rule.** In the US most cards give purchases a grace period, although the law does not require one. Pay the full statement balance by the due date and purchases cost no interest. Pay less, and you usually lose the grace period on new purchases as well. Cash advances usually have no grace period. US statements must show how long the balance would last if you paid only the minimum, and what monthly payment would clear it in three years.

## Worked example

A $6,000 balance at 24% APR (2% a month), with no new purchases. The minimum is 1% of the balance plus that month's interest, and at least $35.

| Strategy | First payment | Time to zero | Total interest |
|---|---|---|---|
| Pay only the minimum | $180 | 219 months (18.25 years) | $10,442 |
| Keep paying $180 | $180 | 56 months (4.7 years) | $3,987 |
| Pay $250 | $250 | 34 months (2.8 years) | $2,256 |

The first two rows start with the *same* payment. The only difference is that one borrower lets the payment shrink with the minimum and the other does not. That decision, which costs nothing extra in the first month, saves $6,455 and more than thirteen years.

The minimum is not a recommendation. It is the smallest payment the issuer will accept without calling the account late.

## Where this shows up today

As of December 2026, the latest Federal Reserve G.19 release (December 7, 2026) shows an average rate of 22.36% on credit-card accounts that were charged interest in the third quarter of 2026. At that level a balance left alone doubles in a little over three years. A card paid in full every month can carry the same APR and cost nothing, so the rate matters only to those who carry a balance.

## Pitfalls checklist

- Letting autopay cover the minimum and calling the bill paid.
- Carrying a balance "to build credit".
- Buying new things on a card that already carries a balance, and losing the grace period on them.
- Taking a cash advance as if it were a purchase.
- Using a 0% transfer without a plan to finish before the rate jumps, and ignoring the transfer fee.

## Key takeaways

- Monthly interest is about APR ÷ 12 × balance, computed daily.
- Pay the full statement balance and the APR does not matter.
- If you cannot, fix the payment in dollars. Never let it shrink with the minimum.
- Rule of thumb: on-time payments and low reported balances build a score. Interest does not.

## Sources

- Board of Governors of the Federal Reserve System. [G.19 Consumer Credit](https://www.federalreserve.gov/releases/g19/20261207/), release of December 7, 2026 (accounts assessed interest).
- Consumer Financial Protection Bureau. [What is a grace period for a credit card?](https://www.consumerfinance.gov/ask-cfpb/what-is-a-grace-period-en-47/) (Ask CFPB).
- Consumer Financial Protection Bureau. Regulation Z, 12 CFR 1026.7 (minimum payment disclosures) and common credit score myths.
