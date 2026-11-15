# X16 working memory

Status: FINISHED, partial mathematical results; honestly stuck on the remaining
general local reductions. No FOUND and no full vacuum rigidity theorem.
All runs ended. Final account: `result.md`; proof index: `theorem.md`.

## Final handoff

The only potentially nonsymmetric two-parameter subgroup in the verified
similarity/affine-potential group is rotation+homothety, and it is excluded
over the reals, even formally on U. All finite polynomial rotation/screw
quotient profiles are excluded. Pure degree-zero homogeneity is rigid.
Translation scaling with zero flux drift is excluded on U by an analytic
logarithm argument. Several smaller homogeneous/logarithmic families are
also rigid or excluded. Every relative-similarity construction in the lane
fails to extend to a regular compact flux surface under the exact hypotheses
of Theorem 9.

General nonzero-drift translation is reduced exactly to a five-variable
rational differential ideal. Its complete closure/real zero set is uncomputed;
the saved generic model has only the first defect and two derivative levels.
The U-localized kappa=1 modular control also timed out at300s/4GB, with no
decision. The Q kappa=0 and unguarded kappa=1 attempts likewise timed out.
These limits are not nonexistence evidence. General nonpolynomial screw,
nonzero-degree homogeneity, spiral and nonconformal logarithmic cases remain
open. A new structural/algebraic idea is needed; no promising bounded next
calculation remains from the work done here.

Final independent checks: parent `check_core.py` passed, homogeneous and
rotation proof identities passed, translation guards passed against raw jets,
and independent polynomial-denominator assembly matched the Frobenius
obstruction exactly (4.1s). `runs/translation_run_status.json` records all
completed runs and `all_translation_jobs_ended=true`. No process was left
running. All direct writes stayed in X16; only the parent used sw sync.

## Scope and protocol

Read in order README, SEARCH_INSTRUCTIONS, MISSION, shared vacuum_U_background;
then X4/X7 results and relevant round-3 referee/report sections. The lane is the
local real analytic vacuum system E: Lap chi=0, div u=0, [u,grad chi]=0,
u.grad chi=1, on U={G!=0, dF wedge dG!=0}. F=|grad chi|^2, G=grad chi.grad F.
The accepted rank-two symmetry diagnostic distinguishes non-Killing u from
magnetic non-symmetry. Local success is not a toroidal equilibrium.

Only X16 files may be written directly. All git/bulletin operations use sw;
Python only via sw run X16; no network or installs. Parent alone syncs.
One heavy run at a time, <=4 GB; no heavy run started.

## Parallel work

- Subagent translation: chi=exp(a z)f(x,y); files translation*.
- Subagent rotation: rotation/screw plus chi scaling; files rotation*.
- Subagent homogeneous: homogeneous and rotation+homothety ODE; files homogeneous*.
- Parent: symmetry algebra, general reduction, proof checking and consolidation.

## Decisions and open work

Use exact reductions first, not another large generic 3D elimination. The
stage-10 count is not an obstruction. Read background claims against referee;
the chi-only equivalence still needs a self-contained verification before use.
Next: derive universal relative-similarity reduction, verify Lie actions and
look for obstructions that apply to several proposed ansatz families.

## Round 2: exact reductions and first obstruction

- `theorem.md` Lemmas 1-4 give a self-contained proof of the potential-only
  system on W!=0; confirm similarity/affine-potential covariance; classify
  potentially nonsymmetric effective 1D/2D subgroups of that symmetry group;
  and give the exact two-variable reduction, including additive logarithmic
  branches. This is not a classification of unrestricted Lie point symmetries.
- `rotation.md` proves no normalized E witness exists for any real k!=0
  harmonic chi=exp(k phi)[A(log r) z+B(log r)]. The fourth-derivative invariant
  determinant forces B proportional A, then A'=-A contradicts A''=-k²A.
  The A=0 branch is excluded by the planar dF wedge dG minor. Proof reviewed
  by parent; exact polynomial identities pass (`rotation_affine.py`, output
  `rotation_affine.txt`). This does not exclude general f(r,z) or screw pitch.
- Homogeneous subagent has a promising complete two-parameter obstruction
  using oscillatory harmonic ODE zeros and constancy of H F/G²; proof pending.
- Translation subagent is deriving the fourth-order T,Q principal symbol and
  finite-type structure. Its `translation_symbol.py` run owns the heavy slot;
  output is in runs/translation_symbol.txt. Also has restricted plane-wave
  obstruction awaiting review.

Next: review homogeneous proof; audit finite-type translation result; pursue
degree-zero/logarithmic homothety and screw special cases if promising.

## Round 3: two-parameter case decided, degree-zero rigidity

- Parent reviewed `homogeneous.md` H2: all real chi=r^m exp(k phi)f(theta),
  k!=0 are excluded, allowing arbitrary witnesses. Formal germs on U are
  excluded as well (harmonic ODE convergence plus rational reconstruction).
  Analytic continuation is used only for a denominator-free scalar identity;
  no global continuation of u is assumed. No finite jet cutoff is claimed.
- H3 proves pure degree-zero homogeneous chi has Killing u on G!=0 (on U,
  witness homogeneity is automatic). Proof uses harmonic sphere coordinates,
  curvature one and a one-dimensional annihilator argument; checked by parent.
- `theorem.md` cross-references these proofs. Together with Lemma 3, H2
  excludes every effective 2D spatial-similarity+affine-chi reduction that
  could avoid Euclidean symmetry, within the specified symmetry group.
- Translation symbol is full rank on a dense real regular locus, but this
  alone is not formal integrability. A smaller exact system in phi=log|f|
  and planar V=chi u is now being checked: Delta phi=-R, div V=1,
  det(grad phi,V)=constant, V(R)=-2R, R=1+|grad phi|².
- Rotation subagent has extended the affine subclass obstruction to nonzero
  screw pitch; proof/check underway. Homogeneous subagent exploring additive
  log branch. No long computation currently pending.

## Round 4: all polynomial screw profiles and global compactness

- `rotation.md` Section 5 now excludes all finite polynomial degrees in the
  screw quotient: chi=exp(k phi)sum A_j(log r)(z-h phi)^j, real k!=0,
  any real h. The highest coefficients exclude h!=0; at h=0 a homogeneous
  quartic with coefficient N(8N+5)>0 excludes every N>=1. N=0 is separate.
  Parent reviewed the recurrence/coefficient argument; exact symbolic-N
  checks and independent N=1 full-determinant check pass.
- `homogeneous.md` H4-H5: additive-log chi has an exact planar Liouville
  reduction; affine or conformal planar witnesses force Killing u. The
  general nonconformal branch remains open; symmetric examples exist.
- `theorem.md` Theorem 9 excludes regular compact flux surfaces for every
  nontrivial relative similarity in this lane (assuming equivariance and
  single-valued regular flux function near the compact surface). For a
  dilation the orbit quotient forces a sphere, contradicting nonvanishing
  tangent B; isometries use zero divergence, unbounded orbits or angular
  monodromy. Independently reviewed by homogeneous subagent. This global
  limitation does not decide local nonsymmetric germs.
- Translation Frobenius computation remains active with SW_TIMEOUT=600;
  raw scalar obstruction has 612 terms, no simple sign/factor conclusion.
  A sparse rewrite and kappa=0 invariant-ideal test are planned after it
  ends. Run output is runs/translation_frobenius.txt; parent will not finish
  until every run has ended. No other heavy job active.

## Round 5: zero-drift translation proved impossible on U

- `translation_kappa_zero.md` contains a complete analytic obstruction for
  chi=exp(z)f(x,y), kappa=partial_z psi=0. Parent derived the first integral
  and logarithmic frame formula; homogeneous subagent independently checked
  and wrote the proof. Flatness gives an impossible rational quadratic in a
  logarithm. No numerical evidence used. Arbitrary witnesses on U are
  covered by uniqueness; formal statement restricted to f(0)!=0.
- `rotation_invariant.md`: exact third-order invariant identity
  2FH-3G²=lambda W for any isometry-scaling E germ, with constant lambda;
  plus one fourth-order equation is equivalent to E. Parent reviewed.
- Translation frame Frobenius run completed, no simple factor of its
  612-term obstruction. A kappa=0 modular derivative-ideal calculation
  stabilizes and contains a positive real polynomial (CLAIM: finite field
  only); a rational standard-basis attempt is now active with a 300s cap.
  Parent's analytic proof is independent of this experiment. A bounded
  kappa=1 modular control is planned; generic kappa remains open.
- Independent second review by rotation subagent passed the translation
  reduction, symbol and exceptional-locus proof, and global compactness.

Remaining promising computation: translation invariant ideals on nonzero
kappa; no general analytic existence result or generic obstruction yet.

## Round 6: final bounded algebra and proof audits

- `check_core.py` independently checks the Kelvin counterexample, the TK0
  integrated frame equations, logarithmic primitive and its nonzero square
  coefficient. All exact checks pass in runs/check_core.txt.
- `homogeneous.md` H6 additionally excludes the bounded m=-1 family
  chi=r^-1[a phi+b log tan(theta/2)+c] on U. Exact determinant leading
  coefficient is 32 U a(a²+b²); a=0 is magnetically axisymmetric and cannot
  have normalized witness on U. Short check ended successfully.
- `theorem.md` Lemma 11 proves any isometry-scaling E germ on U is
  automatically non-Killing/nonmagnetically symmetric; also true for pure
  homogeneous degree m!=0. There is no hidden symmetric coincidence branch
  within those reductions. This is not an existence result.
- Direct Q kappa=0 standard basis timed out at300s. Unguarded kappa=1
  modular basis also timed out at300s. These are undecided, not exclusions.
- New exact guards G/chi³=2J and W/chi^6=4ta L/K were independently
  checked from raw potential jets. A kappa=1 U-localized modular run is now
  active, 300s/4GB. A generic-kappa exact model is saved without running.
  Outcomes/caps tracked in runs/translation_run_status.json.
- Remaining general homogeneous/spiral/log and nonpolynomial screw systems
  have exact reductions but no further credible short proof route. A bounded
  spiral-polynomial leading-term argument fails on monopole-type strata;
  this is a limitation, not a construction or obstruction.
