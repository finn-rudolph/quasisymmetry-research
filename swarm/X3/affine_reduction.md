# Affine reduction of vacuum witness jets

Evidence: elementary algebra, not a nonexistence result. Exact hypotheses and proof below.

Let chi be a scalar formal jet and u a vector formal jet at one point of Euclidean R^3. Impose harmonicity of chi identically, and truncate

    div u = 0, [u, grad chi] = 0, u.grad chi = 1.

The homogeneous degree-k part of chi has level k; the homogeneous degree-(k-1) part of u has level k. At stage L retain chi through degree L and u through degree L-1. Retain div u and the bracket through degree L-2, and the dot product through degree L-1. Every quadratic term in a level-l equation has factor levels summing to l+1.

## Lemma 1 (correct cutoff)

If the free variables split into low levels <h and high levels >=h, and 2h>L+1, every stage-L equation is affine in the high variables, with coefficients polynomial in the low variables. This holds over any field in which the finite harmonic parametrization is defined.

Proof. A quadratic monomial containing two high variables has level sum >=2h>L+1, so contributes only to an equation of level >L. No such monomial is retained. The linear divergence equations are affine already. The constant -1 in the level-1 dot equation is unchanged. This proves the claim.

The sharp uniform integer cutoff is h=floor((L+1)/2)+1. In particular h=6 at stages 9 and 10. The inherited shorthand "levels > L/2" fails at odd L: level-5 chi and level-5 u multiply in the level-9 dot equation, for example chi=x^5-10*x^3*z^2+5*x*z^4 and u=(x^4,0,0), whose dot product contains 5*x^8. This example is harmonic in chi. It concerns the affine property of the equation map, not a solution.

## Lemma 2 (complete elimination over the reals)

Write the scaled equation map as F(x,y)=b(x)+A(x)y, with x low variables and y high variables. Let A^+ be the Moore-Penrose inverse and P=I-AA^+. The stage equations admit a high completion iff

    r(x)=P(x)b(x)=0.

When this holds, all completions are y=-A^+b+ker A.

Proof. The condition Pb=0 is precisely b in range A. The stated solution and homogeneous freedom follow. No integrability or syzygy rows need to be discarded. Positive fixed row weights and invertible fixed column weights do not change the zero set.

## Lemma 3 (derivative on a constant-rank stratum)

At y*=-A^+b let J_x be the partial derivative of F with respect to x while holding y* fixed. Then

    dr = P J_x dx - (A^+)^T (dA)^T r.

Proof. Differentiate r=Pb and use dP= -P(dA)A^+ -(A^+)^T(dA)^T P. Combining P db-P(dA)A^+b gives P J_x dx. The second term is as displayed. This uses constant rank so A^+ is differentiable. The formula is an ambient residual derivative and includes the change of the residual frame. Since the original system is quadratic, (dA)^T r is the high-low block of the Hessian of the scalar r.F, acting on dx.

`reduced.py` implements these formulas, using all rows. `check_reduced.py` checks the independent sparse assembly and the derivative against M16 and centered finite differences. The implementation's SVD rank threshold is numerical; its computed ranks are CLAIMs, not consequences of these lemmas.

## Search restrictions

The initial numerical searches freeze all level-1 data. After Euclidean rotations and chi scaling, a residual physical invariant is |B0 x u0|, so freezing level 1 is an additional restriction and cannot establish a theorem for all jets. Spatial scaling fixes ||Hess chi(0)||=1. Guard penalties require the base-point strain norm, signed G0 and |grad F x grad G| to remain at least a prescribed fraction of their starting values. A finite penalty is not a rigorous inequality certificate: actual final values must be checked. Finite numerical minima do not prove emptiness of a stratum.

## Lemma 4 (explicit first derivative normal form on G0 != 0)

Assume the stage-2 equations hold over the reals, B0 !=0 and C=u0.B0=1, with G0=B0.grad|B|^2 !=0. After a rotation and chi scaling, arrange B0=(0,0,1) and u0=(a,0,1), a>0. Write H=Hess chi(0), U_ij=partial_j u_i(0). Then all stage-2 solutions, with this level-1 data, are exactly

    H = [[h11, h12, h13],
         [h12, -h11+a*h13, h23],
         [h13, h23, -a*h13]],

    U = [[s, t+w, a*h11+h13],
         [t-w, -s, a*h12+h23],
         [-a*h11-h13, -a*h12-h23, 0]].

Here h11,h12,h13,h23,s,t,w are arbitrary real numbers, with h13 !=0. In particular

    G0=-2*a*h13,  ||sym U||_F^2=2*(s^2+t^2).

Proof. Harmonicity says tr H=0. The derivative of u.B=1 is H u0+U^T B0=0. The bracket is H u0-U B0=0. Adding the equations gives (U+U^T)B0=0, so the symmetric part of U has zero third row/column. The divergence constraint makes its two transverse diagonal entries opposite. The third component of H u0=U B0 therefore gives a*H13+H33=0, and harmonicity fixes H22=-H11+a*H13. The other two components determine U13 and U23; antisymmetry in the third row determines U31 and U32. The sole remaining skew parameter is w. This yields precisely the displayed formulas, and substitution proves sufficiency. Finally G0=2 B0^T H B0=-2*a*h13. If a=0, the same equations would force G0=0, excluded. The transverse rotation allows a>0.

Spatial rescaling chi(x)->chi(lambda*x)/lambda, u(x)->u(lambda*x) with lambda !=0 scales H and U by lambda and preserves the witness system. Thus h13 can further be set to 1; this is a rational normal form on this stratum, with G0=-2a. Nonzero base-point strain is exactly s^2+t^2>0. No assertion about higher-level compatibility follows from this normal form.
