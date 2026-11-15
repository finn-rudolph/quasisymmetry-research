# Explicit Frenet elimination of the vacuum third-order tower

Evidence: **LEMMA (written proof)** for the formal algebraic equivalence below. This is not a field-existence or nonexistence theorem. No numerical assertions are used.

## Scope and conventions

Let a smooth closed regular axis have everywhere positive curvature, with a smooth periodic Frenet frame `(n,b,t)` and constant speed `g>0` in the Boozer toroidal angle `phi` of period `T`. The orientation is `n cross b=t`, and

```
t'=g kappa n,   n'=-g kappa t+g tau b,   b'=-g tau n.
```

Use `B0=1`, `psi=r^2/2`, vacuum data `I=beta=p'=0`, `G=g`. The helical poloidal angle is `theta`; its leading transform is `nu=iota0`, and its next coefficient is `j=iota2`. We assume `eta!=0` and `nu!=0`. Quasisymmetry means the prescribed homogeneous field-strength coefficients `b_n` have coefficients independent of `phi`, with `b1=eta cos(theta)`. There is no stellarator-symmetry assumption. All assertions concern finite smooth formal coefficients, not convergence. Nonzero `eta` already forces nonzero curvature in any regular solution of the first-order equations; the assumption is stated to define the frame and divisions globally.

A real homogeneous polynomial `V_n(u,v)` of degree n represents the coefficient `x_n(theta,phi)=V_n(cos(theta),sin(theta);phi)` in the frame `(n,b,t)`. Write `q=u^2+v^2` and

```
Ttheta = -v partial_u + u partial_v,
Omega(X,Y,Z)=(-g tau Y+g kappa Z, g tau X, -g kappa X),
F_n = partial_phi V_n + Omega V_n,
D_n = F_n + nu Ttheta V_n + j q Ttheta V_(n-2)   (n<=3),
```

where absent nonpositive `V` terms are zero. Multiplication by q in the shear term is essential: it homogenizes the degree-two radial shift. Let `Q_n` be the homogeneous degree-n coefficient of `(1+b1+b2+b3+...)^(-2)`. In particular,

```
Q1=-2 b1,
Q2=3 b1^2-2 b2,
Q3=-4 b1^3+6 b1 b2-2 b3.
```

## 1. First order: sigma and its exact periodic identity

Set

```
a=eta/kappa,  d=1/a,  b=d sigma,
V1=(a u, b u+d v, 0).
```

The first-order tower is equivalent to

```
sigma' + nu(1+sigma^2+a^4) + 2g tau a^2 = 0.             (S)
```

Proof. `E1_0` fixes the tangent component to zero. `E3_1` gives `kappa X1=eta u`. `E4_1` gives determinant one for the first-order transverse map, so its binormal component has precisely the displayed form. Let `V1=v_c cos(theta)+v_s sin(theta)`, with `v_c=(a,b,0)` and `v_s=(0,d,0)`. The remaining compatibility is

```
2 C2 = d b'-b d'+2g tau+nu(a^2+b^2+d^2).
```

Since `d b'-b d'=d^2 sigma'`, division by d^2 gives (S). This derives the sign of the torsion term directly in the stated Frenet convention.

Periodicity gives the exact necessary identity

```
nu integral_0^T (1+sigma^2+a^4) dphi
   = -2g integral_0^T tau a^2 dphi.                     (S-int)
```

The coefficient of nu is strictly positive. Thus a planar axis (`tau=0`) has `nu=0`; more generally the sign of nu is opposite the weighted torsion integral when it is nonzero. This excludes the planar-axis case from the nonresonant branch considered here, but it does not exclude a genuinely 3D closed axis. No unweighted total-torsion sign is assumed.

## 2. Algebraic reconstruction at orders n=2 and n=3

Assume lower orders have been reconstructed and their terminal compatibility holds. The following finite operations determine `V_n` up to a single scalar periodic function `f_n(phi)`.

First set

```
Z_n = -(1/(n g)) sum_(k=1)^(n-1) k D_(n-k).V_k.       (RZ)
```

For n=2,3 the D terms here contain no shear j. Next set

```
X_n = [2g partial_phi Z_n + g nu Ttheta Z_n
       + sum_(k=1)^(n-1) D_k.F_(n-k) - g^2 Q_n]
       /(2g^2 kappa).                                (RX)
```

In these two orders the potentially additional shear term `g j q Ttheta Z_(n-2)` is zero, since `Z1=0`.

To fix the binormal component, let `W_<n=sum_(k=1)^(n-1) V_k`. Define the homogeneous polynomial

```
Jlow_(n-1) = degree_(n-1) det(partial_u W_<n,
                             partial_v W_<n,
                             g e_t + sum_(k=1)^(n-1) F_k),
H_(n-1) = Q_(n-1) - Jlow_(n-1)/g
          - d partial_u X_n + b partial_v X_n.
```

Take the ordinary polynomial primitive in v with zero v-independent term:

```
Y_n^*(u,v) = (1/a) integral_0^v H_(n-1)(u,z) dz,
V_n^*=(X_n,Y_n^*,Z_n),
V_n=V_n^* + f_n u^n e_b.                             (RY)
```

All operations preserve homogeneity and periodic smoothness.

Proof. The terminal part of `E1_(n-1)` is `n g Z_n`, giving (RZ). The part of `E3_n` involving the new coefficient is

```
2g partial_phi Z_n + g nu Ttheta Z_n -2g^2 kappa X_n;
```

the remaining known part is the sum in (RX), while the right side is `g^2 Q_n`. This gives (RX). For the coordinate Jacobian it is useful to use Cartesian transverse variables `(r cos(theta),r sin(theta))`. Dividing `E4` by r gives `det(x_u,x_v,x_phi)=g/B^2`. Its degree-(n-1) contribution from `V_n` is

```
g[d partial_u X_n -b partial_v X_n +a partial_v Y_n].
```

The new tangent component contributes zero because the axis derivative is tangential. A term containing `F_n` has degree at least n and cannot contribute at degree n-1. This proves (RY); the kernel of `partial_v` on degree-n homogeneous polynomials is exactly the line spanned by `u^n`.

Consequently no arbitrary lower-order shape functions remain once the terminal compatibilities determine the f's. The B2/B3 coefficients, eta, nu, j and the initial value of sigma are numbers; kappa and tau encode the axis.

## 3. The universal last-function formula

Define the homogeneous numerator

```
K_N = sum_(A+B=N; A,B>=1)
       [A D_A.Ttheta V_B - B Ttheta D_A.V_B].
```

The highest theta harmonics vanish term by term; hence the homogeneous polynomial `K_N` is divisible by q. Define the reduced terminal polynomial

```
R_N = K_N/(N q),      degree R_N=N-2.                 (C)
```

Its restriction to the unit circle is exactly X8's terminal compatibility C_N. Thus `R_N=0` is equivalent to it. Divisibility also follows from the elementary fact that the kernel of the top-harmonic projection on degree-N real binary forms is `q` times the degree-(N-2) forms.

For `n=2,3`, insert `V_n=V_n^*+f_n u^n e_b` into `R_(n+1)`. Its exact change is

```
delta R_(n+1) = n/(n+1) *
 { [d f_n' - d' f_n + 2nu b f_n] u^(n-1)
   -(n-1) nu d f_n u^(n-2) v }.                     (V)
```

Proof. Only the radial pairs `(1,n)` and `(n,1)` change. Before division by `n+1`, their contributions on the unit circle are

```
D1.(f u^n e_b)_theta - n D1_theta.(f u^n e_b)
 + n D(f u^n e_b).V1_theta - D(f u^n e_b)_theta.V1.
```

The first two terms equal `-n f(d'-nu b)u^(n-1)`. The last two equal
`n(d f'+nu b f)u^(n-1)-n(n-1)nu d f u^(n-2)v`.
The torsion contributions cancel. The use of `u^2+v^2=1` in this computation corresponds precisely to dividing the homogeneous numerator by q. This proves (V), including every coefficient and sign.

## 4. Fully eliminated second- and third-order conditions

At n=2, form `V2^*` by (RZ,RX,RY) and compute

```
R3|_(f2=0) = A2 u+B2 v.
```

Here `B2` in this display is a residual coefficient, not the prescribed field polynomial b2. Then the unique possible free function and the only remaining condition are

```
f2=3 B2/(2nu d),
nu A2 + B2' + 2(a'/a+nu sigma) B2 = 0.              (Q2)
```

At n=3, use this full V2, form `V3^*`, and compute

```
R4|_(f3=0) = A3 u^2+B3 u v+C3 v^2.
```

The unique possible free function and the two remaining conditions are

```
f3=2 B3/(3nu d),
C3=0,
2nu A3+B3'+2(a'/a+nu sigma) B3=0.                  (Q3)
```

Proof. Compare the coefficient of v in (V) for n=2 and the coefficient of uv for n=3. Because `nu*d!=0`, these fix f2 and f3 algebraically. Substitute into the coefficient of u or u^2. The v^2 coefficient is unaffected at n=3. These substitutions give precisely (Q2,Q3).

This is an explicit differential test **on the axis and constants only**: solve the single Riccati equation (S) for a periodic sigma, then evaluate a finite list of polynomial products, derivatives, divisions by nonvanishing functions, and polynomial primitives. There are no unknown second- or third-order geometric functions left. The formula is more compact than its fully expanded rational differential expression; it is not merely the uneliminated C4 expression.

Conversely, any smooth periodic data satisfying (S),(Q2),(Q3) reconstruct V1,V2,V3 solving all lower vacuum tower equations, with the prescribed QS b1,b2,b3. X8's terminal-completion proof then produces a smooth periodic V4 and prescribed QS b4 for a formal P4 completion. To see no equations were omitted, E1/E3/E4 are enforced by construction and E2 at each order is equivalent to the corresponding terminal compatibility after E1. The top E1/E3/E4 completion uses nonzero curvature. This is a finite formal equivalence, not an all-order solution.

## 5. Elimination of the shear constant and Fredholm form

V2 and V3^* are independent of `j=iota2`. Its only contribution to R4 is

```
(j/4) [3 |Ttheta V1|^2+|V1|^2].                    (J)
```

Proof: only D3 changes, by `j q Ttheta V1`, in the `(3,1)` pair of K4. Since `Ttheta^2 V1=-V1`, division by `4q` gives (J).

Write A3^0,B3^0,C3^0 for the shear-zero residual. Then

```
A3=A3^0+(j/4)(a^2+b^2+3d^2),
B3=B3^0-j b d,
C3=C3^0+(j/4)(3a^2+3b^2+d^2).
```

The last multiplier is strictly positive. Thus the first third-order condition is exactly

```
j = -4 C3^0/(3a^2+3b^2+d^2),                       (J-axis)
```

and the right side must be independent of phi. This removes j as a free constant and replaces it by an explicit axis condition. It also shows why a positive coefficient of shear alone cannot prove nonexistence: the scalar j is free and can cancel either sign of C3^0 at one point. The constancy and remaining (Q3) condition are the unresolved differential restrictions.

For either Q2 or the derivative condition in Q3, put

```
h=2(a'/a+nu sigma),
M(phi)=exp(integral_0^phi h(s) ds).
```

Then Q2 says `(M B2)'=-nu M A2`, and Q3 says `(M B3)'=-2nu M A3`. Since a is periodic, `M(T)=exp(2nu integral sigma)`. If this equals 1, periodicity implies the Fredholm conditions

```
integral_0^T M A2 dphi=0,
integral_0^T M A3 dphi=0.                           (F)
```

They are necessary, not sufficient, because the pointwise equations must still hold. The condition `M(T)=1` holds, for example, for a stellarator-symmetric parametrization with periodic odd sigma. Without it the exact condition is instead

```
[M(T)-1] Bn(0) = -(n-1)nu integral_0^T M An dphi
```

for n=2,3. The weight M is positive, but A2 and A3 have no sign established here. Therefore these integrals are not a positivity obstruction. They isolate the precise missing ingredient in that approach.

## What is not established

The reduced axis conditions have not been shown inconsistent for every closed nonplanar axis, nor has a nonplanar axis solving all of them been constructed exactly. No universal fourth-order or all-order nonexistence theorem follows from the functional count. The resonant case nu=0 needs a separate analysis because the algebraic divisions fixing f2,f3 fail. Curvature zeros and eta=0 are outside this statement. Formal coefficients do not supply convergence, an exact field, or the full acceptance tests.

### Closure when curvature and torsion are treated as the unknowns

If kappa and tau are prescribed as periodic functions rather than obtained from a given closed axis, periodicity alone is insufficient. With the matrix acting on components in the ordered frame (n,b,t), define

```
Omega = [[0,-g tau,g kappa],[g tau,0,0],[-g kappa,0,0]],
Q'=Q Omega,     Q(0)=Id.
```

The exact additional closing conditions are

```
Q(T)=Id,     integral_0^T Q(phi)e_t dphi=0.
```

Indeed the columns of Q obey the Frenet equations and are orthonormal since Omega is skew. Integrating gamma'=g Q e_t then gives a regular curve with the specified curvature and torsion. The second displayed condition closes its position, and the first closes all frame derivatives because the coefficients are periodic. Conversely any smooth closed axis of nonzero curvature has a periodic Frenet frame and satisfies both conditions. These tests give a closed parametrized curve; embeddedness must additionally be checked. The scalar QS conditions must be imposed together with this holonomy and displacement test when searching directly in (kappa,tau). No implication that the scalar conditions force these closing conditions is asserted.

## 6. Rigorous singular limit for smooth nearly circular vacuum axes

Suppose `gamma_epsilon(phi)` is a C2 family in epsilon of C3 periodic regular axis curves, with constant speed `g_epsilon` and period `2pi`, and

```
gamma_0(phi)=R(cos phi,sin phi,0),       R>0.
```

Suppose `eta_epsilon` is bounded and C2 in epsilon, and for every sufficiently small epsilon the vacuum first-order QS system has a periodic sigma and transform `nu_epsilon`. Then

```
nu_epsilon = O(epsilon^2).                            (NC)
```

No uniform bound on sigma is required for this upper estimate. The assertion is about a smooth axis family and a bounded eta family, and does not cover singular shape/eta scalings.

Proof. Write the first variation as

```
delta gamma = rho(phi) e_R + lambda(phi) e_phi + zeta(phi) e_z.
```

For any parametrization, torsion is
`tau=((gamma' cross gamma'').gamma''')/|gamma' cross gamma''|^2`.
The first variation due to the planar part is zero, since every planar curve has zero torsion. For the zeta part,

```
gamma0'=R e_phi, gamma0''=-R e_R, gamma0'''=-R e_phi,
delta(gamma' cross gamma'')=-R zeta' e_phi+R zeta'' e_R.
```

The first variation of the torsion numerator is consequently
`R^2(zeta'+zeta''')`; its denominator at epsilon0 is `R^4`. Hence

```
tau_epsilon = epsilon (zeta'+zeta''')/R^2 + O(epsilon^2),
integral_0^(2pi) tau_1 dphi=0.
```

The curvature is `1/R+O(epsilon)` and remains positive. Thus
`a_epsilon^2=eta_epsilon^2/kappa_epsilon^2=a0^2+O(epsilon)`, with constant `a0^2`, and

```
integral a_epsilon^2 tau_epsilon dphi = O(epsilon^2).
```

Equation (S-int) gives

```
|nu_epsilon| <= (2g_epsilon/(2pi))
                 |integral a_epsilon^2 tau_epsilon dphi|,
```

because `integral(1+sigma^2+a^4)>=2pi`. The speeds remain bounded and positive near the circle. This proves (NC).

A nonzero O(1) transform therefore cannot persist along a smooth bounded first-order vacuum family approaching a circle. In particular, the nonresonant divisions in (Q2,Q3) become singular in this limit. This justifies treating a genuinely 3D vacuum axis separately from a regular perturbation of a nonresonant axisymmetric seed; it does not decide the nonlinear near-circle obstruction or exclude a transform of order epsilon^2.

## 7. Exact arithmetic control: local helical axis

The recurrence was independently exercised by `vacuum_constant_control.py`, with output `runs/vacuum_constant_control.txt`. This is **exact symbolic validation**, not numerical evidence and not a candidate field. Choose constant data

```
g=kappa=eta=nu=1, tau=-1, sigma=0,
b1=u, b2=v^2/2, b3=3u^3/2, b4=0, j=-5/2.
```

The constant-curvature, constant-nonzero-torsion axis is a helix and is not closed. Its reconstructed homogeneous vectors are

```
V1 = (u, v, 0),
V2 = (-u^2+v^2/2, uv, 0),
V3 = ((u^3+9uv^2)/2,
      (9u^2v-8v^3)/6,
      (-4u^2v+v^3)/2),
V4 = (-9u^4/2+27u^2v^2-83v^4/24,
      17u^3v-107uv^3/6,
      -5u^3v/2+13uv^3/3).
```

Substitution over the rationals gives identically zero for every E1/E2/E3/E4 block retained by P4; E5 is identically zero in vacuum. The script reconstructs the coefficients and performs this substitution rather than assuming any untested identity. The resulting local formal configuration has Euclidean helical symmetry. It verifies the derivative signs and shear terms in the elimination and illustrates that global closure is indispensable to a universal nonexistence argument. It makes no assertion about a convergent all-orders vacuum field or nested compact tori.

## 8. Explicit quadratic transform for nearly circular vacuum axes

This is a refinement of (NC), **not** M10's fourth-order Lyapunov--Schmidt obstruction. It determines the first-order vacuum transform on a smooth near-circle branch.

Let rho and zeta be C5, real, 2pi-periodic functions and consider the closed axes

```
gamma_epsilon(theta)=(R+epsilon rho(theta)) e_R(theta)
                      +epsilon zeta(theta) e_z,       R>0.
```

For sufficiently small epsilon they are embedded, have nonzero curvature, and may be reparametrized by the constant-speed Boozer angle phi. Fix `eta!=0` and the initial value `sigma(0)=sigma0`. There is a unique small smooth choice `nu_epsilon` for which the first-order vacuum sigma equation has a periodic solution near the constant circle solution, and

```
nu_epsilon = -epsilon^2 eta^2 /[pi(1+sigma0^2+(eta R)^4)]
             * integral_0^(2pi)
                  rho (zeta'+3zeta'''+2zeta''''') dtheta
             + O(epsilon^3).                         (NC2)
```

For a single paired mode `rho=A cos(n theta)`, `zeta=Z sin(n theta)`,

```
nu_epsilon = -epsilon^2 eta^2 A Z
               * n(n^2-1)(2n^2-1)
               /[1+sigma0^2+(eta R)^4]
               + O(epsilon^3).                      (NC-mode)
```

Proof of periodic first-order solvability. In the constant-speed coordinate, solve (S) with the fixed initial sigma0 and define `H(epsilon,nu)=sigma(2pi)-sigma0`. For `(epsilon,nu)=(0,0)`, sigma is constant and H=0. Differentiating the ODE with respect to nu there gives `y'=-(1+sigma0^2+(eta R)^4)`, `y(0)=0`, hence `H_nu=-2pi(1+sigma0^2+(eta R)^4)!=0`. ODE smooth dependence on a compact time interval and the ordinary implicit-function theorem give the asserted unique small periodic branch. This is a first-order formal construction only.

For the coefficient, write the exact integral identity in parameter-invariant form:

```
nu integral_0^(2pi) (1+sigma^2+eta^4/kappa^4) dphi
       = -2eta^2 integral_axis (tau/kappa^2) ds.       (I)
```

Let primes in the remainder of this proof denote derivatives in theta. In the rotating cylindrical frame the first three derivatives of the axis are

```
gamma'  = (epsilon rho', R+epsilon rho, epsilon zeta'),
gamma'' = (-R+epsilon(rho''-rho), 2epsilon rho', epsilon zeta''),
gamma'''= (epsilon(rho'''-3rho'),
           -R+epsilon(3rho''-rho), epsilon zeta''').
```

Set `N=(gamma' cross gamma'').gamma'''`. Then

```
N1=R^2(zeta'+zeta'''),
N2=R[(rho'''-2rho')zeta''-(4rho''-2rho)zeta'
      +(2rho-rho'')zeta'''],
```

where the subscripts denote epsilon coefficients. Since
`(tau/kappa^2) ds = N |gamma'|^7/|gamma' cross gamma''|^4 dtheta`, and

```
|gamma'|^7/|gamma' cross gamma''|^4
      = R^-1 [1+epsilon(-rho+4rho'')/R]+O(epsilon^2),
```

the first coefficient integrates to zero and the second integrand is

```
(rho'''-2rho')zeta''+rho zeta'+(rho+3rho'')zeta'''.
```

It differs from `rho(zeta'+3zeta'''+2zeta''''')` by the derivative of
`rho''zeta''-2rho zeta''+2rho'zeta'''-2rho zeta''''`, so the integrals agree by periodicity. The denominator of (I) tends to `2pi(1+sigma0^2+(eta R)^4)`. Substitution proves (NC2). Evaluating the derivatives of `Z sin(n theta)` and integrating cos-squared proves (NC-mode). QED.

The first-variation and second-variation algebra, and modes n=1,2,3,4, are independently checked exactly in `vacuum_near_circle.py` / `runs/vacuum_near_circle.txt`. The quadratic integral is indefinite: reversing the sign of zeta reverses it. It can also vanish on nontrivial perturbations, for example when rho=0 or the radial and vertical Fourier modes are orthogonal. Those cases merely start transform at higher order; they do not establish any higher-order QS construction. No universal sign obstruction to third-order QS follows.

The coefficient in (NC2) also applies to a general smooth near-circle family with the same first normal variation, including arbitrary second-order axis corrections. Indeed the first variation of the invariant functional `integral tau/kappa^2 ds` is zero for every variation at the circle, as Section6 shows. In its second variation the acceleration of the chosen axis family therefore contributes zero. A tangential first variation is removed by reparametrization of this invariant integral. A smoothly varying eta likewise changes no quadratic coefficient, because it multiplies a quantity already of order epsilon^2. These extensions still require a smooth family, not a singular near-circle scaling.
