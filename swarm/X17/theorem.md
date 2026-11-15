# X17: exceptional symmetric vacuum data on U

Evidence: LEMMA, explicit analytic construction and written proof. The
nonlinear extension question is separate and is not answered by this lemma.

## 1. The exceptional set is nonempty

Use zeta=x+i y and w0=1+i. Define the analytic function w(zeta)=H+i P
near zero by

    zeta = integral_(w0)^w exp(-(t^2-w0^2)/2) dt.

The derivative of the right side is 1 at w0, so the complex inverse
function theorem gives a unique holomorphic germ. Write

    q=w'=exp((w^2-w0^2)/2),   q'=w q^2.

Take chi=z+H and K=partial_z, so B=(Re q,-Im q,1). These solve the
normalized vacuum witness system E and are real analytic. Define the
real vector field v and potential variation f by

    v_x+i v_y = -i conjugate(w)/(2q),
    v_z=P,                  f=-z P/2.

Then (f,v) solves the FULL linearization of E, with nonzero strain at
the base point. This holds as analytic germs and hence to every order.

Proof. Write V=v_x+i v_y. The two complex derivatives are

    partial_zeta V = i |w|^2/2,
    partial_bar(zeta) V = -i conjugate(q)/(2q).

Thus the planar divergence 2 Re(partial_zeta V) is zero, and div v=0.
The planar strain is trace free and is encoded by

    S_xx+i S_xy = partial_bar(zeta) V.

The planar components of B are encoded by conjugate(q), whereas
grad P is encoded by i conjugate(q). Therefore the planar components
of S_v B are

    (-i conjugate(q)/(2q)) q + (i conjugate(q))/2 = 0.

The vertical component is grad P dot grad H /2=0. Hence S_v B=0.
Moreover B.v=Re(q V)+P=P/2, and Kf=-P/2=-B.v. Finally f is harmonic
because P is a planar harmonic function independent of z. X15 LM1,
or direct linearization of E, proves the assertion.

The background belongs to U. In fact

    F=1+|q|^2,     G=2H |q|^4.

At zero q=1, w=1+i, and

    B=(1,0,1), dF=(2,-2,0), dG=(10,-8,0),
    G=2, W=det(grad F,grad G,B)=4.

At zero the strain is

    S_v = [[0,-1/2,0],[-1/2,0,1/2],[0,1/2,0]],

so it is nonzero. All coefficients are rational: the ODE system
w'=q, q'=w q^2 starts at Gaussian-rational data, and Taylor recursion
uses only rational operations.

For every L>=6, the truncated (f,v) is in ker J_L. It is not tangent
to X15's exact tail manifold N_L, because every member of N_L has
zero base strain, and its tangent does too. X15 proves dim N_L=3L+14.
Thus

    dim ker J_L >= 3L+15,
    rank J_L < n_L-(3L+14)

for every L>=6 at this symmetric germ. Consequently Exc cap U is
NONEMPTY. This is an all-order statement, not a modular inference or
a highest-degree tail effect. QED.

## 2. Scope

This proves failure of the proposed universal rank-regularity route.
It does not prove a nonlinear nonsymmetric solution germ, nor does it
disprove nonlinear rigidity near these exceptional symmetric data.
Higher-order terms can obstruct the displayed infinitesimal deformation.
The full exceptional set is not classified by this single example.
