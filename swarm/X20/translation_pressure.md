# X20: exact translation exceptions with nonzero pressure

Evidence: **LEMMA, complete local analytic proof.** This constructs
symmetric MHS equilibria carrying genuine all-order nonsymmetric
linearized modes. It does not construct nonsymmetric equilibria or a
nonlinear branch. The construction is local and has translation symmetry,
so it has no claim to the global toroidal acceptance conditions.

## 1. Normalized MHS notation

Use a flux variable `s` and profiles `P(s), I(s)`, and put

    a=P', D=I', p=P(s), u=a k,
    C(P(s))=a(s) I(s).

On a patch with `a != 0`, the normalized equations

    B cross k=grad s,  B.k=I(s),
    div B=div k=0,  [k,B]=0,
    S_k B=0,  curl B=-a(s)k-D(s)B                     (1)

give the complete original one-system, and the usual normalization
`a_p/a=(C_p-D)/C` gives (1) from it when `C != 0`.
Here `S_k=sym(Dk)`, with derivative index as the second matrix index.
For a translation seed `k=K=e_z`, write `J_2(X,Y)=(-Y,X)`,

    g=grad_2 s, B_perp=J_2 g, B=(B_perp,I(s)),
    Delta_2 s+a(s)+I(s)D(s)=0.                       (2)

All statements below are on a simply connected analytic coordinate patch
where `ds != 0` and the profile values are regular.

## 2. Every invariant strain mode has a full linearized lift

**Proposition T1.** Let (2) be an analytic background, and let
`v=(v_perp,r)` be analytic, independent of z, with

    div v=0, S_v B=0.                               (3)

Then v is the normalized-witness variation of an analytic solution of the
full linearization of (1), with the profiles `P,I` held fixed. The magnetic
and flux variations generally depend linearly on z. Therefore this is a
generalized zero mode, not an ordinary zero eigenmode of translation.

**Proof.** The z component of (3) gives
`B_perp.grad r=0`; thus `r=R(s)`. Put `A=v(s)` and use primes for
profile derivatives in s. Choose `q0(x,y)` to solve

    (Delta_2+a'+D^2+I D')q0
        = -I curl_2(v_perp)+R'|g|^2-2a R.            (4)

The coefficients and right side are analytic. The x/y Laplacian makes
this an analytic noncharacteristic scalar equation, so, for example,
zero analytic Cauchy data on a sufficiently short straight line give an
analytic local solution by Cauchy--Kowalevski. Define

    q=-z A+q0,
    b=-z[v,B]+b0,
    (b0)_perp=I v_perp-R B_perp+J_2 grad_2 q0,
    (b0)_z=D q0-B_perp.v_perp-I R.                   (5)

We check all normalized linear equations. First, `div v=0` and
`S_v B=0` are already imposed. Since v is invariant and divergence free,
Lie differentiation of `B cross K=ds` gives

    [v,B] cross K=grad A.

Also `[v,B]_z=D A`. Direct substitution in (5), including the z
derivative `q_z=-A`, gives

    b cross K+B cross v=grad q,
    b.K+B.v=D q.                                   (6)

The perpendicular divergence of `(b0)_perp` is `D A`: the I term
contributes `D v(s)`, the R term has zero divergence since `B(s)=0`,
and the rotated gradient has zero divergence. Thus `div b=0`.
Since `partial_z b=-[v,B]`, the linear commutator equation is also
satisfied.

It remains to check the force equation

    curl b=-a v-a'q K-D b-D'q B.                    (7)

The identity

    curl[v,B]=[v,curl B]

holds whenever `div v=0, S_v B=0`: in differential forms,
`L_v B^flat=[v,B]^flat+2(S_v B)^flat=[v,B]^flat`, and Lie
derivatives commute with d and preserve the volume form. Applying this
identity to `curl B=-aK-DB` checks the z-linear coefficient of (7).

For its constant coefficient, put `H=B_perp.v_perp`. The planar
components follow from the elementary identity

    grad_2 H-[v_perp,B_perp]
       =2 S_(v_perp) B_perp-(Delta_2 s) J_2 v_perp
       =-I R'g+(a+ID)J_2 v_perp.                   (8)

The first equality is the Cartesian product rule; the second uses
(2)--(3). For the vertical component, direct differentiation gives

    curl_2 (b0)_perp
       = I curl_2 v_perp+D H-R Delta_2 s-R'|g|^2
         +Delta_2 q0.

Substitution in (7) cancels `D H` and reduces exactly to (4). This
proves (7), hence every equation of the normalized linearization. With
`delta p=a q` and `delta u=a v+a'q K`, and the original `C,D`
profiles unchanged as functions of p, this is a solution of the full
original Cartesian one-system linearization as well. QED.

One may allow profile variations `delta P'=Aprof(s)` and
`delta I=i(s)` by adding `i` to `(b0)_z` and adding
`-Aprof-D i-I i'` to the right side of (4). This is not needed below.

## 3. An exact pressure continuation of the Gaussian exception

Let `zeta=x+i y`, `w=H+i T`, and `w0=1+i`. Define the analytic germ w
by the inverse-function equation

    zeta=integral_(w0)^w exp(-(t^2-w0^2)/2) dt,
    qh=dw/dzeta=exp((w^2-w0^2)/2).                   (9)

The derivative of the right side at w0 is 1, so this is an unambiguous
analytic definition near zero. In particular
`w'=qh, qh'=w qh^2`. Put

    s=1-T, I=1+mu s,
    B=(Re qh,-Im qh,I),
    p=(1-I^2)/2,
    C(p)=mu(2p-1), D(p)=mu,
    u=-mu I e_z.                                   (10)

Here `mu` is any real constant different from zero; shrink the patch so
`I != 0`. The harmonic conjugacy relations give
`J_2 grad s=grad H`. Since `Delta_2 s=0`, (2) holds with

    P(s)=(1-I(s)^2)/2, a=P'=-mu I, D=mu.

Consequently (10) is an exact analytic solution of the full one-system
with nonzero pressure gradient. It is symmetric under `e_z`; its
pressure-normalized witness u is generally not Killing.

Define a normalized witness variation by

    v_x+i v_y=-i conjugate(w)/(2 qh),
    v_z=R(s)=1-log(1+mu s)/mu.                      (11)

The logarithm is the real analytic local branch at I=1. Formula (11)
has a continuous analytic limit `v_z=T` when mu tends to zero, recovering
the vacuum Gaussian strain of X17. Its planar part is unchanged.

To check it, complex differentiation gives

    partial_zeta(v_x+i v_y)=i |w|^2/2,
    partial_bar(zeta)(v_x+i v_y)=-i conjugate(qh)/(2 qh).

The first identity proves planar divergence zero and
`curl_2 v_perp=|w|^2`. The second gives
`S_(v_perp) grad H=-grad T/2=grad s/2`.
Since `I R'=-1`, the mixed strain contributes `I grad R/2=-grad s/2`
to `(S_v B)_perp`; these terms cancel. The z component vanishes because
`grad H.grad s=0`. Thus (3) holds exactly.

Proposition T1 supplies a full analytic infinitesimal deformation with
profiles fixed. In this family its scalar correction equation simplifies
to the explicit Poisson equation

    Delta_2 q0=-I |w|^2-|qh|^2/I+2mu I R.           (12)

Indeed `a'+D^2+ID'=0`, and `|grad s|^2=|qh|^2`. Equations
(9), (11), (12) with, for example, `q0(x,0)=q0_y(x,0)=0`, and (5)
give an exact analytic definition of every field variation. No numerical
existence claim or assumed formal convergence is involved.

## 4. Nondegeneracy and failure of every X18 rank criterion

At the base point x=y=z=0,

    B0=(1,0,1), grad p0=(0,mu,0), C0=-mu,
    v0=(-1/2,-1/2,1),
    S_v(0)=[[0,-1/2,0],[-1/2,0,1/2],[0,1/2,0]] != 0.

Write `F=|B|^2`, `G=B(F)`. As `B(s)=0`, the addition of `I(s)^2`
does not change G from the vacuum construction:

    G=2H |qh|^4,
    G0=2,
    dF0=(2,-2-2mu,0), dG0=(10,-8,0),
    grad F0 cross grad G0=(0,0,4+20mu).              (13)

Hence all X18 hypotheses `(H)` hold at zero exactly when

    mu != 0 and mu != -1/5.                         (14)

The three-dimensional invariant rank is two on a neighborhood after
shrinking. In particular mu=1 is an explicit pressure exception on U.

For every stage L>=6, the analytic solution of the full linearization
constructed above truncates to an element of `ker J_L`. It is not in
the tangent of X18's exact symmetric-low-jet family `N_L`: after the
profile normalization all symmetric members have Killing k, hence their
normalized witness variations have zero base strain. Formula (13)'s
displayed nonzero `S_v(0)` contradicts that tangent condition. X18 proves
`dim N_L=5L+13`; therefore

    dim ker J_L >= 5L+14,
    rank J_L <= n_L-(5L+14)<n_L-(5L+13)              (15)

for EVERY L>=6 at (10), under (14). This proves nonemptiness of the
all-order exceptional set of symmetric pressure equilibria. It is an
actual analytic mode, not a finite top-level tail or an inference from
a modular rank drop.

X18 fixes the profile multiplier to one at the base, while (10) uses
`a(0)=-mu`. With profiles fixed these normalized witnesses differ only
by the fixed nonzero constant `-mu`; thus the nonzero-strain tangent
test is identical in the two conventions.

The mode changes normalized witness strain, so it is not an
infinitesimal Euclidean motion or pressure-profile relabeling. Whether
it admits a second-order or nonlinear extension is a separate question.

## 5. Exact arithmetic and scope

For rational mu, the field jets are rational: (9) is governed by the
polynomial analytic ODE `w'=qh, qh'=w qh^2` with Gaussian-rational
initial data; (10), (11), and the inverse series of I preserve rationality.
The Poisson equation (12) with zero rational Cauchy data recursively gives
rational coefficients for q0. Thus the construction can be checked with
exact Q arithmetic or reduced modulo good primes, without fitting.

The pressure continuation above is of the TRANSLATION Gaussian vacuum
exception. It neither answers the axisymmetric continuation question nor
classifies all pressure exceptions. It constructs no nonlinear
nonsymmetric germ and no compact nested torus.
