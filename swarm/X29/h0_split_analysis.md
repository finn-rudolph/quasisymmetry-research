# X29: a cheap split for the h0_1 umbilic slice

Status: **a verified algebraic reduction, not an exclusion**. No nonlinear
solver was run by this helper. The open stage-eleven problem here fixes
(a,h,k,r,t)=(1,0,1,1,1), with W!=0.

## Exact rational first split

`h0_inspect.py` reconstructs the full invariant stage-seven chart over Q,
with only W inverted, using the already audited exporter. Its two residual
polynomials F,G are recorded exactly in `runs/h0_lowQ_inspect.json`.
Their coefficients of the highest remaining variable k5v4 are

    dF/d(k5v4)=-(64/3)(W+2),
    dG/d(k5v4)=64(W+2).

There is no quadratic or higher power of k5v4 in these rows. Therefore
on W+2!=0, G=0 solves k5v4 uniquely and exactly, and F+G/3 supplies the
remaining compatibility equation. This is a reversible affine pivot
only on that expressly localized open set. The component W=-2 must
be handled separately; dividing by W+2 without doing so would lose it.

The special component is not empty at stage seven. With all other
currently free coordinates zero, choose

    W=-2, iv_W=-1/2, k4v1=1, k4v2=-43/3.

Both residuals vanish, and the script reconstructs and verifies every
original stage-seven row exactly over Q. This is a real finite jet
with nonzero strain, not a field or a stage-eleven point.

## What the saved stage-eleven model suggests

`h0_pivots.py` reads the p=32003 final model and first reduces the exact
inverse relation W*iv_W=1. The coefficient census exposes the same
factor W+2 in simple affine pivots for k6v5,k7v5,k8v6,k9v6, in addition
to the stage-seven k5v4 pivot. These high variables have degree one in
the listed rows. Thus localizing W+2 before advancing past stage seven
should avoid carrying at least these five extra variables unreduced.
This is a concrete computational suggestion, not a claim that the
resulting model has been built or solved.

On the exact fiber W=-2, iv_W=-1/2, the saved p=32003 final model reduces
from seventeen active variables,60694 terms,maximum degree ten to
fourteen active variables,17201 terms,maximum degree seven. There are
sixty-four nonzero rows after specialization/reduction. The highest
variable k9v6 disappears, and two immediate scalar-coefficient affine
pivots become available:

* k5v1: coefficient10753 mod32003;
* k7v1: coefficient21771 mod32003.

A constant-affine compaction of this fiber is therefore the most
promising bounded next test; its subsequent solver result would concern
only W=-2. The complementary W+2!=0 computation should instead add an
explicit inverse for W+2 early in the construction and retain its
inverse relation in the output. Together the two cases cover W!=0;
neither alone covers the full slice.

The coefficient census is exact finite-field arithmetic, not a real
positivity argument. No simple sign obstruction or characteristic-zero
stage-eleven incompatibility was identified. The two original solver
timeouts remain undecided until one of these narrower computations or
a different certificate succeeds.

## Files and reproduction

    SW_TIMEOUT=20 SW_MEM_GB=1 swarm/sw run X29 swarm/X29/h0_inspect.py > swarm/X29/runs/h0_lowQ_inspect.txt 2>&1
    SW_TIMEOUT=20 SW_MEM_GB=1 swarm/sw run X29 swarm/X29/h0_pivots.py > swarm/X29/runs/h0_pivot_census.txt 2>&1

Both inspections take under one second on this machine. The first writes
the exact Q stage-seven model and checks its stated real point; the
second only records final-model coefficient and specialization counts.
No external algebra solver is invoked.
