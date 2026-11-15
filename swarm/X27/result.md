# X27 final result

Status: **finished at a documented partial-result / algebraic impasse**.
The all-component invariant vacuum stage-11 problem and invariant MHS
stage-12 problem remain undecided. No nonsymmetric field, infinite formal
solution, or nested-torus example was constructed. No global stellarator
nonexistence theorem is claimed. All computations and helper runs ended.

## Established results

| Result | Evidence level | Main files |
|---|---|---|
| Complete invariant vacuum second-jet normal form; exact symbol, first-transfer, and genuine-condition counts | LEMMA, written characteristic-zero proofs, independent audit | `invariant_algebra.md`, `invariant_algebra_audit.md` |
| Entire normalized generic invariant vacuum Z6 chart is rational and smooth of dimension20 | LEMMA, exact over Q; all original equations checked identically; independent two-prime checks | `invariant_algebra.md` Sec7, `inv_all_a_rational_check.py`, `runs/inv_all_a_rational_audit.json` |
| No invariant stage11 completion over a radius1e-12 box in the LOW sixth jet around M18's certified center; all levels7..11 free | CLAIM, validated Arb interval certificate with a proved structural rank bound | `theorem.md` Sec2, `lowjet_certificate.py`, `lowjet_audit.md`, `runs/lowjet_certificate.json` |
| Closed regular QS axis with smooth nonvanishing extended witness has nowhere-zero curvature; F cannot be constant along a crossing symmetry line | LEMMA, written C2/ODE proof | `degenerate_geometry.md` LemmaA, `geometry_audit.md` |
| dG is nonzero at the axis if the witness-flux transverse Hessian is invertible; a globally Killing vacuum witness is impossible if it is definite | LEMMA, written proofs with EXTRA axis hypotheses | `degenerate_geometry.md` LemmasB/C, `geometry_audit.md` |
| Exact invariant pressure second jet, parity counts, and full real first-transfer rank split, including a total-pressure-critical stratum | LEMMA, written proofs and full symbolic basis checks | `pressure_analysis.md`, `pressure_transfer_check.py`, `pressure_audit.md` |
| Rank-two, nonzero-normalized-strain invariant pressure Z6 jet on that extra stratum | Exact-Q finite-jet certificate; all original equations vanish | `pressure_beta0_jet.py`, `runs/pressure_beta0_Z6.json` |
| One fixed vacuum second-jet slice has no W!=0 stage11 point over algebraic closures of F32003 and F32009 | CLAIM, exact finite-field Groebner computations at two primes; no Q/R inference | `runs/inv_loc_p32003_L11_msolve*`, `runs/inv_loc_p32009_L11_msolve*` |

## Precise algebraic scope

Vacuum normalization is B0=e_z, u0=(0,a,1), with

    Hess chi=[[0,h,k],[h,0,0],[k,0,0]],
    Du=[[0,r,ah+k],[t,0,0],[-ah-k,0,0]].

The sole strain entry is s=(r+t)/2. At stage3,
gradF=2k e_x, gradG=(0,g,-ag), W=2kg. Rank two therefore means
k*g!=0; it does not imply a!=0 on the fixed line. The symbol/transfer
proofs use a!=0. The exact rational Z6 chart normalizes k=1 and
localizes a*h*s*W!=0, with twenty free coordinates. Its excluded
a=0, k=0, h=0, s=0, W=0 strata are not silently removed from the
overall problem.

The interval exclusion is stronger than failure of one arbitrary
high-degree tail: all coefficients above level6 are unrestricted.
The affine high matrix has396 columns and a universal eleven-dimensional
kernel from its top two levels, hence rank<=385. A386-by386 augmented
minor is interval-separated from zero. The first-jet independence guard
is also certified. Radius1e-10 is inconclusive with this minor.
This excludes a neighborhood of M18's point, not all of its continued
branch and not other stage10 components.

For the finite-field exclusions, the fixed slice is exactly
(a,h,k,r,t)=(1,1,1,1,1), W!=0. Its stage11 model has33 residual
polynomials in8 active variables, plus W*ivW-1. msolve's exact sparse
algorithm returns unit ideal `[1]` at both primes (84/91 seconds).
The exact-Q model was also exported, but direct-Q Singular/slimgb
timed out after180 seconds without a decision. Modular unit ideals
alone do not prove characteristic-zero emptiness.

## Degenerate geometry: what survives

With B nonzero on a closed axis, a smooth nonzero witness u=hB there,
[u,B]=0, u(F)=0, and gradp=0 on the axis, h and F are constant and
gradF satisfies a homogeneous ODE along the axis. A zero would force
zero curvature everywhere, contradicting closure. This excludes the
F-constant symmetry-line alternative without a Morse-axis assumption.

Excluding the dG-zero alternative additionally needs an invertible
transverse Hessian of the particular flux psi defined by B cross u.
The task's bare continuously nested smooth tori do not establish that
hypothesis. Under it, a prospective invariant stage11 exclusion would
leave **zero strain along each crossing symmetry line**. No propagation
from this one-dimensional zero set to an open region was proved.
Analyticity alone does not supply such propagation; an explicit degenerate
vacuum-witness example illustrates the failure.

For a definite transverse flux Hessian, a globally Killing vacuum
witness is impossible. At a zero-strain axis point, definiteness instead
requires nonzero local witness twist. Thus the line-zero-strain branch
cannot be disposed of merely by calling it already symmetric.
Without the extra flux nondegeneracy, dG=0 along the line remains an
additional unresolved possibility. Zero-field axes and witnesses not
smoothly nonvanishing at the axis are outside these geometric lemmas.

## Pressure result and limit

On B0=e_z, dp0=e_x, C0=c!=0, let beta=partial_x(p+F/2), and let t
be the sole component of X24's normalized strain (not raw sym Du).
For m=L-4>=2, invariant first-transfer rank is

    beta!=0: floor((m+1)/2)+indicator(t!=0),
    beta=0: indicator(A12+A21!=0)+indicator(t!=0).

The extra beta=0 stratum survives through stage6 over Q with
gradF=(-2,0,0), gradG=(0,4,4), t=-1. It therefore cannot be discarded
by a rank-two or nonzero-strain guard. No stage11 or stage12 point was
constructed there. Under the smooth nonzero-witness axis assumptions,
grad(p+F/2)=F0 curvature is nonzero at the axis, so beta=0 cannot fill
an entire sufficiently small crossing-line interval. This geometric
qualification does not eliminate its finite-jet components elsewhere.
The pressure C0=0 and dp0=0 charts are not classified here.

## Exact models saved; why the lane stopped

`inv_model.py` and `inv_all_a.py` use exact symbol solves and only
explicitly invertible pivots. Their metadata lists each localization.
The generic all-a computation hit its chosen expansion cap after
stage7 (726871 reconstruction terms); it did not reach stage8 or10.
The separate umbilic h=0 chart reached a stage9 compatibility model
over F32003:22 residual equations,19 active variables, degree<=18,
127847 terms, plus3 inverse relations. No higher-stage decision follows.
All model chunks are below2MB.

The fixed-slice constraints remaining after safe linear elimination
are nonlinear in every genuine low variable; no further affine pivot
or sign-definite obstruction was identified. The general models grow
substantially before the requested stages. The missing line-strain
propagation argument is a separate mathematical obstruction to the
global conclusion, even if finite-jet exclusion were supplied.
These are reasons for an honest stop, not evidence of nonexistence.

Useful next work would require a compressed exact nonlinear core or
a new real algebraic identity, treatment of the separate umbilic and
degenerate-axis strata, and a proof or counterexample for rank-two
line-zero-strain propagation. Repeating the earlier unguarded
continuation or interpreting the dimension count as emptiness is
not justified.

Proof index: `theorem.md`. Commands and arithmetic cautions:
`reproduce.md`. Working history: `NOTES.md`.
