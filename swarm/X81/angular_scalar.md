# A five-coordinate scalar connection at every angular exponent

Written derivation in characteristic zero, with exact symbolic checks. On every real meridional patch of a class-T equilibrium with independent psi and F=|B|², every fixed angular sector has a connection with **at most five scalar coordinates** for its homogeneous solutions. This proves the rank upper bound suggested by the brief's finite-field observation, uniformly in the complex exponent, including all three Killing exponents. Its ordinary-centre guards are just the independence of psi,F and nonzero I,R. In class T such patches exist arbitrarily close to the axis since G is a coordinate in invariant_scalar.md. The same reconstruction in F,G coordinates also gives analytic scalar field equations across the axis for every exponent and both kinds of Jordan source.

Write xi=A∂R+Z∂z, eta=v_phi/R, u=xi psi, theta=∂phi eta, and n=(q,r)=grad psi, p=(r,−q), S=q²+r². The four original equations, at any angle, are

    div_(R dR dz) xi=−theta,       xi F=a=2[II' u+n·grad u]/R²+2theta F,
    eta_R=T/(IR)−A_phi/R²,        eta_z=U/(IR)−Z_phi/R²,

where T=q(A_z+Z_R)−2r A_R and U=−r(A_z+Z_R)+2q Z_z. The second equation is equivalent to the toroidal contraction in the presence of divergence and xi psi=u, as shown in invariant_scalar.md. On the ordinary patch reconstruct xi=u∂psi+a∂F using coordinates (psi,F). For a strict mode theta=lambda eta and (A_phi,Z_phi)=lambda(A,Z). At a Killing exponent add the specified cylindrical components of the Killing source, with its toroidal component divided by R in theta. The divergence and two twist equations in the display are then equations for just u,eta.

Across the circular axis instead reconstruct xi=a∂F+b∂G, with G=X_psi F and b=X_u F+theta G+X_psi a. Impose xi psi=u and the same two twist equations. The commutator identity of invariant_scalar.md still gives (div xi+theta)G=0, since Cartan's formula uses the pointwise divergence. The conditions are thus equivalent across the axis and allow arbitrary angular dependence before mode specialization.

## The extra second-order row

The curl of the two ordinary twist equations has the particularly simple equivalent expression

    L_psi u = 2theta R²P'−n·grad theta
               +(I/R)(∂z A_phi−∂R Z_phi)+2I Z_phi/R²,

where L_psi is the physical GS Jacobi operator of invariant_scalar.md. Compare the constant-source calculation there. With variable theta, differentiating Z_z=−A_R−A/R−theta changes Z_Rz and Z_zz by −theta_R and −theta_z. The expression IR times the curl of (T/(IR), U/(IR)) consequently acquires n·grad theta relative to L_psi u−2theta R²P'. The remaining terms are the curl of the two known angular derivatives divided by R². angular_scalar_check.py verifies the changes symbolically.

## Exact symbol and one prolongation

Let K=1/(p·grad F), so ∂F at fixed psi is Kp. Write N=n·grad and P=p·grad; subscripts n,p below mean their principal-symbol derivatives. In the mixed-order tableau retain the three Hessian components of u and the two first derivatives of eta. At this order a_i has principal part V_i=2u_(ni)/R²+2lambda F eta_i, and xi has leading derivative Kp V_i. The divergence equation gives V_p=0. The coefficient map in (T,U) from a derivative covector zeta is K[n nᵀ−2S Id]zeta times the a amplitude. With k=KS/(IR), the two twist equations therefore give eta_p=0 and eta_n=−k V_n. In particular u_np=0. The Jacobi row in this tableau is

    (u_nn+u_pp)/S + lambda eta_n − lambda I K V_n/R=0.

Since S(k+IK/R)=R²F k, the entire homogeneous tableau is a line, explicitly

    u_nn = (R²/2)(1+2lambda F k) V_n,     u_np=0,       u_pp=−(R²/2)V_n,
    eta_n=−k V_n,                         eta_p=0.

This calculation requires no division by an angular polynomial. At the next order commuting derivatives of eta forces P V_n=0 in the prolonged symbol, because k≠0. Commuting the derivatives of u_pp and u_np forces N V_n=0, because R≠0. Both directions of V_n are therefore determined by the actual inhomogeneous equations, up to further consistency conditions. The five connection coordinates can be taken to be u,Nu,Pu,eta and Na. The known commutator [N,P] and derivatives of coefficients enter only as inhomogeneous lower terms. Every solution is uniquely recovered from their point values; the curvature and its derivatives can reduce the allowed subspace. A first angular Jordan source supplies up to two additional constant source amplitudes. For the strict invariant sector the coordinate eta includes the arbitrary axial rotation constant, consistent with the four-coordinate bound for u alone.

Reproduce the symbolic checks with SW_MEM_GB=2 swarm/sw run X81 swarm/X81/angular_scalar_check.py.
