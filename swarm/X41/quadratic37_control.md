Last updated 2026-11-22 17:27 by X41 (Codex), moving-family assistant

# A stage-11 resonance over Qbar that is locally rigid

Evidence: exact arithmetic, two independent exporters, independently
implemented modular linear algebra, and the written argument below.
This theorem has not yet received a referee's acceptance grade. It uses
the exact chart identities cited below, whose necessity and denominator
hypotheses are essential.

## Statement

There is an algebraic symmetric stage-11 background P* over Qbar, with
an embedding of its field of definition into Q_37, whose reduction is

    (h,g,a2,a3,a4,a5,a6,a7,a8)=(1,19,13,33,29,19,14,7,0).

At P* the normalized first-order resonance exists: J11 has rank 21 on its
22 normal columns and a unique kernel vector with v_s0=1. Nevertheless
the germ of the full nonlinear stage-11 equations along the symmetric
family at P* contains only symmetric points. In particular no formal,
algebraic/Puiseux or analytic nonsymmetric arc approaches this background,
even when h,g and the symmetric background coordinates move. The free
a8 coordinate is allowed to move as well.

Thus this is a genuine first-order resonance in characteristic zero with
a nonzero quadratic obstruction. The statement does not classify Gamma11,
establish its finiteness, locate a real resonance, or produce a physical
field. The actual algebraic h,g are the Hensel-lifted coordinates, not
the integers 1,19.

## Exact targeted calculation

Use the normalized F_37 kernel from `positive37_control.md` and fix a8=0
for the calculation. Write b=Q(v,v), where Q is the homogeneous quadratic
normal part of the stage equations, with no extra factor of two. Let
Da denote the six columns (D_aj J)v, j=2,...,7; let Dhg denote
(D_h J)v,(D_g J)v. Both exporters give these ranks:

| Matrix | Rank | M31 minor determinant | M50 minor determinant |
|---|---:|---:|---:|
| J | 21 | 32 | 28 |
| [J,b] | 22 | 35 | 26 |
| [J,Da] | 27 | 13 | 35 |
| [J,Da,b] | 28 | 19 | 7 |
| [J,Da,Dhg] | 29 | 17 | 23 |
| [J,Da,Dhg,b] | 30 | 15 | 12 |

All determinants are modulo 37. Row and column indices for each minor
are saved in `runs/quadratic37_check.json`. Scalar Gaussian elimination
and FLINT nmod-matrix ranks agree. The JSON also contains cokernel
functionals with 21 and 20 nonzero entries, respectively, satisfying
lambda*[J,Da,Dhg]=0 and lambda*b=1. These identities are checked directly.
Replacing b by zero removes the rank increase in both exporters.

The canonical row spaces of J, [J,Da], [J,Da,Dhg] and their full
quadratic augmentations agree between the exporters. Independently
differentiating every monomial of the ORIGINAL J gives the same moving
derivative row space of rank 29. Adding its Da8 column leaves rank 29.
Da8 is not zero: its four nonzero entries are retained in the JSON.

## Consistent row normalization and denominator audit

`quadratic37_export.py` uses M31's QEng and M50's independently written
Exporter, imported without modifying either shared source. Both retain
raw residual rows after eliminating the high c-jets. No primitive row
normalization is performed. Every canonical odd Taylor coefficient row
is retained, including zero rows, giving 88 residual rows; the original
primitive/deduplicated J has 87.

The fixed h=1,g=19 builds keep a2,...,a7 and the 22 normal variables
symbolic. They directly produce J, Da and b. To compute the parameter
columns without fitting row transformations, two additional builds use

    x=t*v,  h=1+t, g=19, a=a*,
    x=t*v,  h=1, g=19+t, a=a*.

Each replays exactly the same c-jet pivot labels as its own full build,
using inverses in F_37[t]/(t^3), with no row rescaling. The t^2 coefficient
is b+(D_h J)v or b+(D_g J)v, respectively. Subtracting the directly
computed b therefore gives the correctly normalized parameter derivative
column. The constant and linear coefficients vanish in every row.

The M31 full build explicitly audited all 194,794 rational coefficients,
including terms of degree above two: no denominator is divisible by 37.
Every c-jet pivot has nonzero constant term modulo 37 and its inverse is
checked by multiplication. In the M50 build, every rational construction
constant is reduced only after checking its denominator, and every pivot
inverse is taken at a nonzero field element. Its 177,295 resulting
coefficients are in F_37. The directional computations apply the same
rational-constant checks and unit-pivot checks. Therefore these are
reductions of regular local constructions over Z_37, including the full
quadratic coefficient and the two direction vectors. They do not rely on
specializing the earlier reduced T[3,3,0] row with its denominator 37.

The full M31 and M50 checks took 11.86 and 14.94 seconds, with peaks
364 MB and 435 MB; they ran sequentially. Each directional check took
less than 0.7 seconds and 49 MB. The independent checker took 1.57
seconds and 53 MB. An initial M31 build crossed the provisional 200 MB
scheduling threshold after 5.49 seconds and was stopped; the parent
then authorized the measured short footprint. That interruption had no
mathematical meaning. A subsequent JSON serialization issue was corrected
by converting exact FLINT integers to ordinary JSON integers before the
successful runs above.

## Proof of the characteristic-zero statement

**Existence and algebraicity.** `positive37_control.md` gives the exact
four-equation Jacobian determinant 14 modulo 37 and the Hensel lift of
(F,G,H_D007,H_D601). The original guard D, 6h+g, 2h-g, U and E41 are
units at the seed and remain units at the lift. The rational graph
certificates imply every remaining conditional row vanishes there.
The background and high-normal pivots reconstruct an exact solution of
the original normalized incidence over Q_37. Nonzero rational constants
remain invertible in this field, even if an intermediate reduced
presentation used 37 in a denominator. The full-rank four-by-four
Jacobian makes the conditional point isolated, so its coordinates are
algebraic over Q. The finite congruence controls through 37^8 verify all
13 conditional rows and all 87 original J rows modulo the full modulus.

**The full resonance germ is smooth.** At the seed C=30, E=19 and K=23;
thus both C*E and C*K necessity charts persist at P*. The exact
certificates in `runs/offset_linear_certificate.json.gz` and
`runs/offset11_linear_certificate.json.gz`, explained in
`parameter_structure.md`, force the three candidate low-normal formulas
on these charts. Consequently the full normalized incidence agrees
locally with the conditional model. The four higher background pivots
solve a4,...,a7 with parameter-unit denominators. The remaining four
equations have invertible Jacobian in (a2,a3,h,g), so after fixing a8
the normalized resonance is a reduced isolated point, of codimension
eight in the eight background coordinates (a2,...,a7,h,g).

The a8 factor is exact, not an inference from one vanishing derivative:
none of the residual rows in `runs/reduced_L11.json.gz` contains a8,
and all high-normal pivot denominators are parameter units independent
of a8. Their triangular reconstruction supplies a unique normal vector
for every a8. The conditional background equations and the C/E
necessity certificates are also independent of a8. Thus the full local
normalized resonance scheme is this reduced point times the free a8
line. Differentiating J(y(a8))*v(a8)=0 gives

    (D_a8 J)v = -J*(D_a8 v),

so the a8 derivative column lies in im J exactly in characteristic zero.

**The rank and quadratic obstruction lift.** Choose the same c-jet
pivot labels in a neighborhood of P*. Their constant terms at the
mod-37 seed are units, so the raw equation systems and all relevant
derivatives are regular in the corresponding Z_37 local chart.
The displayed nonzero minors therefore remain nonzero at P*. Since
Jv=0, rank J is at most 21; its unit 21-minor gives equality. There
are eight additional background/parameter columns, so

    rank[J,Da,Dhg] <= 21+8 = 29.

The unit 29-minor gives equality. The a8 column adds nothing by the
exact product identity above. The unit 30-minor after appending b proves

    b not in im[J,Da,Dhg,Da8]

over the algebraic field of P*. Thus the single-prime computations are
used as unit-minor certificates at an independently established
characteristic-zero point, not as a general inference from finite-field
sampling.

**Nonlinear local rigidity, including ramified arcs.** Apply the
smooth-resonance quadratic obstruction lemma in
`structural_analysis.md`, section 1, with 22 normal variables and
resonance codimension eight. Its hypotheses have just been verified:
rank J=21 with v_s0=1, a smooth resonance scheme with only the a8
direction tangent, and b outside the span of J and all moving-background
derivatives. For clarity, the mechanism is to solve 21 normal equations
by the implicit function theorem and write x=s0*v(y,s0). Divide the
remaining equations by s0. Eight independent resonance equations solve
the transverse background variables, while the remaining equations
vanish identically on the free resonance line at s0=0. They hence have
an additional factor s0; the nonzero quadratic obstruction makes one
remaining factor a unit. Every nearby zero therefore has s0=0, and
the solved normal equations then force x=0. The same argument works in
formal local rings and rules out fractional-order/ramified motion along
the free resonance direction. This proves the stated local result.

## Reproduction and retained certificates

Run, sequentially, through the required wrapper:

    swarm/sw run X41 swarm/X41/quadratic37_export.py --engine q --mode full
    swarm/sw run X41 swarm/X41/quadratic37_export.py --engine q --mode h
    swarm/sw run X41 swarm/X41/quadratic37_export.py --engine q --mode g
    swarm/sw run X41 swarm/X41/quadratic37_export.py --engine e --mode full
    swarm/sw run X41 swarm/X41/quadratic37_export.py --engine e --mode h
    swarm/sw run X41 swarm/X41/quadratic37_export.py --engine e --mode g
    swarm/sw run X41 swarm/X41/quadratic37_check.py

The six `runs/quadratic37_{q,e}_{full,h,g}.json` files preserve matrices,
templates, pivots, denominator checks and resources. The combined
`runs/quadratic37_check.json` (about 540 KB) retains minor indices,
determinants, cokernel functionals, original-J derivative matrices and
source hashes. All text logs use the corresponding `.txt` names. The
all-parameter Gamma11 and stage-10 necessity questions remain active in
the parent lane; this theorem addresses one algebraic stage-11 resonance.
