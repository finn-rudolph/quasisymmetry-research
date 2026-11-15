# X19 working memory

Status: FINISHED. See `result.md` for the complete handoff and evidence.
Original k1 rigidity is reduced to exceptional directions but unresolved;
new k²=1/11 resonance proved nonlinearly rigid near the certified seed.
All runs and delegated tasks ended. Only X19 files were written directly;
all computation used `swarm/sw run X19`. No network/packages.

## Read and accepted inputs

Read the protocol, SEARCH_INSTRUCTIONS, mission, vacuum_U_background,
X15/X17 results and theorems, X17 rotational/invariant/spectral/nonlinear
notes, finite-type/structural/tail30 proofs and rational rotation scripts,
and the X15/X17 referee entries. X17's exact stage10/11 quadratic result
is accepted. It excludes nonzero transverse FIRST variations, not
higher-contact branches. The example a(a+s^2)=0 explains that gap.

Target seed: chi=phi+asinh(z/R), K=partial_phi at (3/5,0,4/5).
At L10: n=780, rank J=733, dim N=44, three excess modes. Mixed Hessian
union modulo J has dimension16; all six pure normal monomials remain
independent modulo it. At L11: rank951, dim N47, mixed increment23.

## Current split and reasoning

- Root: exact blow-up matrices and directional mixed ranks. A codimension
  three normal blow-up replaces a by r*w; the strict-transform derivative
  at r=0 is the mixed map H(e_w,TN) plus pure Q(e_w), with projective
  direction w. Need an ACTUAL matching exceptional incidence family, not
  merely the union-rank count, to exclude higher contact.
- Subagent axis_profiles: analytic classification/generalizations of
  exceptional axisymmetric profiles. Own file axis_profiles.md.
- Subagent blowup_geometry: independent codimension-three division proof
  and exact geometric hypotheses. Own file blowup_geometry.md.

## Next actions

Reproduce and extract rational quadratic matrices without writing X17;
measure directional mixed ranks and identify kernel geometry. Seek exact
exceptional incidence strata and audit the blow-up argument. Keep profile
classification separate from finite-jet rigidity and from toroidal fields.

## Round 1 exact arithmetic

`directional.py` independently reassembles every equation over Q, verifies
the seed and three modes, constructs TN by degree-one strain, and reduces
all mixed and pure Hessian columns modulo im J. Outputs
`runs/directional_L10.json` and `_L11.json` retain small quotient matrices.
Both jobs ended normally (11 and22 seconds); no numerical rank thresholds.

- L10: mixed directional rank16 in all nine tested directions; common
  kernel dimension26. The six-family plus5+15 tails accounts for26, but
  projectivizing gives28 versus required30: stage10 argument incomplete.
- L11: common kernel dimension27, matching6+5+16. Directional rank20 for
  e1,e2 and generic mixtures, so required incidence dimension29 matches
 27+P2. Two tested exceptional directions: pure logarithmic e3 rank19;
  zero-base-strain w=(2/3,40/9,1) rank18. Pure Q(w) adds one rank in every
  tested direction. Need universal direction analysis, exact tail-mode
  persistence, and handling of those bad directions before any theorem.

The profile agent has independently symbolically verified a new exceptional
profile chi=phi+k asinh(z/R), k^2=1/11. The exact non-Killing invariant mode
has harmonic contraction (2k/5)(2z^2-R^2); its proof is being written.
This is a symmetric background with infinitesimal modes, NOT a nonlinear
nonsymmetric solution. `profiles_resonance.py` and its JSON contain checks.

Next: L12 directional rank test; prove generic directional rank uniformly;
finish and audit profile classification; use spatial recentering cautiously
if zero-base-strain directions remain special. All runs currently ended.

## Round 2: proved profile classification; nonlinear direction reduction

**LEMMA:** `axis_profiles.md` proves and `axis_profiles_audit.md`
independently audits the complete INVARIANT V(B) classification for
chi=C(phi+k asinh(z/R)), real Ck!=0 on U. Only k²=1 and k²=1/11
have extra invariant modes (three and one respectively). All other k have
only the two axial Killing invariant fields. The proof includes finite-type
justification and generalized dilation modes. This does not classify all
non-invariant modes or arbitrary harmonic profiles. The k²=1/11 example
is an all-order exception inequivalent to X17's family.

`blowup_geometry.md` proves the projective division theorem and constructs
D_L of dimension L+16 preserving all three original modes. At L11 this
proves nonlinear exclusion in open projective cones around the seven
tested rank20 directions, including higher-contact approaches in those
cones. Not yet a complete neighborhood theorem. The triple-kernel locus
inside N_L is exactly D_L near the seed, by the stacked mixed rank.

L12 exact Q: rankJ1207, dimN50, common mixed kernel28, generic tested
directional rank22; pure log21 and zero-base-strain20. Larger stage did
not remove the same two deficiencies. Outputs `_L12` saved, run ended.

New extraction: at L11 imposing delta u=0 on the pure-log mixed kernel
gives dimension3, entirely in the common mixed kernel. Therefore the one
extra pure-log tangent is NOT a new axisymmetric profile at fixed K.
It must involve the remaining Killing parameter (helical pitch). Root
extracting delta K=partial_z to identify its harmonic profile correction.

`secular_rigidity.md` separately proves formal/jointly analytic family
rigidity under full-angle single-valuedness and constant potential
monodromy. This is a global periodicity assumption, absent from the local
mission. It is not used to assert unrestricted local rigidity.

No runs active at this update. Next: exact pitch tangent; uniform mixed
rank locus; nonlinear residual at the remaining logarithmic direction.

## Round 3: audited nonlinear cone theorem and pitch continuation

`theorem.md` now collects proved statements with proof files. Independent
`blowup_audit.md` confirms the incidence construction and division proof.
Thus stage11/12 exclusion in seven certified open normal cones is a LEMMA,
including higher-contact arcs. The full three-extra-kernel locus within
N_L is exactly D_L near the seed (L10,11,12), by exact stacked ranks.

`directional.py` now extracts a symmetric pure-pitch tangent with
delta K=partial_z, potential low part -phi/rho. At L11 it solves the
pure-log mixed compatibility exactly. The profile agent independently
derived an analytic first-order screw/log-mode continuation in
`screw_log.md`; a restricted homogeneous second-order extension fails.
That negative result allows both homogeneous harmonic contraction modes
but not arbitrary logarithmic/nonhomogeneous corrections.

Root's unrestricted finite-jet pitch-curvature column at L11 lies in
span(J,all mixed Hessians,all six pure quadratics), exact rank980 unchanged.
This is not yet a branch or a general obstruction: need its coordinates
modulo the mixed span. Data `runs/pitch_curvature_L11.json`; run ended.

Pencil agent is characterizing all normal rank deficiencies. Exact B-tail
determinant is (a-2c/3)^2+(9/100)(b-40c/9)^2, so its only real projective
zero is the known zero-base-strain point. The other21x18 block is under
bounded exact elimination; early four-minor controls were insufficient.
Only that agent's bounded pencil computation is currently active.

## Round 4: complete rigidity at the NEW rotational resonance

**LEMMA, proved and independently audited:** at k²=1/11 and the rational
Taylor base, Z11=N11 locally, including all higher-contact branches and
actual/formal germs. Full V(B) has dimension7: six Killing+one extra mode.
`resonance_rigidity.md`, `resonance_rigidity_audit.md` contain complete
proofs. D11 dimension27; exact field ranks J953, mixed973, pureaug974.
Nonzero minors at p65521,p100003 plus geometric upper bounds prove the
characteristic-zero ranks over Q(sqrt11). Independent factorial assembly
audits all Jacobian/Hessian columns and four p65521 minors; all pass.
Scripts/data `profiles_resonance_ranks*`, `profiles_resonance_audit*`.
Both computations ended normally.

At original k1, unrestricted finite-jet pure-log/pitch curvature has zero
coordinates modulo all mixed Hessians at BOTH L11 and L12. This test gives
no higher-order obstruction, no branch, and no all-order screw family.

Pencil analysis found an additional real deficient direction, elementary
P2=[23/120:1:0], exact rank19 at L11. A full rational/minor/Hilbert certificate
now reduces all real rank deficiency to log, P2 and zero-base-strain points;
final certificate audit is in progress. Q Singular attempt was stopped
without output; the successful alternative uses exact Q reduction and a
homogeneous Hilbert-degree upper bound certified modp (not naive modular
zero-set extrapolation). Seven-cone theorem remains valid and is being
strengthened by this certificate. Root will make one final bounded P2
profile-curvature test before the final handoff.

## Final round and stopping point

Complete pencil certificate passes: all REAL mixed-rank deficiencies at
original k1 are precisely log, P2 and zero-base-strain. B4 proves every
other direction has rank20, so the audited blow-up excludes all other
higher-contact approaches. CorollaryB5 removes the zero-strain leading
mode for analytic spatial field families by radial dilation, leaving
only purelog orpureP2. It explicitly does not evaluate fully formal spatial
series at displaced numerical points.

The final bounded P2 test (L11) found an additional pure-profile tangent
and solved its first mode correction exactly. The next curvature column,
like log/pitch L11/L12, lies in the enlarged ALL-mixed span and gives no
new obstruction. This quotient may exceed the actually available
correction space: no second correction or nonlinear branch is inferred.
Details `finite_curvature.md`; all exact vectors saved. The remaining
nonlinear one-mode incidence needs a genuinely new reduction. Repeating
the same matrix tests is not a promising closure, so this lane stops
honestly with that gap recorded.

`final_audit.py` passed (17 scripts parsed, all files<2MB, saved exact
quotient ranks checked). Independent newresonance all-column/minor audit
and exact pencil certificate audit passed. No jobs remain active. Final
proof index `theorem.md`; complete evidence/scope/reproduction `result.md`.
