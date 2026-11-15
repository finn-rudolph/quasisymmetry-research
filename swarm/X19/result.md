# X19 result: two exceptional rotational resonances; rigidity at one,
# a precise higher-contact reduction at the other

Lane finished at a mathematical impasse on the original k²=1 decision.
All runs and delegated tasks ended. There is no FOUND and no nonsymmetric
vacuum germ or compact toroidal equilibrium. The original local rigidity
question is narrowed substantially but not settled.

## Established results and evidence

**LEMMA, written proof plus exact Q and a proved modular Hilbert bound.**
At X17's original seed chi=phi+asinh(z/R), the stage11 directional mixed
rank is20 in every real projective normal direction except precisely

    log: [0:0:1], P2: [23/120:1:0],
    zero base strain: [2/3:40/9:1],

whose ranks are19,19,18. A projective division/implicit-function proof
excludes ALL higher-contact branches approaching any other direction.
For jointly analytic field families, or formal parameter families with
analytic spatial coefficients, a radial recentering also excludes the
zero-strain leading mode. Only pure log or pure P2 can be the first
non-Killing mode of those families. This is not an entire-neighborhood
rigidity theorem and does not assert the recentering argument for wholly
formal spatial series.

Proof: `blowup_geometry.md`, Theorems B1/B4 and Corollary B5;
initial geometry audit: `blowup_audit.md`. The rank certificate uses25
exact rational minors, exact Q verification of four distinct complex
points, and a homogeneous Hilbert-function bound at p32003 to prove
there are no other projective common zeros. It does NOT infer rational
zeros merely from modular zeros. Reproducer: `pencil_certificate.py`;
`runs/pencil_certificate.json`, `pencil_hilbert.txt`,
`pencil_verify_candidate.txt`, `pencil_point_check.txt`.

**LEMMA, written geometry and exact Q ranks.** Near the original seed,
at L10,11,12 the locus inside N_L retaining all three extra normal kernel
directions is exactly the constructed exceptional tail family D_L,
dimensionL+16. It combines the known six-dimensional symmetric family,
five level-(L-1) tails and all L+5 top symbol directions. This classifies
the triple-kernel stratum, not the one-mode or two-mode strata.
Proof: `blowup_geometry.md`, B2/B3. Data: `directional.py` and
`runs/directional_L10.json`, `_L11.json`, `_L12.json`.

**LEMMA, analytic hand proof and independent audit.** X17's exceptional
six-parameter family is not exhaustive: the new family

    chi=C[phi+k asinh(z/R)],  C!=0, k²=1/11

has an explicit analytic non-Killing mode on U, with nonzero base strain.
Every R_L fails there. Its invariant |B|²|K|²=12/11 differs from the old
family's2. Within the entire real angular family Ck!=0, rotation-invariant
extra modes occur exactly at k²=1 (three) or k²=1/11 (one); otherwise the
invariant sector contains only two axial Killing fields. The proof handles
generalized dilation modes and the finite-type hypothesis explicitly.
Proof/audit: `axis_profiles.md`, `axis_profiles_audit.md`; exact symbolic
check: `profiles_resonance.py`, `runs/profiles_resonance.json`.

**LEMMA, COMPLETE nonlinear rigidity at the NEW resonance.** At either
real k with k²=1/11, centered at (3/5,0,4/5), Z11=N11 in an ambient
neighborhood. Nearby actual and formal solution germs are Killing,
including branches with arbitrarily high contact. The full V(B) at this
seed, including non-invariant modes, is six Killing fields plus the one
displayed mode.

Proof: `resonance_rigidity.md`; independent audit:
`resonance_rigidity_audit.md`. Exact ranks over Q(sqrt11) are953 for J11,
973 after mixed columns,974 after the pure quadratic column. Nonzero
minors at p65521 and100003 supply lower bounds, and the persistent
27-dimensional singular family supplies the matching upper bounds.
The divided zero set has dimension48-21=27, closing the IFT argument.
`profiles_resonance_ranks.py` saves all minor indices, determinants and
hashes. `profiles_resonance_audit.py` independently reconstructs every
Jacobian/Hessian column from factorial formulas and reproduces all four
p65521 determinants. Both runs passed. This certifies the stated seed
neighborhoods, not every parameter value of the new family.

**LEMMA under an additional global hypothesis.** On a full angular
cylinder, single-valued magnetic fields and constant potential monodromy
exclude all three original non-Killing modes by angular averaging.
Formal-parameter and jointly analytic-parameter family rigidity then
follow. `secular_rigidity.md` states every assumption; this global
periodicity is unavailable in the unrestricted local-germ problem.

## Negative and inconclusive work

- Exact finite pitch-curvature tests at original k1, L11/L12, and an
  axisymmetric P2 profile test at L11 give zero modulo the enlarged mixed
  Hessian span. They yield no additional obstruction and do not certify
  even a second mode correction, much less a nonlinear branch.
  `finite_curvature.md` spells out this limitation; exact vectors are in
  `runs/pitch_curvature_L11.json`, `_L12.json`, `p2_curvature_L11.json`.
- `screw_log.md` gives an exact first-order pitch continuation of the log
  mode, but excludes its homogeneous second-order continuation even with
  both homogeneous harmonic contraction corrections. Log-radial/general
  corrections remain open. Independent check: `screw_log_audit.md`.
- Restricted logR and spheroidal fixed-contraction attempts failed;
  scope and outputs are recorded in `axis_profiles.md`. These do not
  exclude their whole profile families.
- Direct Q Groebner elimination of the pencil minors was interrupted
  without a conclusion. The successful Hilbert-bound proof above replaces
  it; the interrupted run is not evidence of nonexistence.

No floating-point claims or approximate zeros are used in any theorem.
Finite jets are not fields.

## Open step and stopping reason

The original k²=1 nonlinear local decision remains open at its logarithmic
and elementary P2 directions; finite-stage zero-strain branches are also
not excluded unless they come from the specified analytic field families.
The complete classification of arbitrary harmonic axisymmetric profiles,
including all non-invariant modes, remains open. Nothing here settles the
far-from-symmetry vacuum stage10 problem or the compact toroidal search.

The present route reaches a specific impasse: the exact first mixed maps
and all six normal quadratics leave two genuine special mode directions,
and the tested next curvature projection supplies no new restriction.
Repeating the same ranks at higher stages would not decide their nonlinear
incidence. A new reduced higher-order ideal or exact mode-preserving family
is needed. There is no currently certified candidate branch to continue.

Best next work: resolve the one-mode incidence near pure log (helical
pitch) and P2 (axisymmetric profile drift), retaining the full reduced
equations rather than quotienting by every mixed image. The saved exact
vectors and pencil provide starting data. The new k²=1/11 family is already
rigid near the certified seed and need not be searched again there.

## Reproduction and final checks

Run only through `swarm/sw run X19`, as in each script's header. The main
commands are `directional.py --level 11`, `pencil_analyze.py`,
`pencil_minors.py`, `pencil_certificate.py`,
`profiles_resonance_ranks.py`, `profiles_resonance_audit.py`, and
`final_audit.py`. Redirect any long run into X19/runs and poll to completion.

`runs/final_audit.json` passes: all17 Python scripts parse, every artifact
is below2MB, saved quotient ranks and certificate dimensions agree.
All heavy jobs ended before this result was written. Only X19 files were
edited directly; all git/bulletin operations used `swarm/sw`.
