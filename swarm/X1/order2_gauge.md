# Lower-order local affine coordinate freedom

Consider the generic reflection-planar closed-line tower with sig0!=0.
Use the local coordinate change

    theta_old=theta+h(theta) r^2+k(theta) r^4,
    h=a+b theta, k=d+e theta.

Here theta denotes the local coordinate s centered at the axis point.
The transformation is formally invertible because its theta derivative
is A(r)=1+b r^2+e r^4, a unit. It need not be a periodic circle map.
It leaves the radial pressure profile and the physical field unchanged
when lambda_new=lambda_old/A and J_new=A J_old. Thus through order five

    lam2_new=lam2-b,
    lam4_new=lam4-b lam2+b^2-e,
    j1_new=j1, j3_new=j3+b j1, j5_new=j5+b j3+e j1.

The metric coefficient c=g_theta,z transforms as c_new=A c_old composed
with theta_old. Its retained coefficients c_n are theta-independent;
the normalized c1 is -sin(z), not zero. Therefore

    c2_new=c2,
    c3_new=c3-b sin(z),
    c4_new=c4+b c2,
    c5_new=c5+b c3-e sin(z).

Products use the OLD c3 and j3. Fourier coefficient vectors are embedded
by harmonic label. The axis data do not change. Taylor expansion of the
position map gives

    X2_new=X2+h X0',
    X3_new=X3+h X1',
    X4_new=X4+h X2'+(h^2/2)X0''+k X0',
    X5_new=X5+h X3'+(h^2/2)X1''+k X1'.

Consequently g2_new=g2+h sig and
g4_new=g4+h mean(T-component of X2')+(h^2/2)sig'+k sig.
Planar reflection is preserved, including every f_n=0. Set
a=-g2(0)/sig0 and b=lam2. Then lam2_new=g2_new(0)=0.
Choose e=lam4-b lam2+b^2 and d so that g4_new(0)=0; this also sets
lam4_new=0. All four choices are legitimate local coordinate conditions,
provided the stated transformation really represents the eliminated
tower at its retained orders; implementation checks are separate.

For the retained constraints, write Q=partial_theta(a_z-c_r), where
a=g_r,theta. The constructed equations give E_z=0 and c_theta=0.
Under the displayed coordinate change a_new=A(a_old+g_r E_old), hence

    Q_new=A^2 Q_old composed with theta_old.

Indeed z differentiation removes g_r E_old, theta differentiation
contributes one more factor A, and partial_theta(c_new)_r=0.
Thus Q=0 is preserved in both directions. The other closed-line equations
are the coordinate-invariant field equations with the transformed radial
profiles; their mean radial equation is preserved too. This proves the
normalization for an exact formal solution of those equations, with no
extra physical restriction.

At finite Taylor degree K, the g4 formula is required only through K-8.
The available X2' series has greater validity. The Phi_n derivative
transformation is triangular in radial order and uses lower-order Phi
series whose retained Taylor degrees are greater than those of Phi_n.
Therefore no unknown high Taylor coefficient is required for the retained
S5 zero-preservation test. This statement concerns finite local jets, not
periodic axes. Numerical covariance tests cannot prove existence of a zero.

Implementation checks passed: `runs/check_order2_gauge.txt` compares all
available map coefficients and the Q covariance identity at K16/K30 for
both65537 and786433. The260-digit transformed K15 control retains raw
residual1.214e-163 (`runs/check_order2_gauge_saved.txt`), and the independent
general tower check at320 digits verifies all92 rows
(`runs/verify_order2_gauge_K15.txt`). The original certificate is unchanged.
