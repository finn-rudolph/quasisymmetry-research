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
