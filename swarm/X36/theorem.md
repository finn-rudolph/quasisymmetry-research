# X36: pressure line base cases and conditional global symmetry

This document is the theorem/evidence index. Each stated LEMMA has a full
proof in the linked local file. Finite jets are not fields. Universal
finite assertions below are hypotheses, not conclusions of sample runs.
All real-analytic results concern the one-system with B!=0 and C(p)!=0.
Write F=|B|^2, G=B.grad F, W=B.(grad F cross grad G), P=p+F/2,
a'/a=(C'-D)/C, v=u/a, T=sym Dv. Stellarator reflection is the proper
half-turn (x,y,z)->(x,-y,-z); p is even and B is anti-invariant.

## 1. LEMMA: the pressure base stage cannot be below nine

On the X32 second jet (c,alpha,delta,d,c1,r,q)=(1,0,1,0,0,0,0)
there is a rational invariant stage-eight MHS jet for which every
visible coefficient of T|line vanishes (through x^6), but

    v_y,xx=-120, v_z,xx=6, W=24, P_x=2.

All 540 original M19 equations and fourteen line-strain coefficients
vanish exactly over Q. Hence B_p(8) is false even on the real rank-two
stratum, with nonconstant total pressure. Its full rational jet is
[runs/Bbasic_Q_L8_counterexample.json](runs/Bbasic_Q_L8_counterexample.json).

The displayed third jet has no invariant stage-nine completion with
zero line strain through x^7, even with all fourth and higher data
and both profiles free. Five bivariate polynomials admit a literal
24-term rational Bezout identity equal to 1. This excludes that fixed
third jet, not its entire second-jet slice and not all nonzero targets.

Complete proof and reproduction: [model_audit.md](model_audit.md),
Sections 5-6; `low_stage_counterexample.py --stage 8`,
`low_stage7_probe.py --free4 --stage 9`, `low9_certificate.py`.

## 2. LEMMA: pressure uniqueness from the transverse two-jet on a line

Two real-analytic stellarator-invariant one-system solutions with the
same analytic profiles C,D, agreeing in all normal derivatives of B,p
through degree two along an open line interval, agree near that
interval if their common P|line is nonconstant. On a common connected
analytic domain they agree everywhere. The proof uses normal-degree
induction: for the first pressure difference q_m=Q(x) eta^m, m>=3,

    (2 P_x/|B0|) d_eta^3 q_m=0.

The magnetic difference is then a homogeneous harmonic polynomial
annihilated by a nonzero real directional derivative and is zero.
Full proof: [pressure_uniqueness.md](pressure_uniqueness.md). Independent
proof audit: [pressure_proof_audit.md](pressure_proof_audit.md). Exact
leading-symbol checks: `uniqueness_check.py`.

## 3. LEMMA: exact pressure G=0 controls and their low jets

Every analytic cylindrical B=f(R)e_phi+g(R)e_Z with
p_R=-f f_R-g g_R-f^2/R!=0 admits one-system profiles and witnesses
from the explicit formulas in [pressure_r.md](pressure_r.md). C is
required nonzero on the local interval. These fields have G=0 and can
have nonzero normalized strain; f=g=R supplies an explicit example.
They are symmetric, isodynamic and cylindrical, not solutions of the
search goal. Their real X32 second jets are exactly

    alpha^2+(delta+1)q=0, (delta+1,q)!=(0,0),

within the finite-radius cylindrical ansatz, with arbitrary remaining
c!=0,d,c1,r. This is NOT a classification of all pressure G=0 fields.
The proof includes a rational Cartesian control. `pressure_r_check.py`
verifies the vector identities symbolically.

## 4. LEMMA: explicit finite matching targets suffice for pressure continuation

Important limit: the cylindrical targets below are FALSE as a consequence
of the full stage14 dG-line equations, even over Q. A rational jet on
(1,2,1,1,2,1,3) passes all2835 original rows and24 line conditions, has
normalized strain3 and cone residual10. It is isodynamic to visible order:
G=0 through degree12 and F=f(p) throughdegree13. See model_audit.md Section7
and runs/RQ_L14_counterexample.json. This is a finite counterexample, not
an analytic solution; it leaves a weaker G=0 line alternative open.
The matching implication itself is the proved statement that follows.

At p_x!=0 on the line, let H=(Hess_perp p)/p_x in the fixed normal
plane and B0=B|line. If an actual analytic solution satisfies

    det H=0,
    H_x+H^2=0,
    B_ab=H_ab(B0_x-H B0), a,b in the normal plane,

throughout a line interval with P_x!=0, it coincides with a cylindrical
G=0 solution having the same C,D. Indeed H=ww^T/(x-xc) for a fixed
normal unit vector w, so these conditions match a single cylinder's
normal two-jet. That radial extension satisfies the entire one-system
because its first-order residuals vanish on the radial interval.
Item 2 then gives equality. Complete proof: Lemma CM in
[pressure_global.md](pressure_global.md), Section 6.

Thus a finite assertion R*_p forcing these explicit targets from
nonzero normalized strain and visible dG-line conditions suffices for
the field-level alternative G=0. No validity or sufficient stage for
that assertion is claimed from the proof of the implication.

## 5. LEMMA: conditional pressure analogues of M24 Theorems 1-2

Let P_p be the universal REAL X32 stage-12 statement W!=0 => T=0,
including every second-jet stratum. Let B_p[L] be the universal REAL
finite statement that zero visible line strain forces v0''=0 at
P_x!=0. All higher coefficients of B,p,C,D remain free. Assume an
analytic solution on a connected neighborhood of a regular closed
magnetic axis, dp=0 there, invariant under the stellarator half-turn.

* If the transverse Hessian of p on the axis is definite, P_p and
  B_p[L] imply axisymmetry. No R*_p statement is needed.
* Without that Hessian assumption, add the finite R*_p of item 4.
  Require the axis to be a strict local extremum set of p, a punctured
  tube foliated by connected regular pressure tori, and |B| nonconstant
  on at least one torus. Then the same axisymmetry conclusion follows.

The axis is a circle and v is a pure rotation field. Pressure
axisymmetric equilibria are not excluded; the vacuum conclusion of
nonexistence does not carry over. The assertions do not cover C=0,
singular pressure labels, or nonanalytic fields. Full precise statements,
normalization, axis identities, and proofs: Theorems P0a/P0b/P1/P2 in
[pressure_global.md](pressure_global.md). The three universal finite
hypotheses remain open, including X32's pointwise P_p.

## 6. TOOL: exact line model

`line_model.py` adds the complete visible coefficients of the polynomial
numerator 2 C F^2 a T to private copies of X32's exact syzygy model.
For mode R it adds both normal components of grad G along the line.
Only nonzero constant pivots are divided out, with all profile and
higher field coefficients present. B mode tracks v0''; R mode tracks
the cone, Riccati, and magnetic two-jet targets of item 4. The optional
compatibility-only last stage omits its last line derivative and
existentially quantifies all final-level coefficients; that relaxed
scope is recorded separately. `model_audit.md` proves the formulas
and truncations. Computational outcomes are recorded in result.md.

## 7. LEMMA reduction and CLAIM: the broader isodynamic target

The exact identity grad p cross grad F=G u implies, at p_x!=0 on a
symmetry line, that if f is defined by F0=f(p0), then

    G=O(rho^m) iff F-f(p)=O(rho^(m+1)).

The first nonzero normal G term must be A*(z+(C/p_x)y)^m in a frame
B0=b e_z. With dG=0 on the line, parity makes the first possible term
cubic. Complete proof and the remaining analytic gap:
[pressure_isodynamic_gap.md](pressure_isodynamic_gap.md).

CLAIM (exact modular): on second jet (1,2,1,1,2,1,3), all invariant
stage10 jets with dG-line throughx6 have A=G003=0 over algebraic closures
of F32003 and F65521; target -32*k3v1/15+120, all higher coefficients
free. The saturated ideal is unit at both primes. The bounded60s Q lift
timed out, so no characteristic-zero statement is asserted here.
Implementation and saved inputs: r_cubic_g_probe.py; exact-Q handoff:
r_cubic_g_certificate.py. Even universal cubic vanishing would still
need an analytic propagation lemma G=O(rho^5)=>G=0, or an actual
isodynamic comparison-field realization theorem. Neither is proved here.
