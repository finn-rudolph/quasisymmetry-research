# A third-order invariant for every isometry plus potential scaling

This lemma applies to translations, rotations and screws together. It is an
exact reduction, not an existence or rigidity theorem. All fields are real
and local. Put

    B=grad chi, F=B.B, G=B(F), H=B(G),
    W=det(grad F,grad G,B),
    T=det(grad F,grad G,grad H),
    Q=det(grad F,grad G,grad W).

## Lemma 1. A necessary third-order identity

Assume E and `W!=0`. Suppose K is a Euclidean Killing field and
`K(chi)=k chi`, where real `k!=0`. Then there is a spatially constant real
number lambda such that

    2F H-3G^2=lambda W.                                        (1)

The identity contains derivatives of chi through order three.

**Proof.** Since E gives `u(F)=u(G)=0,u(chi)=1`, the coordinates `(chi,F,G)`
are valid and u is uniquely determined by chi:

    u=(grad F cross grad G)/W.

Because K is Killing, its action on a gradient is
`[K,grad f]=grad(Kf)`. Thus `[K,B]=kB`, `K(F)=2kF`, `K(G)=3kG`.
The displayed formula for u, or its uniqueness, then gives `[K,u]=-ku`.
For example `[K,u]` annihilates F and G and sends chi to `-k`, so it equals
`-ku` in these coordinates.

Since B,u are divergence-free and commute, `curl(B cross u)=0`. Hence there
is a local flux potential psi with `grad psi=B cross u`. Killing covariance
of the cross product gives

    [K,grad psi]=[K,B] cross u+B cross [K,u]=0,

so `K(psi)=c` is spatially constant. In the coordinate order `(chi,F,G)`
the coordinate volume Jacobian is W (a cyclic permutation of its defining
order), and the contravariant components are

    K=(k chi,2kF,3kG),   B=(F,G,H),   u=(1,0,0).

Therefore

    c=K.psi=K.(B cross u)=det(K,B,u)
      =k(2FH-3G^2)/W.

Taking `lambda=c/k` proves (1). An additive constant in the eigen-equation
`Kchi=kchi+b` is harmless: shift chi by `b/k` first.

This proof is the local invariant form of the flux transformation used in
`theorem.md`, Theorem 9. In particular lambda is the transverse flux drift
per unit potential scaling, not an arbitrary function of flux.

## Lemma 2. Exact replacement of one fourth-order equation

Conversely suppose chi is harmonic, `W!=0`, and `Kchi=kchi` for a Euclidean
Killing K and `k!=0`. Define u by the displayed formula in Lemma 1. Then
the original system E is equivalent to the following alternatives, with a
spatially constant parameter lambda:

    lambda!=0:  2FH-3G^2=lambda W,   T=0;
    lambda=0:   2FH-3G^2=0,          Q=0.                       (2)

One can add `G!=0` if one wants precisely the stratum U of the lane brief.

**Proof.** By construction `u(chi)=1,u(F)=u(G)=0`. In coordinates
`(F,G,chi)`,

    u=partial_chi,
    B=G partial_F+H partial_G+F partial_chi,
    [u,B]=u(H) partial_G.

Moreover `div(grad F cross grad G)=0`, whence

    T=W u(H),       Q=W u(W),        div u=-u(W)/W.             (3)

These formulas prove directly the chi-only equivalence
`E <=> {Delta chi=0,T=0,Q=0}` on `W!=0`; no unrefereed equivalence is
being assumed. Differentiating (1) along u gives

    2F u(H)=lambda u(W).                                      (4)

Here `F>0` follows from `W!=0`. If lambda is nonzero, `T=0` and (4)
give `Q=0`; if lambda is zero, (1) directly gives `T=0`, leaving only
`Q=0`. These implications prove sufficiency. Necessity is Lemma 1 and
(3). Thus (2) is exactly equivalent, not merely necessary.

## Explicit reduced scalar formulas for rotation and screw

Use `s=phi`, `q=z-hphi`, and `chi=e^(ks)f(r,q)`. Define the coefficient
operators and functions

    P=f_r^2+(k f-h f_q)^2/r^2+f_q^2,
    D_n V=f_r V_r+n k(k f-h f_q)V/r^2
                    +[(1+h^2/r^2)f_q-hk f/r^2]V_q,
    A=D_2 P,       C=D_3 A,
    V0=(k/r) det [[P_r,2P,P_q],
                  [A_r,3A,A_q],
                  [f_r, f, f_q]],
    T0=(k/r) det [[P_r,2P,P_q],
                  [A_r,3A,A_q],
                  [C_r,4C,C_q]],
    Q0=(k/r) det [[P_r,2P,P_q],
                  [A_r,3A,A_q],
                  [(V0)_r,6V0,(V0)_q]].

Then `F=e^(2ks)P`, `G=e^(3ks)A`, `H=e^(4ks)C`,
`W=e^(6ks)V0`, `T=e^(9ks)T0`, and `Q=e^(11ks)Q0`.
Together with the harmonic equation in `rotation.md` Section 1, (2) becomes

    2PC-3A^2=lambda V0,
    T0=0 if lambda!=0, or Q0=0 if lambda=0.

Thus the general two-variable problem has one third-order invariant equation
and one fourth-order equation, with a constant lambda. This reduces the
original pair of fourth-order chi-only equations but does not by itself
give formal integrability or a solution.

## Evidence and open scope

All statements above have written differential-geometric proofs and exact
formulas; there is no numerical evidence involved. No claim of complete Lie
point symmetry classification, finite-type symbol dimensions, first formal
obstruction, or analytic solvability is made for the residual nonlinear system.
