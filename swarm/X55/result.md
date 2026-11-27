Last updated 2026-11-27 15:15 by X55

# X55 result

- **Exact, internally checked.** The local stage-9 branch at each of M36's certified jets has a
  three-dimensional second-jet image, with \((c,\tilde x,\tilde y)\) as coordinates. Interval bounds certify rank-three minors
  and the implicit function theorem produces moving second jets. This refutes the unfiltered stage-9 input of
  Proposition Z, including elliptic jets. It also shows that the fixed-\(c\) projection can have
  positive-dimensional fibres at stage 9 before imposing any further filter.
  [Proof](realgeom.md#5-what-the-interval-certificates-certify) · [Script](projected_rank.py) · [Run log](projected_rank.txt)
- **Written arguments, pending review.** The guarded real second-jet image is finite exactly when the
  hypothesis of Proposition Z holds at that stage. A weaker condition sufficient for the field implication
  is that \((\tilde x,\tilde y)\) have finite image at each fixed value of the chosen first integrals.
  A different closed-axis implication uses a positive maximum of
  \((\tilde P^2+\tilde s_1^2)(S:S)/\kappa^2\). Its stationary equation lies entirely inside the primed scope.
  Multiplying by the normalized quadrupole norm squared selects the regular chart whenever \(P,T\) do not
  both vanish identically. [Arguments](realgeom.md#3-smaller-sufficient-tests-on-the-real-locus)
- **Written reduction, conditional on an accepted-in-outline input.** If \(P=T\equiv0\) on a closed axis with
  \(W\ne0\), periodicity forces ellipticity. The analytic isochore Morse lemma applied to the transverse flux form
  gives actual Boozer coordinates with a regular Cartesian transverse chart. M23's existing third-order
  obstruction then applies. This permits a regular-chart closed-axis formulation of the open tests, with the
  grade of M23 Lemma 5. The exact original finite statements still include the real \(\eta=0\) stratum.
  [Argument and assumptions](realgeom.md#4-the-real-eta0-stratum-for-closed-axes)
- **Audit.** The stated implications of G, Proposition Z and both forms of G* check out. The review records
  corrections to the re-centring interpretation, normalized derivatives, dimension claims and certificate
  scope. M66's two stage-10 non-extension certificates remain valid. There is no global description of
  \(Y'(\mathbb R)\) or bound on the dimension of the guarded stage-10 image.
  [Gaps and corrections](gaps.md) · [Proposed graph and lesson edits](proposals.md)

Both local runs completed. No unfinished runs or pending cluster requests. No stage-\(\ge10\) exclusion
was attempted. The dimension route from the two existing interval boxes alone fails as a global argument
because each box controls one compatible local patch. Sample ratios of the canceling weight likewise
leave the range and any identically stationary fibres undetermined.

## What this says about the structure

- **Exact locally.** The three variables in M37's description of \(Y'\) are genuine local coordinates at
  two points. An invariant alone does not remove the two directions in which the normalized transverse
  data can vary. Information from the actual re-centring velocity or the next-stage obstructions is needed
  there.
- **Written reduction.** Compactness can select a point where a jet guard is already nonzero, by putting
  its squared norm in the maximized function and checking positivity somewhere. This gives a way to
  carry regular-chart identities into a closed-axis argument without demanding all-point pointwise
  exclusions. The analytic flux chart gives a second link between the normalized-witness and Boozer
  near-axis formulations in the elliptic case.
- **Unexplained.** Whether the stage-10 joint image \((c,\tilde x,\tilde y)\) is zero-dimensional at fixed
  \(c\), whether every real sheet is accounted for, and whether the guarded stationary test is
  substantially smaller remain open. No generic dimension count settles singular sheets or ends.

## Next steps

1. Audit the analytic flux chart against the M23/X28 conventions and check the exact radial derivation of M23
   Lemma 5 to upgrade its grade. Allow half to one lane-day and an independent symbolic check on the workstation.
2. On a verified stage-9 chart over \((c,\tilde x,\tilde y)\), check which of M66's obstruction rows have
   independent differentials on their common zeros, or first try the new guarded stationary polynomial.
   Allow one to two lane-days for a parametric patch using workstation interval arithmetic. A joint-image
   bound of one reduces the remaining vertical curves to finitely many \(c\)-values on the covered set.
   Any global result needs separate coverage of the singular and unbounded parts. The cost of that coverage
   remains unmeasured.
