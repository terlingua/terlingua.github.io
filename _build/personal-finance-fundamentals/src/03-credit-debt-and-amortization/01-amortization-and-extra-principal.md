title: Amortization and Extra Principal
=== q payment-formula single compute
A $300,000 mortgage at a fixed 6% a year is repaid in 360 equal monthly payments. What is the payment for principal and interest, to the nearest dollar?
--- explain
The payment is the amount whose present value, over all payments, equals the loan: M = `P * i / (1 - (1 + i)^-n)`.

- i = 6% ÷ 12 = 0.005 and n = 360.
- 1.005^-360 = 0.166042.
- M = $300,000 × 0.005 ÷ (1 − 0.166042) = $1,500 ÷ 0.833958 = $1,799.

"$833" is $300,000 ÷ 360, a loan with no interest.

"$1,500" is the first month's interest alone. Paying only that would never reduce the debt.

"$2,333" adds the first month's interest to $833 of principal. That is the first payment of a loan with equal *principal* payments, whose payment falls over time.
--- options
+ $1,799
- $833
- $1,500
- $2,333
--- checks
0.005 = 0.06 / 12
0.166042 = 1.005 ** -360
0.833958 = 1 - 1.005 ** -360
$1,500 = 300000 * 0.005
$1,799 = pmt(300000, 0.005, 360)
$833 = 300000 / 360
$2,333 = 1500 + 300000 / 360
given 1.005
=== q first-payment-split single compute
A $300,000 loan at 6% a year (0.5% a month) has a monthly payment of $1,798.65. How much of the *first* payment reduces the debt?
--- explain
Each month, interest is charged on the balance first, and the rest of the payment is principal.

- Interest: 0.5% × $300,000 = $1,500.00.
- Principal: $1,798.65 − $1,500.00 = $298.65.
- New balance: $299,701.35.

Next month's interest is 0.5% of the smaller balance, $1,498.51, so slightly more goes to principal.

"$1,500.00" is the interest part.

"$899.33" splits the payment in half, as if interest and principal were equal.

"$833.33" is $300,000 ÷ 360, the principal payment of a loan without interest.
--- options
+ $298.65
- $1,500.00
- $899.33
- $833.33
--- checks
$1,500.00 = 300000 * 0.005
$298.65 = 1798.65 - 1500
$299,701.35 = 300000 - 298.65
$1,498.51 = 299701.35 * 0.005
$899.33 = 1798.65 / 2
$833.33 = 300000 / 360
=== q why-early-interest-is-heavy single concept
Why is most of an early mortgage payment interest, even though the payment never changes?
--- explain
Interest each month equals the monthly rate times the balance owed. The balance is largest at the start, so the interest share is too. Principal is whatever is left of a constant payment, and it grows as the balance shrinks. No separate decision by the lender is involved.

"Lenders arrange the schedule so that they collect their profit first" is a common belief. The rate is the same in every month. A borrower who repays everything after five years has paid interest only on what was owed during those five years.

"The interest rate is higher in the early years of a fixed-rate loan" contradicts the word fixed.

"Early payments are applied to interest that will be charged in later years" is false for a standard amortizing loan. Interest is charged month by month and is not prepaid.
--- options
+ Interest is the rate times the balance, and the balance starts large
- Lenders arrange the schedule so that they collect their profit first
- The interest rate is higher in the early years of a fixed-rate loan
- Early payments are applied to interest that will be charged in later years
=== q biweekly-program-pitch single mistake
A company offers to "unlock biweekly payments" on your mortgage for a $400 setup fee. You would pay half the monthly amount every two weeks. It promises large interest savings. What is the pitch hiding?
--- explain
There are 52 weeks in a year, so biweekly half-payments come to 26 halves, or 13 full monthly payments instead of 12. The savings come from one extra payment a year going to principal.

You can do the same thing for free by adding one-twelfth of the payment to principal each month. On a $300,000 loan at 6% over 30 years, $149.89 extra a month saves about $73,665 of interest and ends the loan 65 months early. The savings are real. The fee buys nothing. Ask the servicer to apply extra money to principal and check the next statement.

"Biweekly payments raise the interest rate slightly" is false. The rate is set by the loan contract.

"Biweekly payments save nothing at all" goes too far. The 13th payment does save interest.

"The savings come from the bank compounding interest less often" is not the mechanism. Standard US mortgages compute interest monthly either way.
--- options
+ The savings come from one extra payment a year, which you can make for free
- Biweekly payments raise the interest rate slightly
- Biweekly payments save nothing at all
- The savings come from the bank compounding interest less often
--- checks
M = pmt(300000, 0.005, 360)
$149.89 = M / 12
given $300,000 6%
base = amortize(300000, 0.005, M)
x = amortize(300000, 0.005, M, M / 12)
$73,665 = interest(base) - interest(x)
assert len(base) - len(x) == 65 and 26 / 2 == 13
=== q fifteen-versus-thirty single compute
A $300,000 loan at 6% costs $1,798.65 a month over 30 years or $2,531.57 a month over 15 years. How much less total interest does the 15-year loan cost, to the nearest thousand dollars?
--- explain
Total interest = all payments − the amount borrowed.

- 30 years: 360 × $1,798.65 − $300,000 = $347,514.
- 15 years: 180 × $2,531.57 − $300,000 = $155,683.
- Difference: $191,831, about $192,000.

The payment rises by $732.92, or 41%, while the interest falls by more than half. In practice a 15-year loan often has a lower rate too, which widens the gap.

"$348,000" is the interest on the 30-year loan alone.

"$156,000" is the interest on the 15-year loan alone.

"$174,000" assumes that half the time means half the interest. The balance also falls faster, so the saving is larger than half.
--- options
+ About $192,000
- About $348,000
- About $156,000
- About $174,000
--- checks
$347,514 = 360 * 1798.65 - 300000
$155,683 = 180 * 2531.57 - 300000
$191,831 = 347514 - 155683
$192,000 = round(191831, -3)
$348,000 = round(347514, -3)
$156,000 = round(155683, -3)
$174,000 = round(347514 / 2, -3)
$732.92 = 2531.57 - 1798.65
41% = 732.92 / 1798.65
assert abs(pmt(300000, 0.005, 180) - 2531.57) < 0.005
=== q extra-principal-effects multiple concept
A borrower with a fixed-rate amortizing mortgage pays extra principal. Which statements are correct for a standard US loan? Select all that apply.
--- explain
Correct:

- "The loan ends sooner, while the required monthly payment stays the same": the extra lowers the balance, so more of every later payment is principal and the last payment comes earlier.
- "An extra $100 in the first year saves more interest than an extra $100 in year twenty": the early dollar avoids interest for more months.

Wrong:

- "Next month's required payment goes down" is false unless the lender agrees to recalculate the payment, which is called recasting.
- "The interest rate on the remaining balance goes down" is false. The rate is fixed. Less interest is charged because less is owed.
- "The extra money can be taken back out at any time" is false. It is now home equity, and reaching it takes a sale or a new loan.
--- options
+ The loan ends sooner, while the required monthly payment stays the same
+ An extra $100 in the first year saves more interest than an extra $100 in year twenty
- Next month's required payment goes down
- The interest rate on the remaining balance goes down
- The extra money can be taken back out at any time
--- checks
given $100
=== body-checks
M = pmt(300000, 0.005, 360)
base = amortize(300000, 0.005, M)
Y = lambda y: base[(y - 1) * 12: y * 12]
given $300,000 6% $1,798.65 $100
assert abs(M - 1798.65) < 0.005
$17,900 = sum(r[0] for r in Y(1))
$3,684 = sum(r[1] for r in Y(1))
$296,316 = Y(1)[-1][2]
$15,270 = sum(r[0] for r in Y(10))
$6,313 = sum(r[1] for r in Y(10))
$251,057 = Y(10)[-1][2]
$10,097 = sum(r[0] for r in Y(20))
$11,486 = sum(r[1] for r in Y(20))
$162,011 = Y(20)[-1][2]
$685 = sum(r[0] for r in Y(30))
$20,898 = sum(r[1] for r in Y(30))
$0 = Y(30)[-1][2]
assert next(k for k, r in enumerate(base, 1) if r[1] > r[0]) == 223
$347,515 = interest(base)
=== body
## Learning objectives

- Compute a fixed loan payment from its present value.
- Split any payment into interest and principal.
- Quantify what extra principal and a shorter term save.
- Recognize paid services that sell what a borrower can do for free.

## The invariant

**Layer: universal math.** A fixed-payment loan is the present value of an annuity seen from the lender's side. For principal P, monthly rate i and n payments:

`M = P * i / (1 - (1 + i)^-n)`

Every month follows the same two steps:

1. Interest = i × balance.
2. Principal = M − interest, and the balance falls by that amount.

The whole schedule comes from these two lines. Early payments are mostly interest because the balance is large, late ones mostly principal because it is small. Interest is charged only on what is still owed, never in advance.

It follows that an extra dollar of principal stops i dollars of interest in every remaining month. Prepaying therefore earns a return equal to the loan's rate, compounded, for as long as the loan would have lasted.

## Worked example

A $300,000 loan at 6% for 30 years has a payment of $1,798.65. Four of its years look like this:

| Year | Interest paid | Principal paid | Balance at year end |
|---|---|---|---|
| 1 | $17,900 | $3,684 | $296,316 |
| 10 | $15,270 | $6,313 | $251,057 |
| 20 | $10,097 | $11,486 | $162,011 |
| 30 | $685 | $20,898 | $0 |

Principal does not exceed interest in a monthly payment until month 223, well into year 19. Total interest over the life of the loan is $347,515, more than the amount borrowed.

Now add a fixed extra amount to principal every month:

```python
def schedule(balance, i, payment):
    months = total_interest = 0
    while balance > 0.005:
        interest = balance * i
        balance -= min(balance, payment - interest)
        total_interest += interest
        months += 1
    return months, total_interest

P, i, n = 300_000, 0.06 / 12, 360
M = P * i / (1 - (1 + i) ** -n)
base_months, base_interest = schedule(P, i, M)
for extra in (0, 100, 200, 500):
    months, interest = schedule(P, i, M + extra)
    print(f"extra {extra:3d}: {months} months, interest {interest:,.0f}, saved {base_interest - interest:,.0f}")
```

Output:

```bash
extra   0: 360 months, interest 347,515, saved 0
extra 100: 313 months, interest 294,168, saved 53,346
extra 200: 279 months, interest 256,341, saved 91,173
extra 500: 212 months, interest 187,220, saved 160,295
```

The first $100 saves the most per dollar. Whether prepaying is the *best* use of the money is a separate question, taken up at the end of this chapter.

## Where this shows up today

As of December 2026, mortgage servicers in the US generally accept extra principal through their websites, and most new home loans carry no prepayment penalty. Penalties are still possible on some loans, so read the note. Label the money "apply to principal". Otherwise a servicer may treat it as an early payment of next month's bill, which saves little.

## Pitfalls checklist

- Comparing loans by monthly payment and ignoring the total interest and the term.
- Paying a company for a biweekly plan.
- Sending extra money without saying that it is for principal.
- Prepaying a mortgage while carrying card debt at three times the rate.
- Believing that interest was "paid upfront" and that selling early therefore wastes it.

## Key takeaways

- Payment: `P * i / (1 - (1 + i)^-n)`. Interest first, principal is the rest.
- Early payments are interest-heavy because the balance is high, not because of a trick.
- Extra principal earns the loan's interest rate, and it works best early.
- Rule of thumb: one-twelfth of a payment added each month equals the "biweekly" plan, at no cost.

## Sources

- Consumer Financial Protection Bureau. *How does paying down a mortgage work?* and guidance on extra principal and biweekly payment programs (Ask CFPB).
- Brealey R, Myers S, Allen F. *Principles of Corporate Finance*. McGraw-Hill (annuities and amortizing loans).
