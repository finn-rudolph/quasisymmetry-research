# Next cheap check on L=0: third transfer of the extra direction

This records the rationale for a remaining local avenue. The exact
one-column implementation is `extra_third_on_divisor.py`; its bounded
execution is coordinated by the lane root. No result is assumed here.

## Why it is smaller than the full nonlinear core

On L=0, Theorem DT gives an additional constant leading vector v_n in
the second-transfer kernel for n=6,7,8. The n=8 vector is a removable
terminal fiber at stage ten. After the already proved pressure elimination,
the remaining effective L=0 core contains 23 low coordinates, one level-six
extra direction, and one level-seven extra direction. Their next transfers
are therefore the obvious remaining affine simplifications to examine.

The level-(n+3) linearized rows have coefficient weight at most n+2. A
leading level-n direction has weight n-1, leaving at most three for its
background coefficient. Thus only the fourth jet is needed for this
third-generation map. A product of two genuinely free level-three
coefficients would have original weight four, so the unfactored linear
operator is linear in the third- and fourth-jet coefficients. After
substituting the exact low chart, ordinary quadratic dependence on the
third-jet chart parameters can appear. No nonlinear high-jet construction
through stage ten is required.

The full Z5 linearized operator in `pressure_fourth.py` can safely be reused
for either calculation, keeping all parameters until independence of k5
is verified. Its earlier truncation to Z3 would be insufficient here.

## A precise one-column construction

For n=6 and n=7 separately:

1. Impose a=4b+42 in the full low chart. Form the constant leading symbol
   direction K_n*J_n*v_n using the direct bases and the explicit v_n of
   Theorem DT.
2. Solve its first response at n+1 with the constant symbol right inverse.
3. At n+2, its complete compatibility lies in the first-transfer image
   from K_(n+1), because v_n is in the second-transfer kernel on L=0.
   Use that constant first-transfer matrix to select a compensating
   K_(n+1) direction, then solve the full n+2 symbol response. Verify all
   linearized rows through n+2 exactly.
4. Compute the full forcing at n+3 and apply the complete Ccal map.
   Quotient first by the constant first-transfer image from K_(n+2),
   then by the rank-five second-transfer image of J_(n+1) on L=0.
   Its known selected five-minor is a nonzero constant, so these quotient
   operations are polynomial and add no guard.

For n=6 this produces 21-(8+5)=8 quotient coefficients at stage nine.
For n=7 it produces 28-(9+5)=14 quotient coefficients at stage ten.
The pressure direction at n is already known to extend this far, so the
computed column tests precisely the remaining extra leading direction
modulo all later freedom at that generation.

This is a plausible short exact calculation: one column at each of two
levels, fixed symbol solves, and constant-minor quotients. It does not
require the expanded inhomogeneous stage-ten equations that exhausted the
workstation. Whether the final coefficients simplify to W, a constant,
or a new fourth-jet divisor is currently unknown.

## How a result could be used safely

- A nonzero constant coefficient, or a coefficient equal to a nonzero
  constant times a power of W, permits elimination on the existing W!=0
  branch without introducing a new guard.
- A new nonconstant coefficient permits elimination only on its nonzero
  chart. Its common-zero branch must remain in the problem. The gcd of
  a column alone does not exclude higher-codimension common zeros.
- The n=6 third-transfer map can eliminate the level-six extra coordinate
  at stage nine if a permitted pivot exists; the n=7 map can eliminate the
  remaining level-seven extra coordinate at stage ten. At most this gives
  two further affine eliminations from the proved 25-coordinate,
  29-equation L=0 presentation, yielding 23 coordinates and 27 equations.
  These counts are conditional on those new exact pivot checks.
- Regardless of such eliminations, the full high block cannot regain
  rank769 on L=0: the 27 guaranteed tails in Corollary PD remain. The
  distinction between eliminating a coordinate in a chosen effective
  presentation and eliminating all intrinsic high-kernel freedom is
  essential.

## Resolved outcome

Both exact-Q columns were computed in under three seconds total. No
individual coefficient is a constant-times-W power, but constant row
combinations give -7680 for n6 and 53760 for n7. A further constant row
combination separates the n7 extra column from the completed n6 pressure
column, producing the diagonal matrix diag(-9600,53760). Thus all three
remaining high coordinates can be eliminated with constant pivots and
the L=0 presentation reduces to23 low variables and27 equations.

The complete proof, including exact quotient conventions and the
pointwise rank768/tail675 consequence, is
`extra_third_on_divisor_theorem.md`. The symbolic output is
`runs/extra_third_L0_Q_n{6,7}.*`. No ambient finite-type conclusion onL0
is inferred, and the remaining nonlinear low system is undecided.
