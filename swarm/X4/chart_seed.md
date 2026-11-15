# An exact regular seed for the L5/M2/M9/M15 chart

This is an all-orders coordinate representation of Lemma E in `force_balance.md`.
It has a non-Killing pressure-normalized QS generator, C!=0, and independent
dp,d|B|^2,d|grad p|^2. Its B nevertheless has the Euclidean symmetry partial_z.
There is no contradiction with rigidity statements assuming a compact toroidal
foliation, or a Euclidean symmetry that preserves p: here partial_z p=A^2 alpha!=0.
In particular, it is incorrect locally to infer 'B has no Euclidean symmetry' only
from u non-Killing or from membership in this chart.

Let v=alpha r(phi+k log r+ell) be B_z/A and let

    R=(1+v^2)/r+alpha k v.

For coordinates (P,Q,E)=(p,|B|^2,|grad p|^2),

    Q=A^2(1+v^2), E=A^4[R^2+alpha^2(1+v^2)].

Choose local signs and set

    v = +/- sqrt(Q/A^2-1),
    R = +/- sqrt(E/A^4-alpha^2 Q/A^2),
    r = (1+v^2)/(R-alpha k v),
    phi = v/(alpha r)-k log r-ell,
    z = [P/A^2+log r+v^2/2]/alpha,
    X(P,Q,E)=(r cos phi,r sin phi,z).                         (1)

On any real branch with r>0, vR!=0, A alpha k!=0, this is an analytic inverse map.
The chart's scalar coefficient (called beta there, not the amplitude |B|) is

    beta_chart=B(Q)=2 A^3 alpha v,
    C=A^2 alpha k, D=0.

Also u(E)=2 A^5 alpha R(1+v^2)/r^2 and therefore

    det[d(P,Q,E)/d(x,y,z)]
      = beta_chart u(E) = 4 A^8 alpha^2 v R(1+v^2)/r^2 !=0.    (2)

Proof. The formula for Q is immediate from B. The cylindrical gradient of p is
A^2(-R,-alpha v,alpha), which gives the formula for E. Solving these identities
gives (1). Because u(v)=0 and u(r)=-A alpha, the expression for u(E) follows.
Finally B cross u=grad p gives (2) by the standard dual-frame determinant identity.
Lemma E establishes all MHS equations identically, so their coordinate transforms
are exactly the L5 chart equations at every order. QED.

At the tangent-test base A=alpha=k=1, ell=-3/4, r=1,phi=z=0:

    v=-3/4, R=13/16, Q=25/16, E=569/256,
    beta_chart=-3/2, u(E)=325/128,
    det[d(P,Q,E)/d(x,y,z)]=-975/256.

Add 9/32 to P to place the pressure origin at the base if desired.
`check_chart.py` independently substitutes (1) into the chart R1/R2/R3 equations
using rational cylindrical-frame derivatives; no truncation or tolerance is used.

Scope: this supplies an exact seed and a coincidence locus for chart solvers, not a
genuinely non-symmetric field or a conclusion about M15's other continuation branches.
Neither a vanishing Killing defect nor the global toroidal conditions are waived.
