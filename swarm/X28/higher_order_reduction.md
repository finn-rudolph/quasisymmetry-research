# Explicit all-level recurrence and fourth-order conditions

Evidence: **LEMMA**, with proof below. This extends the finite reconstruction in `vacuum_reduction.md` and `pressure_terminal.md`. It provides exact scalar compatibility expressions, not a classification of their zeros.

## Hypotheses and scalar data

Use a smooth regular closed axis, constant Boozer speed g>0, curvature kappa>0, B0=1, psi=r^2/2, eta!=0, leading helical transform nu!=0. The Frenet frame, homogeneous binary forms V_n, operators Ttheta and Omega, and a=eta/kappa,d=1/a,b=d sigma are as in `vacuum_reduction.md`. Scalars B_n are prescribed QS homogeneous forms with coefficients constant in phi; the flux coefficients are constant numbers. A factor r^2 in a flux series becomes q=u^2+v^2 in homogeneous products. No stellarator symmetry is assumed.

Vacuum is I=p_psi=beta=0,G=g. For pressure one may use the general beta coefficients satisfying E5, or the following explicit QS beta branch. In formal radial series, write angular means as < >_theta and choose zero mean for beta. Then

    G_psi+iota I_psi+p_psi(G+iota I)<B^-2>_theta=0,        (H0)

    beta = p_psi(G+iota I)/iota
                   * partial_theta^-1(B^-2-<B^-2>_theta). (H1)

These formulas solve E5 at every order. Conversely they are forced, modulo the flux gauge for beta, if nu is irrational and all coefficients are periodic in phi of period2pi. For a finite truncation it suffices to exclude the finitely many resonances m nu in Z for its nonzero poloidal modes. At rational resonances, (H1) remains a valid particular branch but need not exhaust the possible homogeneous beta coefficients.

Proof. On this branch beta_phi=0, so E5 becomes iota beta_theta=G_psi+iota I_psi+p_psi(G+iota I)B^-2. Its angular average is (H0), and its zero-mean primitive is (H1). A formal inverse of iota exists because nu!=0. Conversely, induction on radial order gives each nonzero theta coefficient a scalar equation y_m'+i m nu y_m=f_m, with phi-independent forcing if lower coefficients were phi-independent. Without periodic homogeneous modes, its solution is the constant particular solution. The m=0 mode supplies (H0) and a constant beta coefficient removable by the flux gauge. This proves the assertion. No small-divisor convergence claim is involved. QED.

The first-order equation is

    sigma'+nu(1+sigma^2+a^4)+2g(tau-I2)a^2=0,
    V1=(a u,b u+d v,0).                                (H2)

## Recurrence for any n>=2

Suppose all lower V_k are fixed and compatible. Define

    F_k=partial_phi V_k+Omega V_k,
    D_k=F_k+sum_(j>=0;2j<k) iota_(2j) q^j Ttheta V_(k-2j),
    S=(G+iota I)/B^2.

The convention V0 has no angular dependence makes the omitted 2j=k term zero. The new tangential and normal components are

    Z_n = {q[beta S]_(n-2)
                -sum_(k=1)^(n-1) k D_(n-k).V_k}/(n g),

    X_n = {2g Z_n'+g nu Ttheta Z_n
          +g sum_(j>=1;2j<n) iota_(2j) q^j Ttheta Z_(n-2j)
          +sum_(k=1)^(n-1) D_k.F_(n-k)-[GS]_n}
                 /(2g^2 kappa).                        (H3)

Let W_<n=sum_(k=1)^(n-1) V_k and

    Jlow_(n-1)=degree_(n-1) det(partial_u W_<n,
                                partial_v W_<n,
                                g e_t+sum_(k=1)^(n-1) F_k).

Then

    Y_n^*=(1/a) integral_0^v
         {S_(n-1)/g-Jlow_(n-1)/g-d partial_u X_n+b partial_v X_n}(u,z) dz,
    V_n=V_n^*+f_n u^n e_b,
    V_n^*=(X_n,Y_n^*,Z_n).                             (H4)

In particular at n=4 the extra shear term in X4 is g iota2 q Ttheta Z2. Omitting it gives an incorrect fourth-order recurrence.

Compute the known terminal form with f_n=0:

    R_(n+1)^* = K_(n+1)/((n+1)q)-[IS]_(n+1)/q
                             +(1/(n+1))Ttheta[beta S]_(n-1),
    K_N=sum_(A+B=N;A,B>=1)
                 [A D_A.Ttheta V_B-B Ttheta D_A.V_B],
    R_(n+1)^*=sum_(k=0)^(n-1) c_k u^(n-1-k) v^k.        (H5)

The quotients are exact polynomial quotients. The numerator K_N has no top angular harmonic, hence is divisible by q; IS begins at radial degree2.

All terminal compatibility is equivalent to

    f_n = (n+1)c1/[n(n-1)nu d],
    c_k=0 for 2<=k<=n-1,
    (n-1)nu c0+c1'+2(a'/a+nu sigma)c1=0.                (H6)

Thus each n adds n-1 explicit scalar differential expressions involving the axis, its sigma solution, and scalar profile/strength constants; no new unknown shape function remains.

## Proof of the recurrence and elimination

In E1_(n-1), the new term is n g Z_n and the source is [beta S]_(n-2), represented at homogeneous degree n by q[beta S]_(n-2). All other terms have radial indices n-k,k, giving the first equation (H3). In E3_n the two terms involving the new coefficient give 2g Z_n'+g nu Ttheta Z_n-2g^2 kappa X_n. The remaining terms with the zeroth-order axis derivative are g sum_(j>=1) iota_(2j)q^j Ttheta Z_(n-2j), and the internal convolution is the sum shown. This proves the second (H3).

For E4, divide the polar coordinate determinant by r and work with (u,v). At degree n-1, the V_n contribution is g(d X_(n,u)-b X_(n,v)+a Y_(n,v)). The new Z_n contributes zero to this coefficient because the third zeroth-order column is tangential; derivatives F_n are at least degree n. Integrating in v gives (H4), with exactly the kernel f_n u^n. These operations enforce E1,E3,E4 at the new level, independent of f_n.

Proposition P1 in `pressure_terminal.md` shows the remaining condition is R_(n+1)=0. Only the pairs (1,n),(n,1) in K_(n+1) involve f_n. Scalar sources in (H5) are fixed independently of geometry. The exact variation is

    delta R_(n+1)=n/(n+1)*
      {[d f_n'-d' f_n+2nu b f_n]u^(n-1)
                         -(n-1)nu d f_n u^(n-2)v}.

This identity is proved for every n>=2 in `audit_reduction.md`, with independent exact checks n2..8. Higher shear coefficients affect only lower V_(n-2j), so add no f_n term. The coefficient of u^(n-2)v determines f_n as in (H6). Its substitution into the u^(n-1) coefficient uses d'/d=-a'/a and b/d=sigma, giving the derivative expression in (H6). All other coefficients are unaffected and must vanish. This proves (H6) and both directions of the finite formal equivalence. QED.

## The fourth-order test explicitly

For n=4, evaluate (H3)-(H5) after the second- and third-order tests hold, and write

    R5^*=c0 u^3+c1 u^2 v+c2 u v^2+c3 v^3.

Then the fourth-order conditions are exactly

    c2=0,  c3=0,
    3nu c0+c1'+2(a'/a+nu sigma)c1=0,
    f4=5c1/(12nu d).                                  (H7)

They do not use x5. Once (H7) holds, the terminal completion constructs x5, with any prescribed QS B5, to complete P5. This supplies exact axis-only fourth-order expressions in finite-recursion form; it does not solve their zero set or factor M10's near-circular Lyapunov-Schmidt obstruction.

The Fredholm form at any level uses the positive weight

    M=exp(integral_0^phi 2(a'/a+nu sigma) ds).

If M(T)=1 then (H6) implies integral_0^T M c0=0. No sign for c0 has been proved. The pointwise conditions c_k=0 remain necessary even when this integral vanishes.

## Scope warning about counts

Starting with two axis functions, the recurrence formally removes 1,2,3 function freedoms at physical orders2,3,4, reproducing the cumulative count +1,-1,-4. This is bookkeeping of explicit expressions. It does not prove their independence on every solution stratum or the absence of closed axes satisfying them. The hierarchy is singular as nu approaches0; the vacuum circular limit must therefore be treated separately.
