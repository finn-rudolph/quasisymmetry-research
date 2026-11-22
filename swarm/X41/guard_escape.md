Last updated 2026-11-22 17:34 by X41 (Codex), structural assistant

# The missing conditional sheets escape through a3

Evidence: exact local calculation and written proof, unrefereed. The specialized coefficient identities and nonvanishing certificates are in `guard_minus6.md` and `runs/guard_minus6.json`. This describes the constructed stage-10 F/G family, not every possible component of full Sigma10.

Fix a complex h!=0 and write epsilon=g+6h. Let X=a2, Y=a3, T=1/Y. Write the general conditional equations as

    F=-4608*epsilon*Y^2+b(h,g,X)*Y+c(h,g,X),
    G=e(h,g,X)*Y^2+f(h,g,X)*Y+l(h,g,X).

In the chart T=1/Y they become

    Ftilde=-4608*epsilon+b*T+c*T^2,
    Gtilde=e+f*T+l*T^2.

All coefficients below without a g argument are evaluated at g=-6h. From the exact line calculation,

    x_e=(297h^3-35h)/4,
    e(x_e)=0, e_X(x_e)=e1=1769472h,
    b(x_e)=576h^2*Delta,
    Delta=314876h^4+9833h^2-207.

## 1. One simple-pole branch when Delta!=0

At (epsilon,T,X)=(0,0,x_e), the Jacobian with respect to (T,X) is

    [ b(x_e)    0 ]
    [ f(x_e)   e1 ].

Its determinant is b(x_e)*e1, nonzero for h*Delta!=0. The analytic implicit function theorem therefore gives a unique local analytic branch (T(epsilon),X(epsilon)) through this point. The first equation gives

    T(epsilon)=4608*epsilon/b(x_e)+O(epsilon^2)
              =8*epsilon/(h^2*Delta)+O(epsilon^2).

Consequently, for epsilon!=0,

    Y(epsilon)=h^2*Delta/(8*epsilon)+O(1),
    X(epsilon)=x_e+O(epsilon).

Thus the one missing sheet in the degree change nine to eight has bounded a2 and a simple pole in a3. Its coefficient and sign are fixed by the displayed normalization of F.

## 2. Two square-root pole branches at Delta=0

Now let h be one of the four nonzero roots of Delta. The derivative Gtilde_X=e1 is still nonzero, so Gtilde=0 solves X analytically in (epsilon,T). Its first-order expansion is

    X-x_e=-(f(x_e)/e1)*T+O(epsilon,T^2).

There is also an epsilon-linear term, absorbed in O(epsilon); it is not asserted to vanish. Substitution in Ftilde gives

    Ftilde=-4608*epsilon+kappa*T^2+O(epsilon*T,T^3),
    kappa=c(x_e)-b'(x_e)*f(x_e)/e1.

The exact specialized identity from `guard_minus6.md` is

    kappa=-h^3*T8,
    T8=3888627431152h^8-75457728016h^6-15750211733h^4
       +66240447h^2+2286320.

Its stored Bezout identity against Delta proves kappa!=0 at every root of Delta. Put epsilon=u^2 and T=u*V. After dividing by u^2, the equation at u=0 is kappa*V^2-4608=0, with two simple roots. The implicit function theorem in (u,V) therefore gives exactly two local ramified branches:

    T_+(epsilon)=+sqrt(4608/kappa)*epsilon^(1/2)+O(epsilon),
    T_-(epsilon)=-sqrt(4608/kappa)*epsilon^(1/2)+O(epsilon).

Equivalently,

    Y_+(epsilon)=+sqrt(kappa/4608)*epsilon^(-1/2)+O(1),
    Y_-(epsilon)=-sqrt(kappa/4608)*epsilon^(-1/2)+O(1).

The two square-root choices are linked by analytic continuation around epsilon=0; these formulas are complex Puiseux expansions, not a statement that both branches are real for a chosen real sign of epsilon.

Along them,

    X-x_e=-(f(x_e)/e1)*T+O(epsilon).

The additional exact Bezout check stored under `f_at_xe` shows gcd(Delta,f(x_e))=1, so the displayed T coefficient is nonzero at all four exceptional h values. Thus X-x_e has order epsilon^(1/2), while Y has order epsilon^(-1/2).

## 3. These account for all sheets lost at this line

The general degree-nine eliminant P has leading X coefficient 30923764531200*(2h-g), which remains nonzero as epsilon tends to zero with h!=0. Its normalized coefficients are analytic there, so all nine X roots remain bounded. An escaping affine solution must therefore have T tending to zero and a finite X limit. The limit equation Gtilde=0 forces e(X)=0, hence X=x_e. Every escaping branch is captured by the local analysis above.

For Delta!=0 that local analysis has exactly one branch; the remaining affine fibre has length eight. At Delta=0 it has exactly two ramified branches; the remaining affine fibre has length seven. This agrees with the exact factorization of the specialized nonic: the spurious factor e occurs once, and on Delta=0 the degree-eight resultant contributes one additional simple spurious root at the same x_e. The length statements include multiplicities and do not require all bounded residual sheets to be simple.

The change of degree is therefore failure of properness in the affine a3 coordinate. It is not a degeneration detected by the old graph factor E41 alone. This calculation does not itself impose the additional stage-11 conditions; the separate certificate in `gamma_minus6.md` shows that no point of either residual affine fibre survives those conditions within the conditional family.
