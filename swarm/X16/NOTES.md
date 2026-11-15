# X16 working memory

Status: active. First exact restricted obstruction proved; no candidate.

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
