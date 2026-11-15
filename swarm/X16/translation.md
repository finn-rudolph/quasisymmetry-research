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
produces four equations for two fifth-order unknowns; the apparent two
compatibility relations need not be independent. The constant-kappa reduction
below expresses the actual first Frobenius defect by one scalar. This is a
finite-type statement, not a claim that this scalar vanishes or has no roots.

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

## 5. Four-dimensional frame system with one constant parameter

Work in the nonexceptional patch from Section 3. Use the following notation
(different from the f-jet notation in that section):

    p=|grad phi|>0, n=grad phi/p, t=Jn,
    a=Hess(phi)(n,n)!=0, b=Hess(phi)(n,t), c=-1-p^2-a,
    R=1+p^2, K=R+kappa b, v=n(b).

Then n(p)=a, t(p)=b and the rotation rates of the frame are
n(theta)=b/p, t(theta)=c/p. Solving the two algebraic equations in (1) gives

    V.n = -K/(pa),  V.t = kappa/p.

Its divergence is 1 exactly when

    K n(a)-kappa a n(b) = (a/p)[(p^2-2)a-RK].             (3)

On K!=0 put

    A = kappa a v/K + a[(p^2-2)a-RK]/(pK),
    D = -2pa+(2b^2+c^2-ca)/p.

The differential system is

    n(p,a,b)=(a,A,v),
    t(p,a,b)=(b,v-Rb/p,D-A).

The missing n(v),t(v) are uniquely determined by the two frame compatibility
equations on a and b. If A_p,A_a,A_b,A_v are ordinary partial derivatives and
Ta=v-Rb/p, Tb=D-A, define

    L=2ab+Rv/p-Rba/p^2+A_p b+A_a Ta+A_b Tb-(b/p)A-(c/p)Ta,
    M=D_p a+D_a A+D_b v-A_p a-A_a A-A_b v+(b/p)v+(c/p)Tb.

Then

    n(v)=(L+A_v M)/(1+A_v^2),
    t(v)=(M-A_v L)/(1+A_v^2).                            (4)

Equations (3)-(4) follow only by differentiating phi and the planar divergence
condition; no existence assumption beyond E is added. The real denominator
1+A_v^2 is positive. K=0 is just a chart boundary, not a new open branch:
at a point of K=0, (3) implies

    n(K)=a(p^2+2)/p !=0.

Thus every candidate has a nearby patch with K!=0.

Let N,T be the two rational vector fields on (p,a,b,v) specified above, treating
kappa as a constant. The first three components of

    [N,T]+(b/p)N+(c/p)T

vanish identically. The last component is a rational scalar C. A necessary
condition for an actual solution is C=0 together with every iterated N,T
derivative of C. `translation_frobenius.py` checks the three identities exactly
and computes C. Its numerator has 612 terms (including its scalar factor);
its denominator is

    p^3 K (K^2+kappa^2 a^2)^2.

The explicit expressions, without transcription, are saved in
`runs/translation_frame_{A,Nv,Tv,bracket_factor}.txt`. These formulas are a
finite-dimensional rational reduction, not an existence or nonexistence claim.

For kappa=0, introduce r=p^2>0 and w=pv, and use the rational vector fields
Nbar=pN,Tbar=pT on (r,a,b,w). Their denominators divide (r+1)^2; multiplying
both by (r+1)^2 gives polynomial derivations, saved in
`runs/translation_k0_{N,T}.txt` (the script calls r `t`). The numerator P of
p^3 C is saved in `runs/translation_k0_P.txt`.

At the prime 32003, exact Groebner reduction of

    <P, Nbar(P), Tbar(P), Nbar^2(P), Tbar Nbar(P),
      Nbar Tbar(P), Tbar^2(P)>

localized at r a(r+1), gives a one-dimensional ideal containing

    r a+(r+1)^2,    r^2 b^2+(r+1)^3.

Further derivative rounds 3 and 4 leave this ideal unchanged. The last
displayed polynomial would forbid real r>0 if its characteristic-zero
membership is certified. At present this paragraph is **CLAIM: exact modular
evidence only**; a direct rational standard-basis computation reached its
300-second/4-GiB cap with exit code 124 and returned no certificate. Reproduction:
`translation_k0.py` and `runs/translation_k0_p32003.sing`; output
`runs/translation_k0_p32003.txt`.

The U guards in this chart have particularly small expressions. With r=p^2,
w=pv, define

    J0=(r+1)^2+ra,
    L0=(r+1)w-ab(r-2).

Then

    G/chi^3=2J0,
    W/chi^6=(4ra/K)L0.

To verify the determinant formula, subtract 2R times the grad(chi) row from
the grad(F) row and 3S times that row from grad(G), where
S=2R^2+2p^2a. The remaining determinant is det_2(grad R,grad S). Using
nS=2p(4aR+2a^2+pA), tS=2p(3bR+2ab+pv), and (3) gives the stated expression.
Hence U-localized elimination should also invert J0 L0. The kappa=0 finite-
field component above is entirely on G=0; its further U-localization is a unit
ideal at the tested prime. `translation_guards.py` compares the guards to the
independently assembled raw f-jet determinant.

## 6. Status

No candidate is found. The zero-character branch kappa=0 on U is now excluded
by the separate complete proof in `translation_kappa_zero.md`, independently
derived/audited by the parent and homogeneous subagent; its analytic/logarithmic
proof is distinct from the finite-field computation above. I also checked that
proof against the rational frame equations and found agreement.

The general finite-type compatibility equations for kappa!=0 remain to be
solved. An unguarded fixed-kappa=1 finite-field run reached a 300-second/4-GiB
cap with exit code 124, without returning a basis or decision. The further
fixed-kappa=1 experiment with the exact U guards also timed out at the same
300-second/4-GiB cap, exit code 124, without a basis or decision. All runs have
ended; `runs/translation_run_status.json` records their final outcomes.
These computational limits are not
obstructions or evidence of nonexistence. The exact generic-kappa model is
saved, without being run, in `runs/translation_kgeneric_p0_U.sing`.

Reproduction uses the lane wrapper for every Python script, for example

    swarm/sw run X16 swarm/X16/translation_check.py
    swarm/sw run X16 swarm/X16/translation_symbol.py
    SW_TIMEOUT=600 swarm/sw run X16 swarm/X16/translation_frobenius.py
    swarm/sw run X16 swarm/X16/translation_guards.py
    swarm/sw run X16 swarm/X16/translation_k0.py
    swarm/sw run X16 swarm/X16/translation_kappa.py 1 32003 U
    swarm/sw run X16 swarm/X16/translation_kappa.py generic 0 U

Redirect output to a `.txt` file in `swarm/X16/runs/`. The generated Singular
models are run with `taskset -c 6-11 timeout 300 Singular -q <model>` and a
4-GiB memory cap. No source file or generated model writes outside X16.
`translation_frobenius_fast.py` is an independent polynomial-denominator
assembly check of the saved first Frobenius obstruction.

## 7. Exact all-orders criterion (the generic closure is not computed)

The rational frame reduction gives more than a necessary finite truncation.
Work in the localized polynomial ring in (p,a,b,v,kappa), with p,a,K,
D_pos=K^2+kappa^2 a^2 and the U guards J0,L0 inverted. Here kappa is a constant
for both derivations; equivalently one can fix any real kappa and work over
the real coefficient field. Let I be the ideal generated by the numerator
of C and every iterated N,T derivative, clearing only these invertible
denominators. By construction N(I),T(I) are contained in I; Noetherianity
implies that a finite subset of these iterated derivatives generates I.
This is a finite-generation statement, not a claim that the present second-
derivative model has reached that ideal for general kappa.

Any actual solution gives a real zero of I. Conversely, a real zero of I
with p>0 gives a local analytic solution of the reduced equations. To see
this, append variables (phi,theta,x,y) and extend the rational vector fields by

    N(phi)=p, T(phi)=0,
    N(theta)=b/p, T(theta)=c/p,
    N(x,y)=(cos theta,sin theta),
    T(x,y)=(-sin theta,cos theta).

The identities already proved imply

    [N,T]+(b/p)N+(c/p)T = C partial_v

on this extended space as well. For theta this follows by inserting
T(b)=D_frame-A and N(c)=-2pa-A, where D_frame is the quantity called D in
Section 5 (not D_pos); the phi,x,y components cancel directly.
Local flows of N and T preserve the zero set of I: for a finite generating
list, its values along either flow satisfy a homogeneous linear ODE, and hence
remain zero when initially zero. Along the resulting orbit C vanishes, so
the span of N,T is closed under brackets. This does not require a regular
algebraic zero: explicitly consider the map obtained by first flowing along N
and then along T from the chosen point. Its t derivative is T. The pushforward
of N under the T flow stays in span(N,T), since the transport equation for that
pushforward closes on N,T by the displayed bracket formula along these flows.
At the initial point its two derivatives are independent, and so they remain
independent locally. This constructs an analytic two-dimensional integral
surface even when the chosen algebraic zero is singular. The surface is a
graph over (x,y), since the two displayed planar projections are independent.
Its phi satisfies grad phi=p n and exactly
the Hessian/log-Helmholtz and divergence equations above. Reconstruct V,
chi and u by (1). Additional guards J0 L0!=0 ensure that the germ lies on U.

Thus completing the translation/scaling decision amounts to finding or
excluding real zeros of a finite differential-closure ideal in five scalar
variables, with explicit open guards. Computing that generic ideal and its
real zero set remains open in this lane.
