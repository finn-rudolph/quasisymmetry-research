# Direct normalized near-circle recurrence

This records the exact coordinate change implemented by
`audit_normalized_generate.py`. An independent coefficient-map audit has
passed through physical order 4: every one of the 17 symbolic-eta linear
coefficients and all 34 retained eta=-1 quadratic coefficients agree exactly
with the unnormalized generators. See `audit_normalized_compare.py` and
`runs/audit_normalized_compare_n4.txt` / `.json`. The comparison uses exact
rational coefficient maps, not numerical parameter sampling.

Fix a nonzero real `eta` and set `y=eta^4>0`. For the polynomial variables
in X28's recurrence set

    U=eta*u_old, V=eta*v_old,
    X=X_old(U/eta,V/eta),
    Y=eta^2*Y_old(U/eta,V/eta),
    Z=Z_old(U/eta,V/eta).

The normalized generator calls `U,V` simply `u,v`. The three-vector metric
becomes `diag(1,1/y,1)`, because the physical binormal component is `Y/eta²`.
For two normalized vectors `A,B`, therefore use

    dot_y(A,B)=A_X B_X+A_Y B_Y/y+A_Z B_Z.

The determinant has **no** extra factor. Indeed each old transverse
derivative brings a factor `eta`, while the physical binormal component
brings `eta^-2`; their factors cancel. Thus the Jacobian recurrence must
use the ordinary three-by-three determinant, not `dot_y` with an ordinary
cross product. The code explicitly distinguishes `dot` and `detdot`.

Define normalized scalar constants by

    b2_old=eta²*c2, b3_old=eta³*c3, b4_old=eta⁴*c4,
    j_old=eta²*nu*J, I4_old=nu*K,
    P_old=eta²*p, P2_old=eta⁴*Q,
    z_old=nu*w/eta², t2_old=nu*T/eta².

With the common normalized radial variable, the covariant-current
coefficients become

    I2=nu*(1+y)/(2y), I4=nu*K/y, j=nu*J,

and pressure coefficients are `P=p`, `P2=Q`. The transformed first
section has `a=1/kappa`, `d=kappa`, `b=d*sigma`, namely

    V1=(a*u,b*u+d*v,0).

Set `tau=eta²*tau_old`; then the frame derivative on normalized components is

    F(X,Y,Z)=(X'-tau*Y/y+kappa*Z,
              Y'+tau*X,
              Z'-kappa*X).

These identities follow directly by applying the diagonal linear map
`diag(1,eta²,1)` to X28's Frenet derivative. All geometric dot products in
the tangential reconstruction, normal reconstruction, and terminal
polynomial use `dot_y`; the Jacobian uses the ordinary determinant just
proved. The first-order Riccati coefficients are

    s1=2nu*(y-1-w)/n,
    s2=[nu*(3-7y+s1²)/2+2nu*w
         +2nu*(y-1)*k2-2nu*T]/(2n).

The normalized pressure beta is
`beta_new=beta_old(U/eta,V/eta)/eta²`. Therefore its formulas become
exactly the old formulas with `eta=1`, `P=p`, `P2=Q`, `j=nu*J`; the
normalized field-strength polynomial has `b1=u`. This also follows by
dividing E5 by `eta²` and using the radial rescaling of G and I.

Let `R_(n+1)` be X28's reduced terminal polynomial at physical level `n`.
The exact transformation is

    R_(n+1),new(U,V)=eta^-2*R_(n+1),old(U/eta,V/eta).

It follows because every numerator `K_N` and current-source term
transforms by substitution, the divisor `q_old` becomes `q_new/eta²`, and
beta has the extra inverse factor just derived. Consequently each
homogeneous scalar coefficient at level `n` has total factor
`eta^-(n+1)` after the scalar substitutions above. This factor must be
included in any comparison with X30's unnormalized eta generator.

The last binormal function has a metric factor: its contribution to the
terminal polynomial is `1/y` times X28's formula with normalized `a,b,d`.
Thus, if `c1` is the coefficient of `u^(n-2)*v` before that function is
added, the reconstructed normalized function is

    f_n=y*(n+1)*a*c1/[n*(n-1)*nu].

The generator includes this factor and asserts exact cancellation of the
designated coefficient after reconstruction. Leaving out this factor
would make the normalized calculation incorrect away from `y=1`.

All these changes are invertible for `eta!=0`. Conversely every real
`y>0` can be lifted by `eta=y^(1/4)` (either sign is equivalent by a
poloidal shift). The generator does not itself enforce positivity, axis
closure, or consistency of all discarded Fourier sectors. It generates
necessary base/linear and doubled-harmonic equations in the same formal
P5, pure-mode, particular-beta setting as X28. Formal coefficients are
not spatial magnetic fields.

## First two exact exceptional divisors

For mode `n=2`, the order-2 constant and first-harmonic equations have
coefficient matrix in `(c20,c2c)` equal to `nu/(3y)` times

    [ 2y-6,          6y-6       ]
    [ 4w-6y-2,       12w-18y+6  ].

Subtracting three times its first column from its second gives the
constant second column `(12,12)^T`. Thus its determinant is

    16nu²*(2y-w-1)/(3y²).

The four order-3 equations have coefficient matrix in `(c31,c33,J,K)`
equal to `nu/(4y)` times

    [ 4y+4,       -12y+12,       3y+1,       -4 ]
    [ -4y+4,       12y+12,       -3y+1,       0 ]
    [ 4y-12,       12y-12,        y+3,       -4 ]
    [ 8w-12y-4,    24w-36y+12,   2w-3y+5,    0 ].

Expansion along the fourth column after subtracting the first row from
the third gives determinant `6144*y*(w-2y+2)` for the displayed integer
matrix. Restoring the prefactor gives

    -24nu⁴*(2y-w-2)/y³.

These coefficients follow by extracting the indicated unknowns from the
proved recurrence; no solution of a lower equation is needed to identify
the matrices. Both matrices were extracted and their determinants checked
exactly in `audit_normalized_determinants.py`, with outputs in
`runs/audit_normalized_determinants_n3.json` / `.txt`.

Consequently the two generic lower-profile divisions are exactly
`w!=2y-1` and `w!=2y-2`, when `y*nu!=0`. The shifted coordinate
`W=w-2y+2` sends these two exceptional divisors to `W=1` and `W=0`.
At `y=1` these are precisely X28's `z=nu` and `z=0` after `w=z/nu`.
This determinant calculation does not itself exclude either divisor.

## High-profile rank drop

The five order-4 equations have four high-profile unknowns
`(c40,c42,c44,Q)`. On the domain `y*nu!=0`, all five maximal minors are

    rows 0123:  A = 3072nu³*(-w+y-1)/(125y³),
    rows 0124:  A,
    rows 0134:  A*(-2w+4y-5)/3,
    rows 0234: -A,
    rows 1234:  B = 6144nu²*(-w+2y-4)/(125y²).

These are direct exact determinant identities for the unsolved recurrence's
coefficient matrix, as recorded with every matrix entry in
`runs/audit_normalized_determinants_n4.json`. Expansion of the indicated
four-by-four determinants proves them; no lower-profile substitution is
used. Therefore the matrix has rank 4 except exactly when both `A=B=0`,
equivalently `y=3,w=2`. Its rank at that point is handled separately in
the rank-drop certificate. In particular a generic solve dividing by
`w-y+1` must also cover the alternate pivot `B`, and must not silently
discard the entire line `w=y-1`.
