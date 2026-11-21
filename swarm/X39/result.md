Last updated 2026-11-21 15:10 by X39 (Codex)

# X39 result: the frozen tower, moving affine classes, and the crossing

The resumed exploration adds an all-stage canonical formula, a sliding-fibre
proof, an effective finite presentation, a sharp failure of constant-operator
closure on h=s, and explicit moving connections with an exact obstruction to
extending the prescribed image over the full low-jet base. **It does not prove
(AX)(i), over the reals or over the complexes.**

Evidence is exact computation or hand proof, **unrefereed**. Separate internal
agents read and rederived the new hand arguments; this is not a formal referee
grade and changes no knowledge-graph status. Parameter samples remain CLAIMs
about general parameters. No computation or cluster request remains pending.

## 1. Moving connection and the nonlinear limitation

`moving_audit.md` gives the full construction, hypotheses and case table. For
an affine extension A(y)t+b(y)=0 of constant rank, choose a pivot block
U=A[P,J], put H=A[N,J]U^-1 and use the Schur residual

    c=b_N-H b_P,       Lambda=[-H,I].

This constructs a rational quotient connection. On the affine solution locus,
its intrinsic total derivative is

    Vc=Lambda(Vb+(VA)t).

The frozen calculation omits (VA)t. Differentiating the left-kernel basis
contributes (V Lambda)b, which need not vanish when only [b]=0. Earlier equations
Bt+d=0 also require [B1 t+d1]=0 in coker B0. Moreover the physical velocity must
project through the fibre before it becomes a quotient flow. These are complete
linear-algebra arguments, unrefereed, not assumptions of integrability.

For M63's actual five stage-10 functions, an explicit complement gives

    Gamma=-2 d(h+2s) E_54,
    nabla f5=df5-2 d(h+2s) f4,

and the other components df_i. The source corrections are explicit in §1b.
This chosen connection is flat; optional flatness proves no physical constraint.

An analytic symbol frame off a=0 also exists. Its divided difference extends
to M63's K direction and satisfies, including normalization,

    partial_a(pi_z T K_a)|0 = pi_z Gen2 G_(n-1).

One apparent singular top transfer is therefore absorbed by an older generation.
It does not regularize the complete moving image.

**Exact image-specialization counterexample on the compatible four-jet base.**
`moving_triangular.py` constructs analytic rational-a backgrounds satisfying all
equations through level four, then computes the complete high kernel over Q(a).
Saturation over Q[a]_(a) gives the intrinsic limiting image:

| crossing labels h,g,s | stage | crossing image | limiting image | span of both |
|---|---:|---:|---:|---:|
| 2,3,5 | 9 | 7 | 7 | 8 |
| 2,3,5 | 10 | 7 | 7 | 8 |
| 4,3,-5 (5h+4s=0) | 10 | 7 | 7 | 8 |
| 2,3,0 | 10 | 7 | 7 | 7 |

Pure y^4 z at stage9 and x y^4 z at stage10 belong to the generic limiting
image but not to the crossing CF image. Thus the prescribed images do not
extend as a continuous rank-seven subbundle over **all** compatible four-jets.
Equality of ranks was insufficient. The P=0 control shows that removing the
first frozen defect does not remove this transverse jump.

The complete off-cross Schur matrices H(a), H(0), H'(0) are printed in the logs.
For the generic stage10 family they have the particularly simple form

    H(a)=H0+u(a) ell,     ell=(0,0,0,1,0,-8,2),
    u(a)=(a(1+a^2)/3,-a^2,-a,a^2/2,-a^3/10)^T/(8a^2+a+8).

Here H0 has only entry (row2,column6)=-1, in the logged pivot order. The full
motion is a rank-one graph correction, driven by the single affine residual
ell*b_P. In particular H'(0)=(1,0,-3,0,0)^T ell/24. The actual derivative is
`b_N'-H b_P'-H' b_P`. This extends a connection for the limiting image, which
is different from the prescribed crossing image. The s=0 control has matching
images and a different nonzero rank-one affine correction.

The exact triangular counts also show that, on the tested nonzero-s families,
no older X0 coordinate survives off a=0: the kernel consists of the top symbol
and three completed preceding-level directions. That explains the loss of two
crossing fibre directions. Two-jet-only dependence of the whole off-cross image
is suggested by the small H(a), but has not been proved for general parameters.

Evidence: `runs/moving_triangular.txt`, `moving_triangular_L10.txt`,
`moving_triangular_P0.txt`, `moving_triangular_s0.txt`, `moving_chart_L10.txt`.
The complete-symbol and saturation proofs were checked internally. These are
**not stage-9 solution families and not physical line trajectories**. Off a=0,
g labels the input two-jet coefficient r=h-g/2; it is not asserted to equal a
constant line-normalized g. The conclusion is a concrete exact example,
unrefereed, not an all-parameter moving theorem.

**Line versus axis.** Physical line motion has a'(0)=(g-4h+4s)/2 and normally
exits a=0. Axis re-centring exits invariant parity and uses the full odd
stage-9 linearized system on M63's specified vector; M40's two-coordinate
projection is weaker. `moving_audit.md` compares the raw Cartan identities,
normalizing-frame terms, second affine derivatives and M64's row-frame change.

**Full real (AX)(i).** The required assertion excludes every real invariant
stage-10 jet with g s!=0, including h=0, with no sign restriction on the flux
Hessian and no deletion of either special plane. On hgs!=0 it remains absence
of real common zeros of the five complete affine consistency functions on the
real stage-9 cover. Restricting the moving blocks to that cover, transporting
the affine source and proving projectability requires the lower nonlinear
equations omitted by the frozen image. No identity here makes those common
zeros impossible. The h=0 fibre is still separate. This is exactly where the
connection construction stops and restates the common-zero problem. An
all-order formal/analytic nonexistence theorem would not itself settle the
finite stage10 assertion.

## 2. All-stage CF and fibre exhaustion

CF in `structure.md` is now an **exact indeterminate-degree identity**.
`allstage_symbolic.py` works over

    Q(i)(N)[h,g,s, all free invariant 3/4-jet coefficients], N=L-3.

It constructs both high responses by an explicit constant-symbol right inverse,
kills the intermediate obstruction by a stream, and checks every equation and
every coefficient of all five image columns. Polynomiality, invariant parity,
real gauge coefficients and possible degree poles are checked. Inverse poles
are only N=-1,0,1,2; normalizing X0 also excludes N=3, outside L>=9. No degree
interpolation is used. `runs/allstage_symbolic.txt` ends with ALL SYMBOLIC N
CANONICAL IDENTITIES PASS. Earlier independent Cartesian checks through stage17
are cross-checks, not the reason for the all-stage quantifier.

`allstage_work.md` gives the written construction and separate fibre argument.
For every L>=9 and hg!=0, fix levels <=L-4 and assume the stage-(L-1) fibre is
nonempty. Modulo the unrestricted top symbol, that affine fibre has exactly
five directions: four at level L-2 and F_(L-3)=(2h+s)G-s SH with its completion.
Successive transfers prove this at every stage, including s=0 and s=Omega0=0.
The N=5 second-generation boundary needed at L=9 is justified explicitly.
h=0 is excluded. This is the sliding projection Z_(L-1)->Z_(L-4), not all later
fibres over one fixed six-jet.

Consequently the frozen derivative identities are all-stage statements on
hgs!=0 whenever both source and target stages are >=9. With P=5h+4s and
v=g-4h+4s:

- x/xx lose one dimension exactly when Pv!=0;
- yy loses one exactly when P!=0;
- yz/zz always transfer;
- the generic sum of individually admissible pure-derivative lifts keeps
  missing a direction, witnessed by z(x^2+y^2)Re(x+iy)^m.

The initial fifth-functional defect remains `4300800 h^2 s^2 P v`; the other
four stage10 functionals transfer. The prior six-generator count allowed
cancellation of individually inadmissible lifts, so it was not a module theorem.
Neither its failure nor CF proves infinitely many nonlinear constraints.

## 3. Finite presentation, and sharp failure on h=s

For a frozen low jet with hgs(h-s)!=0, set

    Q=g d_xx+v d_yy, R=(d_xx+d_yy)^2, Z=d_zz.

`finite_presentation.md` proves that the CF annihilator tail L>=9 has a
homogeneous presentation over k[Q,R,Z] with **generators through stage14 and
relations through stage16**. It uses a free rank-eight ambient module, an
image quotient free of rank eight over k[Q], and two commuting 4-by-4 action
matrices for each parity. This is a bounded finite construction recipe, not
merely Noetherian existence. The generator bound persists after adding yz;
no corresponding relation bound over the larger ring is claimed.

The exact model check at (h,g,s,alpha)=(2,3,5,7) therefore certifies **14 minimal
generators**, or **12 with yz**, for all stages of that sample, arising at
stages9--12. The no-new-generator checks at stages13--14 plus the bound suffice;
checks through30 are extra verification. Those minimal counts are not asserted
for every parameter; the degree bound is uniform on its stated chart.

On **h=s, hg!=0**, failure is stronger than a bad denominator. The final section
of `allstage_work.md` identifies the full constant-coefficient stabilizer as

    {P : P(xi,eta,0) is in k+(xi^2+eta^2)k[xi,eta^2]}.

The frozen tower is **not finitely generated over this maximal algebra**, hence
not over any preserving constant-coefficient operator algebra. Its zeta^1
projection is eta^2 b A, with A=k[xi,eta^2], b=xi^2+eta^2. This is isomorphic
to A over k+bA, and A/bA is infinite-dimensional k[xi]. The proof includes the
general homogeneous-operator defect and was independently rederived. Another
constant quartic cannot repair this stratum. Moving or degree-dependent
operators and nonlinear closure remain possible.

The earlier s=0 three-seed model at stages7,9,11 remains in `structure.md` §4b.
Its continuation below L=9 has not been identified with every actual low-stage
PDE fibre here; the all-stage proof does not upgrade that separate issue.

## 4. Meaning and project history of the two planes

`plane_audit.md` compares AX(i), (ii-a), (ii-b), CORE10, M31, M46 and M64.

- h=s is the known stage9 degree-drop/escape plane leading to M46's cusp z5.
  It is not a CORE10 guard. It makes Hess_perp psi=diag(-v/2,-g/2)=-g I/2,
  a circular quadratic section. The mixed operator is exactly
  -2 cofactor(Hess_perp psi):Hess_perp, becoming g Delta_2 there. This explains
  the operator degeneration, but not causally the cusp escape.
- No earlier named 5h+4s plane was found. In M37's conformal geometry it is
  exactly 9 zeta'=5 R_d(zeta) at the crossing. This characterizes the ratio5/9
  without deriving why it enters transfer. Its nonlinear stage9 exceptional-set
  meaning remains unknown; the moving control rules out interpreting the first
  cancellation as full transverse flatness.
- On s=0 both planes reduce to h=0, distinct from nonzero-h lines 8h+g=0 and
  16h+g=0. M64's factors 8m(h+s)+g and 8m(2h+s)+g belong to a different
  row/column filtration. Neither plane is an additional CORE10 pivot guard.

## What this says about the structure

**Exact/unrefereed:** the frozen sliding-fibre tower is explicit at every stage.
It has bounded constant-operator generation on hgs(h-s)!=0, but no such finite
generation on h=s. A single finite constant-operator closure for all crossing
parameters cannot be inferred from the first-stage pattern.

**Exact example/unrefereed:** moving the full image exchanges a direction even
when ranks match. Actual lower solution data and the affine source cannot be
discarded in passing to nonlinear dynamics.

**Hand proof, unrefereed:** on M25's regular a s h k g!=0 chart the rational
line flow has an abstract finite invariant constraint ideal by Noetherianity
(`structure.md` §7). This gives no deciding order at the crossing. Even one
constraint t^N=0 under t'=1 delays failure until its Nth derivative; generator
count cannot explain stage10. Proposed links to exceptional-parameter repair
or cusp geometry remain heuristic.

## Remaining work and stop reason

The four requested directions now have substantive answers or a concrete
limitation. More arbitrary low-jet samples would not settle the restriction to
the nonlinear stage9 cover. The next meaningful step is to retain that cover's
equations in the affine transport, or find a new real identity excluding all
its complete common zeros, with h=0 included. No such identity or smaller closed
physical system was found. Extending a connection to a different limiting image
would change the problem.

Useful tools are the symbolic-degree right inverse, bounded presentation recipe,
and successive-symbol rational-a kernel/image algorithm. Open ideas include
deriving ratio5/9 geometrically, explaining the circular-section cusp collision,
and a degree-dependent transport surviving the maximal-stabilizer failure. No
tangent-cone computation or real sign certificate was obtained.

Failures are recorded: the first CF guess failed at stage11; unfiltered symbolic
products were wasteful; full Q(a) RREF was interrupted after three minutes with
no answer and replaced successfully by triangular completion. `NOTES.md`
records corrections and evidence scopes.

## Files and reproduction

All files are under swarm/X39/. Run Python only through `swarm/sw run X39`:

    allstage_symbolic.py
    moving_triangular.py 2 3 5 9
    moving_triangular.py 2 3 5 10
    moving_triangular.py 4 3 -5 10
    moving_triangular.py 2 3 0 10
    model_generators.py 30
    audit_artifacts.py

Earlier checks: `independent_admissible.py` (parameters and maximum stage),
`defect.py`, `check_admissible.py`, `canonical.py`. The intermediate tools
`moving_blocks.py`, `moving_tangent.py`, `moving_series.py` retain diagnostic
steps. `moving_exact.py` retains the unsuccessful large-matrix implementation
and supplies the verified low-family setup to the successful triangular tool.
`runs/manifest.txt` records sizes and hashes. Final swarm/sw sync commits the
deliverables and .txt evidence. No network, installation or cluster run was
used. Authored artifacts stay under swarm/X39/; git/bulletin actions used swarm/sw.
