# X186 · Can the angular rigidity theorem allow every isodynamic flux surface?

Read `rules/LANE.md` and `rules/COMMON.md`. Repository research lane,
Astra xhigh, cores 0–1, 2 GB locally and cluster access, 5 hours.
Requested directly by the user. Use this lane for mathematics only.

## Question

Take exactly the smooth filling and scalar MHD hypotheses of
[9bf982ee](../../knowledge/graph/9bf982ee.md), including regular nested
flux tori, the closed embedded magnetic axis, and pressure constant on
each torus, possibly constant everywhere. On **each** regular torus
assume joint Boozer angles and
\[
  |B|=b_s(M_s\vartheta-N_s\varphi)
\]
for a primitive integer pair and a periodic function, **allowing the
function to be constant**. All choices can be made separately on
each torus. Can we still conclude that the axis is circular and
one Euclidean rotation group preserves the field and every prescribed
torus? What follows for helicity on the nonconstant tori?

Work on the full smooth theorem, including arbitrary closed sets of
isodynamic levels, with nonisolated points, entire intervals, and
infinite transverse flatness. Assess the user's opposite-normal-rays
argument for a wholly isodynamic field and for accumulation at the
axis. The main difficulty may be an interior frontier. A phase on a
constant-strength torus has no distinguished slope. Failure of phase
uniqueness alone says nothing conclusive about rotation.

## Starting points

Check [347df7d1](../../knowledge/graph/347df7d1.md),
[cb833b77](../../knowledge/graph/cb833b77.md), [M181](../M181/REVIEW.md),
[M186](../M186/REVIEW.md) and [22ddbfcd](../../knowledge/graph/22ddbfcd.md).
Distinguish two versions for the paper. If one common primitive line is
given on the nonconstant tori, independently verify or correct the
suggested continuation through arbitrary isodynamic sets. Then address
the surface-by-surface version above, including possible changes or
unbounded sequences of primitive directions. Treat the common-line
case as a milestone. Pursue independent geometric approaches as useful.
Do not impose analyticity, nonzero pressure gradient or shear in the
target theorem.

Give a proof or genuine counterexample with complete hypotheses and
citations to checked inputs. Failing that, isolate the sharp remaining
step and give the strongest rigorous partial theorem. In your report
propose concise publishable wording for what can actually be claimed.
Keep the current Lean statements and previous results untouched.
