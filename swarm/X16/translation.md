# Translation combined with potential scaling

Subtask by X16/translation. All statements below concern real smooth local
solutions; a nonzero scaling exponent is normalized to 1 by an Euclidean
similarity and reversal of the translation axis. No global toroidal candidate
is claimed.

## 1. Exact reductions

Write

    chi = exp(z) f(x,y),  u = exp(-z) (P,Q,R0),  v=(P,Q).

Then E is exactly

    Delta_2 f + f = 0,
    div_2 v = R0,
    v.grad f + R0 f = 1,
    Hess(f) v - (grad f.grad)v + R0 grad f + f v = 0,
    grad f.grad R0 - f R0 = 1.

These follow by substituting in the four defining equations; the last equation
uses the dot equation in the vertical commutator. Conversely these five
displayed relations reproduce all components of E.

On a patch where f is nonzero, put phi=log|f|, q=grad phi,
R=1+|q|^2, and V=chi u. Its planar projection will also be denoted V when
there is no ambiguity; its vertical component is Z=1-q.V. Then a smaller
equivalent system is

    Delta_2 phi = -R,
    det(q,V) = kappa (a spatial constant),
    div_2 V = 1,
    V.grad R = -2R.                                      (1)

This includes kappa=0. To prove equivalence, define J(a,b)=(-b,a). For arbitrary
planar vector fields q,V,

    [V,q] = V div q - q div V - J grad det(q,V).

Thus (1) gives [V,q]=-q-RV, precisely the horizontal commutator equation.
The full commutator for B=chi(q,1), u=(V,Z)/chi is

    [u,B] = [ (V,Z),(q,1) ] + (q,1) + R(V,Z).

Its vertical component is -q.grad Z+1+RZ. Using the horizontal equation and
symmetry of Hess(phi), this is V.grad R+2R, which vanishes. Also div u is
(div_2 V-1)/chi and u.B=1 by construction. Conversely E gives div V=1,
the horizontal equation gives grad det(q,V)=0 by the planar identity, and the
vertical equation gives V.grad R=-2R. The harmonic equation is equivalent to
Delta phi=-R. The constant kappa is the vertical component of B cross u;
the local flux function has the form psi=kappa z+psi0(x,y).

## 2. Exact scalar fourth-order version

Let J(A,B)=A_x B_y-A_y B_x and define

    h = f_x^2+f_y^2+f^2,
    g = grad f.grad h + 2fh,
    j = grad f.grad g + 3fg,
    w = f J(h,g) - 3g J(h,f) + 2h J(g,f),
    T = 4j J(h,g) + 2h J(g,j) + 3g J(j,h),
    Q = 6w J(h,g) + 2h J(g,w) + 3g J(w,h).

Then F=exp(2z)h, G=exp(3z)g, H=B.G=exp(4z)j, and the determinant
W=det(grad F,grad G,B)=exp(6z)w. On w!=0, E is equivalent to

    Delta_2 f+f=0, T=0, Q=0,

with u=(grad F cross grad G)/W. This follows directly: the definition makes
u(F)=u(G)=0 and u(chi)=1; the commutator vanishes on coordinates F,G,chi
exactly when u(H)=0, and div u=0 exactly when u(W)=0. These are T=Q=0.
The rank-two nonresonance guard additionally requires g!=0.

## 3. Principal symbol and the exceptional real stratum

At a point, use amplitude and planar rotation to set f=1, f_y=0, f_x=p!=0.
Set q2=f_xx and

    A_vec=(3g h_y-2h g_y, 2h g_x-3g h_x).

After eliminating higher y derivatives by Helmholtz, the two free fourth
derivatives are E=f_xxxx and H=f_xxxy. Their coefficients in (T,Q) are

    T_top = 2p^3 (A_vec.x E+A_vec.y H),
    Q_top = 4p^3 [(-f_xy A_vec.x-(q2-p^2)A_vec.y) E
                 +((q2-p^2)A_vec.x-f_xy A_vec.y) H].

Consequently

    det d(T,Q)/d(E,H) = 8p^6 (q2-p^2) |A_vec|^2.          (2)

This is a direct symbolic identity, also checked by
`translation_symbol.py`. Under w!=0 one has p!=0 and A_vec!=0:
grad f=0 makes both planar gradients of h,g vanish; A_vec=0 implies
grad g=(3g/2h)grad h and hence w=0. Thus the only real exceptional factor
of (2) is q2=p^2. At nonexceptional points the fourth jet is uniquely
determined by the third jet; every later highest harmonic two-jet is also
unique if it exists. Differentiating the two fourth-order equations once
produces four equations for two fifth-order unknowns, so two compatibility
relations first appear at that prolongation. This is a finite-type statement,
not a claim that the compatibilities vanish or have no roots.

The exceptional factor cannot vanish identically on any real solution patch
of Helmholtz with f!=0 and grad f!=0. Here is a complete proof.
For phi=log|f| it says Hess(phi)(grad phi,grad phi)=0. Put
s=|grad phi|>0, n=grad phi/s, t=Jn. Write n=(cos theta,sin theta), and set

    alpha=n(theta),  beta=t(theta).

The exceptional equation says n(s)=0. Since curl(s n)=0,
t(s)=s alpha. The log-Helmholtz equation says

    beta=-(s+1/s)=:k(s).

The frame bracket is [n,t]=-alpha n-beta t. Applying it to s and theta gives

    n(alpha)=-k alpha,
    t(alpha)=alpha^2+k^2.

Apply the bracket once more to alpha. Substitution yields

    (s k'(s)-k(s)) alpha^2 + 2 k(s)^3 = 0.

Since s k'-k=2/s, this forces alpha^2=-s k^3>0. Its right hand side depends
only on s and is therefore constant along n. Its left hand side has derivative
-2k alpha^2, which is nonzero because k<0 and alpha^2>0. Contradiction.
All frame identities are local and require only enough differentiability for
the displayed derivatives. In the analytic category, the exceptional locus
therefore has empty interior; every candidate contains nonexceptional points.

## 4. A complete restricted obstruction

Consider the generalized separated plane wave

    f=(A y+B)cos x+(C y+D)sin x.

If (A,C)!=0, a planar x-translation, a y-translation, and a nonzero amplitude
scaling put it in the form f=y cos x+b sin x. All these transformations preserve
the E equations and the existence of a normalized witness. For this normal form,
exact substitution gives

    T(pi/2,y)=16 y^2[-b^4+b^2 y^2-4b^2+2y^4+4y^2].

Its coefficient of y^6 is 32, independent of b. Since T is analytic on the
whole plane, it cannot vanish on any open patch. Thus no member with
(A,C)!=0 admits E on a rank-two patch w!=0. This is an exact real obstruction,
not a numerical search. `translation_check.py` independently computes the
identity; output is `runs/translation_check.txt`.

If A=C=0, the potential depends on only x,z. On a rank-two patch, the unique
normalized witness would have to be proportional to the magnetic translation
symmetry d/dy, which has zero dot product with B. More directly h is constant,
grad F is vertical, grad G lies in the x,z plane, and their cross product is
parallel to d/dy, so W=0. Thus this degenerate family also supplies no E solution
on U. The obstruction here is specifically to normalized vacuum class (b).

## 5. Status

No candidate is found. The general finite-type compatibility equations in the
nonexceptional translation reduction remain to be solved. The scalar reduction
and exact exceptional-stratum exclusion substantially shrink that question but
do not prove general translation/scaling nonexistence.
