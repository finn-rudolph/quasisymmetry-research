# Rotation and screw transformations combined with potential scaling

X16 subtask. Everything below is local, real, away from the cylindrical axis.
An angular branch is fixed; no single-valuedness around a complete circle is
assumed. The potential-scaling rate `k` is a nonzero real constant.

## 1. Exact two-variable reductions (proved)

Use cylindrical coordinates `(r,phi,z)` and coordinate components, not orthonormal
frame components. For a screw pitch `h`, put `s=phi`, `q=z-h phi`. Then

    g = dr^2 + r^2 ds^2 + (dq+h ds)^2,     sqrt(det g)=r.

The full screw-scaling ansatz is

    chi=e^(k s) f(r,q),
    u=e^(-k s) v,             v=a(r,q) d_r+b(r,q) d_s+c(r,q) d_q.

Write `B=e^(k s) w`, where

    w^r=f_r,
    w^s=(k f-h f_q)/r^2,
    w^q=(1+h^2/r^2)f_q-h k f/r^2.

The vacuum normalized system E is exactly the following reduced system:

    f_rr+f_r/r+(1+h^2/r^2)f_qq-2hk f_q/r^2+k^2 f/r^2=0,
    a_r+a/r+c_q-k b=0,
    a f_r+k b f+c f_q=1,
    [v,w]+k b w+k w^s v=0.

Here `[v,w]` is the coordinate bracket of vector fields independent of `s`, so
only the `r,q` derivatives act on their coefficients. These formulas prove
equivalence: the first is `e^(-ks) Delta chi`; the second is `e^(ks) div u`;
the third is `u(chi)=1`; and the last follows by expanding
`[e^(-ks)v,e^(ks)w]`. Conversely the same identities give all four equations
of E. The pure rotation reduction is the specialization `h=0,q=z`.

The reduction is valid on the full regular region. It does not rely on U or on
the nonvanishing of `f`, and does not divide by any dependent variable.

## 2. A necessary fourth-derivative scalar identity (proved)

For any solution of E let

    F=|grad chi|^2,   G=B(F),   H=B(G),   B=grad chi.

Then `u(F)=u(G)=u(H)=0`, and therefore

    dF wedge dG wedge dH=0.                                      (T)

Proof: since `B` is a Euclidean gradient,

    u(F) = B(u.B)+B.[u,B] = 0.

Commutation then gives `u(G)=u(B(F))=B(u(F))=0`, and similarly for `H`.
The vector `u` is nonzero because `u(chi)=1`. Three covectors annihilating
the same nonzero vector in dimension three have zero exterior product.
This argument is valid even off U. The identity uses derivatives of `chi`
through order four; no independent claim about its first occurrence in the
three-dimensional finite-jet stage convention is made here.

## 3. Complete obstruction for potentials affine in z (proved over R)

**Theorem.** For real `k!=0`, no nonzero real harmonic potential of the form

    chi=e^(k phi)[A(log r) z+B(log r)]                           (1)

on a nonempty open cylindrical patch admits any vector field `u` solving E.
The conclusion allows arbitrary `u`; it is stronger than exclusion of the
rotation-scaling ansatz for `u`. In particular it excludes these potentials
on U. Smooth functions suffice; harmonicity makes the coefficients analytic.

**Proof.** Put `t=log r`, `R=e^(-2t)`, and abbreviate

    a=A(t), b=B(t), c=A'(t), d=B'(t), L=k^2 a^2+c^2.

Harmonicity is exactly `A''+k^2 A=B''+k^2 B=0`. Define the derivation

    D_t = c d_a-k^2 a d_c+d d_b-k^2 b d_d-2R d_R,

and set

    f=a z+b,
    P=R[(c z+d)^2+k^2(a z+b)^2]+a^2,
    D_n V=R[(c z+d)D_t V+n k^2(a z+b)V]+a d_z V,
    Q=D_2 P,  S=D_3 Q.

Then `F=e^(2kphi)P`, `G=e^(3kphi)Q`, `H=e^(4kphi)S` by direct
differentiation in the metric `e^(2t)(dt^2+dphi^2)+dz^2`. Up to the
nonzero factor `e^(9kphi)`, the coordinate coefficient of (T) is the polynomial

    T0=det [[D_t P,2kP,P_z],
            [D_t Q,3kQ,Q_z],
            [D_t S,4kS,S_z]].                                  (2)

Two polynomial identities from (2) suffice:

    deg_z T0 <= 7,
    [z^7]T0 = -16 R^6 c k^3(1+k^2)(a d-b c)L^3,                 (3)
    T0|_(b=d=z=0) = -64 k R^2 a^4 L^2(a+c).                    (4)

The identities follow by expanding (2) with the displayed derivation; the
short exact-rational script `rotation_affine.py` independently checks both.
For (4), one can avoid the expansion: at `z=0,b=d=0`, the three rows in (2)
are

    (2ac, 2ka^2, 0),
    (0, 0, 4RaL),
    (8RaL(c-a), 16kRa^2L, 0),

whose determinant is (4).

Suppose first that `A` is not identically zero. Then `L` is a positive
constant, since `L'=0`; `A'` is nonzero on a dense open set. Because (T)
holds on an open z-interval, every polynomial coefficient in (2) vanishes.
Equation (3) therefore forces `A B'-B A'=0`. The two solutions of the same
oscillator equation are proportional: `B=beta A`, with constant real beta.
Replace `z` by `z+beta`; this is an ordinary Euclidean translation and leaves
the equations unchanged. We may consequently take `B=0`. Equation (4) and
`A!=0` on a dense open set now give `A'=-A`. Differentiating gives `A''=A`,
whereas harmonicity says `A''=-k^2 A`. Since `1+k^2>0`, this contradicts
`A` not identically zero.

It remains to exclude `A=0`. Write `L0=k^2 B^2+B'^2`, a positive constant
unless `chi=0`. The field has no z component and

    F=e^(2kphi) R L0,
    G=e^(3kphi) 2R^2 L0(k^2 B-B').

Its `(t,phi)` minor is

    F_t G_phi-F_phi G_t
      =-4k e^(5kphi) R^3(1+k^2) B' L0^2.                     (5)

Since nonzero real oscillator solutions have `B'!=0` on a dense open set,
`dF,dG` are independent in the horizontal plane there. The identities
`u(F)=u(G)=0` force the horizontal projection of `u` to vanish. But `B` is
horizontal, contradicting `u.B=1`. The remaining `chi=0` also contradicts
normalization. This proves the theorem.

**Scope and order.** This is an exact functional obstruction for the entire
affine-z subclass, using the fourth-derivative condition (T) and exact
coefficient extraction in z. It is not an exhaustive classification of
arbitrary `f(r,z)`, and the polynomial-coefficient argument should not be
reported as a sharp stage-4 or stage-10 obstruction for arbitrary jets.

## 4. Complete obstruction for potentials affine in the screw quotient (proved)

**Theorem.** For all real `h` and real `k!=0`, no nonzero harmonic potential

    chi=e^(k phi)[A(log r)(z-h phi)+B(log r)]                    (6)

admits any normalized E witness on a nonempty open cylindrical patch.

**Proof.** The case `h=0` is Section 3. Put `q=z-hphi`, `t=log r`,
`R=e^(-2t)`, and keep `a,b,c,d` as in Section 3. Harmonicity gives

    a'=c, c'=-k^2 a, b'=d, d'=-k^2 b+2kh a.

Three useful quantities are

    L=k^2a^2+c^2,       M=cd+k^2ab-kha^2,      W=ad-bc,
    L'=M'=0,           W'=2kh a^2.                              (7)

Assume `A` is not identically zero, so `L>0`. Write

    F=e^(2ks)P,  G=e^(3ks)Q,  H=e^(4ks)S,

where the degrees of `P,Q,S` in q are respectively at most 2,3,4. Let
their highest two coefficients be `P2,P1`, `Q3,Q2`, `S4,S3`. By the exact
screw metric in Section 1,

    P2=R L,                    P1=2R M,
    Q3=R[c P2'+2k^2a P2],
    Q2=R[c P1'+d P2'+2k^2a P1+(2k^2b-4kh a)P2],
    S4=R[c Q3'+3k^2a Q3],
    S3=R[c Q2'+d Q3'+3k^2a Q2+(3k^2b-6kh a)Q3].                (8)

These formulas are obtained by applying to `e^(nks)V(t,q)` the normalized
field operator

    D_n V=R(cq+d)V_t+nkR[k(aq+b)-ha]V
              +[(1+h^2R)a-hkR(aq+b)]V_q.

After removing the nonzero factor `e^(9ks)`, (T) is the same determinant
as (2), with q in place of z. Its degree-eight coefficient cancels. In
fact replacing its second column by `column2-kq column3` shows directly
that its degree-seven coefficient is

    [q^7]T0=k det [[P2',P1,2P2],
                   [Q3',Q2,3Q3],
                   [S4',S3,4S4]]
       =-16 k^2 R^6 L^3(1+k^2)c [kW+h(L+2ac)].                (9)

For a short hand reduction of the last equality, put

    E=k^2a-c,   J=(k^2+4)c-3k^2a,
    V=(k^2+4)c^2-6k^2ac+3k^4a^2,
    E2=k^2b-d-2hka,
    V2=2(k^2+4)cd-6k^2(bc+ad)+6k^4ab
                             -2hk c^2+12hk ac-12hk^3a^2.

Then `Q3=2R^2LE`, `Q2=2R^2(2ME+LE2)`,
`S4=2R^3LV`, `S3=2R^3(2MV+LV2)`. Use
`J+3E=(1+k^2)c` and `V'-2V=4(1+k^2)c(k^2a-2c)` in the determinant.
The remaining factor is

    V2-4(k^2a-2c)E2+(M/L)[4(k^2a-2c)E-2V]
       =-2k[kW+h(L+2ac)],

which proves (9) using (7). The tiny exact script
`rotation_screw_top.py` verifies (7)-(9) independently in rational polynomial
arithmetic; its recorded run took less than one second.

Equation (T) now forces `kW+h(L+2ac)=0`, since `c!=0` on a dense open
set. But by (7) its derivative is

    [kW+h(L+2ac)]'=2h c^2.                                    (10)

For `h!=0`, this forces `c=0` identically, contradicting `L>0` and
`a''=-k^2a`. Finally if `A=0`, (6) is independent of z and is exactly
the planar case already excluded by (5). This completes the proof.

This theorem also allows arbitrary witnesses u; neither their screw covariance
nor their strain is assumed. There are no real normalized E solutions in this
affine quotient subclass, regardless of whether the point lies in U.

## 5. All finite polynomial degrees in the quotient are excluded (proved)

**Theorem.** Let `h` be real, `k` real and nonzero, and suppose

    chi=e^(k phi) sum_(j=0)^N A_j(log r)(z-h phi)^j              (11)

is harmonic on a nonempty open cylindrical patch, with finite `N>=0`.
There is no vector field u there satisfying E. Coefficients need only be
smooth; harmonicity forces the ordinary differential equations used below.
The conclusion does not assume that u shares the screw-scaling ansatz.

**Proof for `N=0`.** This is the planar case (5).

**Highest two coefficients, `N>=1`.** Let `a=A_N`, `b=A_(N-1)`,
`c=a'`, `d=b'`. Harmonicity and `q=z-hphi` imply

    a''+k^2a=0,        b''+k^2b=2khN a.                         (12)

The highest two q-coefficients of `F,G,H` have degrees respectively
`(2N,2N-1)`, `(3N,3N-1)`, `(4N,4N-1)`. Their recurrences are precisely
(7)-(8) with h replaced by `Nh`. Terms involving `f_q^2`, or lower
coefficients of f, first appear one degree lower and cannot enter these
recurrences. In the determinant T0 replace its second column by
`column2-(k/N)q column3`. The highest term cancels, and its degree-`9N-2`
coefficient is the same determinant as in (9): the factor `1/N` from the
second column cancels the factor N from the third. Consequently

    [q^(9N-2)]T0
      =-16k^2R^6L^3(1+k^2)c [kW+Nh(L+2ac)],                   (13)

where `L=k^2a^2+c^2>0`, `W=ad-bc`, and `W'=2khN a^2`.
For `h!=0`, (13) and its t derivative give `2Nh c^2=0`, exactly as
in (10), contradicting the nontrivial oscillator. This proves all screw
cases with nonzero pitch, at every finite degree.

**Pure rotation, `h=0`.** Equation (13) forces `W=0`, so
`A_(N-1)=beta A_N` for constant beta. Translate q by `beta/N` to eliminate
the coefficient of `q^(N-1)`. This preserves the Euclidean equations. Now
reuse `b=A_(N-2)` and `d=b'`; when `N=1`, define `b=d=0`. Harmonicity is

    b''+k^2b=-N(N-1)a/R,       W'= -N(N-1)a^2/R.                (14)

Let `P,Q,S` be the top coefficients of `F,G,H` after removal of their
respective exponential factors, and `P2,Q2,S2` the coefficients two degrees
below them. The coefficients one degree below them are zero. Direct
differentiation gives

    P=R L,   P2=2R(cd+k^2ab)+N^2a^2,
    Q=R[cP'+2k^2aP],
    Q2=R[cP2'+dP'+2k^2aP2+2k^2bP]+2N^2aP,
    S=R[cQ'+3k^2aQ],
    S2=R[cQ2'+dQ'+3k^2aQ2+3k^2bQ]+3N^2aQ.                   (15)

As before, the determinant column operation now gives

    [q^(9N-3)]T0 = 2k det [[P',P2,2P],
                           [Q',Q2,3Q],
                           [S',S2,4S]]
       =16R^5 c k(1+k^2)L^2[-2Rk^2L W+P_N(a,c)],              (16)

with the homogeneous quartic

    P_N(a,c)=N^2[k^4a^4+4k^2a^3c+(2k^2+4)a^2c^2+6ac^3+c^4]
                +N[-k^2a^3c-k^2a^2c^2+3ac^3+c^4].             (17)

Equations (14)-(15), the displayed 3-by-3 determinant, and polynomial
expansion prove (16); `rotation_poly_top.py` independently checks the identity
with N left symbolic. It also checks the `N=1,b=d=0` specialization against
the coefficient of the full affine-z determinant, as obtained independently
in `rotation_affine.py`. Thus the convention for the absent negative-degree
coefficient at N=1 causes no exception.

On the dense open set `c!=0`, (T) and (16) force
`W=P_N/(2Rk^2L)`. Differentiating and using (14) gives

    R_N(a,c):=(c d_a-k^2a d_c)P_N+2P_N
                         +2k^2L N(N-1)a^2=0.                 (18)

This is a homogeneous quartic. Its `c^4` coefficient is exactly
`N(8N+5)`, which is positive for every integer `N>=1`. It cannot vanish
along a nontrivial real oscillator on an interval: on any subinterval with
`a!=0`, put `v=c/a`. Then `v'=-k^2-v^2<0`, and (18) says the fixed
polynomial `R_N(1,v)` vanishes on an interval of v values. That would force
all its coefficients to be zero, contradicting its leading coefficient
`N(8N+5)`. This completes every pure rotation case and the theorem.

**Evidence and scope.** The proof is exact over the reals, with rational
polynomial identities verified symbolically; it is not a numerical claim.
It excludes every finite polynomial quotient profile (11), without a
degree bound. It does not exclude non-polynomial analytic quotient profiles.
The necessary invariant identity is fourth-order in chi; extracting its
highest polynomial coefficients and differentiating them is a functional
argument in this reduced class. No sharp first failing stage in the ambient
3D Taylor-jet convention is asserted.

## 6. Limits

The general two-variable rotation and screw systems in Section 1 remain
undecided. No all-orders formal construction, full symbol-dimension sequence,
or complete obstruction for arbitrary analytic `f(r,q)` is claimed.

Exact reproducibility:

    swarm/sw run X16 swarm/X16/rotation_affine.py

Output is recorded in `rotation_affine.txt`; no numerical approximation is
used in the identities. The screw extension is reproduced by

    swarm/sw run X16 swarm/X16/rotation_screw_top.py

with compact output `rotation_screw_top.txt`.
The all-degree rotation identity is reproduced by

    swarm/sw run X16 swarm/X16/rotation_poly_top.py

with compact output `rotation_poly_top.txt`. All computations have ended.
