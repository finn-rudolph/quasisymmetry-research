# Independent audit of the X28 terminal reduction

Evidence: written algebraic proofs below, supported by independent exact
polynomial identities in `audit_kernel.py` / `runs/audit_kernel.txt`.
The script does not import the implementation being audited.

## 1. The free binormal coefficient and its sign

Use the positively oriented frame `(n,b,t)` with axis speed `g>0` and
Frenet equations `n_phi=-g kappa t+g tau b`, `b_phi=-g tau n`.
The first section is

```
x1 = (a c, b c+d s, 0),     c=cos(theta), s=sin(theta), ad=1.
```

Here the scalar `b` is a section coefficient, not the binormal vector.
After E1 and E3 fix the tangential and normal components of `x_n`, the
linear contribution of its normal-plane displacement `(X,Y)` to E4 at
radial order `n` is exactly

```
g (d X_u - b X_v + a Y_v),       u=r c, v=r s.
```

Proof: with `A_u=(a,b,0)`, `A_v=(0,d,0)`, and axis tangent `(0,0,g)`,
differentiate the determinant in its first two slots. This gives
`det(H_u,A_v,t)+det(A_u,H_v,t)` and the displayed expression directly.
The `x_(n,phi)` term in the third slot first occurs one radial order later.
With `X` fixed and `a!=0`, integrate the required polynomial `Y_v` with
respect to `v`, holding `u` fixed. The only homogeneous degree-n freedom
is `f_n(phi) u^n`, i.e. `f_n c^n b` in the coefficient `x_n`.
This proves the claimed one-function residual freedom, with its sign.

## 2. Exact compatibility variation

Define

```
K_N = sum_(i+j=N; i,j>=1) [i D_i . x_(j,theta)
                              - j D_(i,theta) . x_j],
D_i = x_(i,phi)+sum_(2k<=i) iota_(2k) x_(i-2k,theta).
```

Set `nu=iota0`, `h=f c^n b`, and `N=n+1`, with `n>=2`. Holding all
lower geometry, the field-strength coefficients and profiles fixed gives

```
delta K_(n+1) = D1.h_theta - n D1_theta.h
                 + n (D h).x1_theta - (D h)_theta.x1.
```

There is no quadratic term: it would have radial degree `2n>n+1`.
Write the binormal component of `D1` as `U c+V s`, where

```
U=b'+g tau a+nu d,       V=d'-nu b.
```

The first two terms are `-n f V c^(n-1)`. In the last two terms,
the torsion contributions cancel, the `f'` contributions give
`n d f' c^(n-1)`, and the `nu f` contributions give

```
n nu b f c^(n-1) - n(n-1) nu d f c^(n-2) s.
```

Using `c^2+s^2=1` proves the exact identity

```
delta C_(n+1) = n/(n+1) * {
  [d f'-d' f+2 nu b f] c^(n-1)
  -(n-1) nu d f c^(n-2) s
},
```

where `C_(n+1)=K_(n+1)/(n+1)` in vacuum. The identity remains valid
with pressure if the lower beta, B and profile coefficients are fixed,
because the added pressure/current source has no dependence on `x_n`.
The variation itself does not need `ad=1`; that relation comes from the
zeroth-order geometry.

`audit_kernel.py` checks the identity for `n=2,...,8` as exact polynomial
identities over the rationals with all `a,b,d,a',b',d',g,kappa,tau,nu,f,f'`
independent. This is a supporting finite check; the preceding calculation
is the proof for every `n>=2`.

## 3. Second- and third-order eliminations

For `nu d!=0`, write the baseline second-order condition as
`C3*=A c+B s`. Then its sine coefficient fixes

```
f2 = 3 B/(2 nu d),
```

and the remaining necessary and sufficient condition is

```
A + (2/3)(d f2'-d' f2+2 nu b f2) = 0.
```

At the next order write the baseline in the homogeneous basis

```
C4*=H20 c^2+H11 c s+H02 s^2.
```

The mixed coefficient fixes `f3=2 H11/(3 nu d)`, and the remaining two
conditions are

```
H02=0,
H20+(3/4)(d f3'-d' f3+2 nu b f3)=0.
```

If instead `C4*=T0+Tc cos(2theta)+Ts sin(2theta)`, use
`H20=T0+Tc`, `H11=2 Ts`, `H02=T0-Tc`. Confusing the two bases would
introduce a factor of two in `f3`; both forms are recorded here to prevent
that error. These conclusions are pointwise polynomial equivalences,
not dimension counts. If the inputs are smooth periodic and `d` is nowhere
zero, the algebraically reconstructed `f2,f3` are smooth periodic too.

At `nu=0` the algebraic elimination fails. There is instead a first-order
ODE and a distinct periodic solvability condition. The nonresonant result
must not be used to rule out that case.

## 4. Pressure terminal identity

Let `S=(G+iota I)/B^2`, `I0=0`, and let E1 and E2 be the residuals

```
E1=Dx.x_r-r beta S,       E2=Dx.x_theta-I S.
```

The `x_N` contribution to `[E1]_(N-1)` is `N x0_phi.x_N`, and to
`[E2]_N` is `x0_phi.x_(N,theta)`. Consequently

```
C_N=[E2]_N-(1/N)partial_theta[E1]_(N-1)
```

is independent of `x_N`. Expanding the two sums, the coefficient of
`D_i.x_(j,theta)` becomes `N-j=i`; hence exactly

```
N C_N = K_N-N[IS]_N+partial_theta[beta S]_(N-2).
```

This verifies both the sign and the radial index of the pressure source.
The mixed derivatives used here commute, including in a theta-independent
moving frame. Each source term has theta degree at most `N-2`, since I
starts at radial degree2. The highest harmonics of K_N cancel because
their coefficient is `i j-j i=0`. Thus `C_N` belongs to the homogeneous
theta space of degree `N-2`, also with pressure.

## Scope

These are formal local coefficient identities with smooth periodic axis
data and a nonsingular first transverse section. Normal-component
elimination by E3 additionally needs nonzero axis curvature. They prove
neither that all third-order conditions are inconsistent, nor that a
formal tower converges to an exact field.

## 5. Audit of the complete vacuum recurrence

The completed `vacuum_reduction.md` was read and checked independently.
No correction was required. In detail:

- Its RZ is exactly E1 with terminal coefficient `n g Z_n`.
- RX follows from the terminal E3 contribution
  `2g Z_(n,phi)+g nu Z_(n,theta)-2g^2 kappa X_n`; the sign of Q_n is correct.
- RY is the determinant computation in section1 above. Its zero-v-term
  primitive fixes a legitimate convention, leaving precisely `f_n u^n`.
- The factor `q=u^2+v^2` in `j q Ttheta V_(n-2)` is necessary and correctly
  included. The division `K_N/(N q)` gives the unique degree-(N-2)
  homogeneous representative of the terminal condition.
- The conversion of section3's residuals into Q2/Q3 uses
  `d'/d=-a'/a` and `b/d=sigma` and gives the stated signs and factors.
- The shear contribution `(j/4)(3|Ttheta V1|^2+|V1|^2)` has coefficients
  `(j/4)(a^2+b^2+3d^2)`, `-j b d`,
  `(j/4)(3a^2+3b^2+d^2)` in the `(u^2,uv,v^2)` basis. The last multiplier
  is strictly positive for real data with `ad=1`; this justifies division
  in J-axis but supplies no sign-definite obstruction by itself.
- The integrating factor is `M=exp integral 2(a'/a+nu sigma)`; periodic
  `a!=0` gives `M(T)=exp(2nu integral sigma)`. The nonunit-monodromy
  boundary term and the unit-monodromy integral conditions are correct.
- The order-by-order equivalence to P4 is valid: the recurrence enforces
  E1/E3/E4 and C_n enforces E2; C4 supplies precisely the terminal
  condition for constructing V4. E5 is identically satisfied in vacuum.

The exact script additionally checks the first-order sigma numerator and
the three shear coefficients, without importing the construction.

## 6. Audit of the pressure source elimination

The completed `pressure_terminal.md` was also read and checked. P1 agrees
with section4's independent derivation. The beta coefficients, the
order-two profile mean equation, the order-three beta primitive, and the
displayed C3/C4 forcing coefficients are algebraically correct. In
particular the `11 eta^2/2` coefficient in Q4c is the sum of `3 eta^2/2`
from `g beta2_theta` and `4 eta^2` from `(S1 beta1)_theta`.

The homogeneous-mode integrating-factor relation at resonance has the
correct sign. The document explicitly restricts beta elimination to the
phi-independent particular branch, or assumes absence of periodic
nonzero-mode homogeneous solutions through degree3. It does not
incorrectly discard resonant beta branches.

To implement its pressure-modified Frenet recurrence, the precise
replacements in the vacuum formulas are:

```
Z_n=([beta S]_(n-2)-sum_(k=1)^(n-1) k D_(n-k).V_k)/(n g),
X_n=[2g Z_(n,phi)+g nu Ttheta Z_n
     +sum_(k=1)^(n-1) D_k.F_(n-k)-[G S]_n]/(2g^2 kappa),
H_(n-1)=S_(n-1)/g-Jlow_(n-1)/g-d X_(n,u)+b X_(n,v).
```

These are for n=2,3, where the possibly additional terminal shear term
vanishes because Z1=0. Each radial coefficient in these homogeneous
formulas is represented at its own degree; multiply the lower-degree
`[beta S]_(n-2)` by q when placing it in the degree-n Z_n numerator,
and homogenize flux-function coefficients in GS likewise. On the theta
unit circle the displayed expressions need no such notation.

The first-order pressure/current condition is

```
sigma'+nu(1+sigma^2+a^4)+2g(tau-I2)a^2=0.
```

It follows from section5's independently checked first numerator and
`K2=2g I2`. Pressure P does not appear at first order; current I2 does.
The free-binormal variation is unchanged, as proved in section2, so the
same f2/f3 eliminations are valid after the above source substitutions.

## 7. Audit of the general-n recurrence

The complete `higher_order_reduction.md` was audited. H0--H7 are correct
under their stated hypotheses, including their two-way finite formal
equivalence. In particular:

1. The formal zero-mean beta branch H1 solves E5 precisely when H0 holds.
   Induction under the stated absence of periodic homogeneous modes makes
   it necessary modulo flux gauge. No convergence or small-divisor result
   is being inferred.
2. In the homogeneous numerator for Z_n, `q[beta S]_(n-2)` is required;
   the factor q is present. All convolution terms have degree n.
3. E3's zeroth/positive-index pair contains the previously known term
   `g sum_(j>=1;2j<n) iota_(2j) q^j Ttheta Z_(n-2j)` in addition to
   the new `2g Z_n'+g nu Ttheta Z_n-2g^2 kappa X_n`. The term is present
   with the correct positive sign. At n=4 it is `g iota2 q Ttheta Z2`.
4. The degree-(n-1) determinant source is `S_(n-1)`, not the vacuum
   `g Q_(n-1)` unless I and pressure vanish. H4 uses the correct source.
5. Dividing the terminal angular polynomial by q gives
   `K_N/(Nq)-[IS]_N/q+(1/N)Ttheta[beta S]_(N-2)`. H5 has exactly
   these factors; all resulting terms have degree N-2.
6. With `R_(n+1)^*=sum c_k u^(n-1-k)v^k`, the exact variation proved
   in section2 fixes
   `f_n=(n+1)c1/[n(n-1)nu d]`. Its u^(n-1) equation is
   `(n-1)nu c0+c1'+2(a'/a+nu sigma)c1=0`, and the untouched terms are
   `c_k=0` for k>=2. This proves H6 for every n>=2, rather than merely
   the numerically audited small values.
7. Setting n=4 yields exactly H7, including `f4=5c1/(12nu d)`.
   Once those conditions hold, C5=0 supplies the terminal completion
   to formal P5. No extra claim about convergence or the zero set follows.

The resulting function count is correctly labelled bookkeeping, not
universal independence of the differential expressions.

## 8. Independent audit of the quadratic near-circle transform

The new Section8 of `vacuum_reduction.md` was independently recomputed.
The coefficient, radius scaling, sign, shooting argument, and invariance
under second-order axis corrections are correct.

Here is the computation without calling another script. Let
`gamma=(R+epsilon rho)e_R+epsilon zeta e_z`, with angular parameter theta.
Write its velocity/acceleration/jerk as `V0+epsilon V1`, etc. The
coefficients of the velocity-acceleration cross product are

```
C0=(0,0,R^2),
C1=(R zeta'', -R zeta', R(2rho-rho'')),
C2=(rho zeta''-2rho' zeta',
    zeta'(rho''-rho)-rho' zeta'',
    2(rho')^2-rho rho''+rho^2).
```

Dotting these with the corresponding jerk gives

```
N1=R^2(zeta'+zeta'''),
N2=R[(rho'''-2rho')zeta''
     +(2rho-4rho'')zeta'+(2rho-rho'')zeta'''].
```

The geometric integrand for `J=integral tau kappa^-2 ds` is
`N |gamma'|^7/|gamma' cross gamma''|^4`. Its prefactor is

```
1/R + epsilon(-rho+4rho'')/R^2 + O(epsilon^2).
```

Consequently the first integrand is `R(zeta'+zeta''')` and has zero
integral. The second integrand is

```
(rho'''-2rho')zeta''+rho zeta'+(rho+3rho'')zeta'''.
```

Periodic integration by parts gives exactly

```
J2=integral rho(zeta'+3zeta'''+2zeta''''') dtheta.
```

All powers of R cancel in this quadratic expression. This also has the
right dimensions: J is length squared and rho*zeta has length squared.
The denominator of the integrated sigma equation is
`2pi[1+sigma0^2+(eta0 R)^4]+O(epsilon)`, whereas its numerator is
`-2eta0^2 epsilon^2 J2+O(epsilon^3)`. Thus

```
nu2=-eta0^2 J2/[pi(1+sigma0^2+(eta0 R)^4)].
```

The transformation from theta to constant-speed Boozer angle does not
alter J because J is an arclength integral of geometric invariants. A
constant-speed reparametrization changes the denominator only by O(epsilon)
and therefore cannot change this quadratic coefficient.

For general real Fourier coefficients, this gives the useful independent
check

```
J2=pi sum_(n>=2) n(n^2-1)(2n^2-1)
                   [rho_(n,c) zeta_(n,s)-rho_(n,s) zeta_(n,c)].
```

In particular the paired cosine/sine coefficient at n=2 is 42pi A Z;
at n=1 it vanishes. Changing the sign of zeta changes the sign of J2,
so this quadratic expression is indefinite.

Finally DJ at the circle is zero for every periodic variation: normal
radial and vertical variations were just computed, and tangential
variations are infinitesimal reparametrizations of the invariant J.
For an arbitrary C2 epsilon-family with the same first variation,
the second derivative has the form `D^2J[h,h]+DJ[gamma''(0)]`; the last
term is zero. This proves that arbitrary second-order axis corrections
do not affect the displayed coefficient. The same observation makes
the coefficient unaffected by a smooth first-order change of eta.

The shooting implicit-function proof is valid: at the circle with fixed
sigma(0)=sigma0, the derivative of the period mismatch with respect to
nu is `-2pi[1+sigma0^2+(eta R)^4]`, which is nonzero. Smooth ODE dependence
on a compact period then gives the unique small periodic first-order
branch. This is solely a first-order near-axis result, not an assertion
of second-, third-, or fourth-order quasisymmetry.

## 9. Code audit of the nearly circular polynomial tool

`circular_reduced.py` was inspected independently without importing or
running its potentially heavy symbolic elimination. The formula and
bookkeeping audit found no error. This is a code/algebra audit, not a
claim that the program has classified every zero of the obstruction.

The tool fixes g=1, a circular zeroth-order axis with kappa0=1, sigma0=0,
and toroidal mode n=2. Its epsilon profiles are

```
kappa=1+epsilon cos(n phi)+epsilon^2 k2 cos(2n phi),
tau=epsilon z cos(n phi)+epsilon^2 t2 cos(2n phi),
sigma=epsilon s1 sin(n phi)+epsilon^2 s2 sin(2n phi),
I2=nu(1+eta^4)/(2eta^2).
```

The displayed s1 and s2 were independently checked by expanding H2.
At first order its cos(n phi) coefficient fixes

```
s1=[2nu(eta^4-1)-2eta^2 z]/n.
```

At epsilon squared its cos(2n phi) coefficient fixes

```
s2=[nu(3-7eta^4+s1^2)/2+2eta^2 z
      +2nu(eta^4-1)k2-2eta^2 t2]/(2n).
```

These are exactly the code formulas. In general a zero Fourier
coefficient remains at epsilon squared:

```
nu(s1^2+7eta^4-3)/2-2eta^2 z.
```

It is not enforced by the tool's sigma ansatz. This omission is harmless
for the requested epsilon-squared mode-2n obstruction, for the following
precise reason: the linearization at the axisymmetric base preserves
toroidal Fourier mode. Any epsilon-squared zero-mode correction therefore
changes only epsilon-squared mode0. Multiplying it by an epsilon-order
nonzero mode first contributes at epsilon cubed. The same applies to
omitted zero-mode changes of scalar profiles, axis speed, eta, and the
axis's mean curvature. It would be incorrect to describe the tool's
uncompleted coefficient family as a full second-order solution.

The implementation checks were:

- Keys `(u degree,v degree,Fourier multiplier,epsilon degree)` encode
  exact Fourier Laurent coefficients and homogeneous binary forms.
  `deriv(...,2)` uses `i*n*Fourier multiplier`, with the correct sign.
  The sine and cosine coefficients are exact rational complex numbers.
- Epsilon truncation is an ideal truncation. Radial products above degree5
  can safely be discarded for this computation: every required terminal
  K_N has N<=5, the determinant is projected to degree<=3, and no later
  operation differentiates a discarded high-degree product down into a
  retained radial degree. Ttheta preserves radial degree.
- The finite inverse of kappa is valid because its epsilon-zero term is1.
  `a=eta/kappa` and `d=kappa/eta` are mutually reciprocal to the retained
  epsilon order. `divq` performs exact division by u^2+v^2 and rejects a
  remainder.
- B1--B4 use the correct cosine binary forms. The binomial inverse-square
  series through fourth radial degree is complete. S, GS, and IS include
  every required G2/G4, I2/I4, and iota2 product, with the radial q factors.
- G2 and G4 are precisely the E5 mean conditions through radial degree2.
  The beta1/beta2 coefficients agree with P2. The odd-degree primitive
  beta3 is correct: Ttheta(u^2 v)=u^3-2u v^2 and
  Ttheta(v^3)=3u v^2. Its source includes both P2 and the iota2 shift.
- RZ includes q[beta S]_(n-2). RX includes the additional
  `iota2*q*Ttheta Z2` at n=4. RY uses S rather than vacuum Q, and the
  factor `d=1/a` is correct.
- The terminal function is exactly H5. Its final correction uses
  `f_n=(n+1)*a*c1/[n(n-1)nu]`, identical to H6, and the code checks that
  the u^(n-2)v coefficient vanishes after this correction.

The uncomputed beta4 and higher profile mean at P5 supply no missing term
in C5: C5 uses [beta S]_3. A full P5 completion would still have to impose
E5 at degree4, which on the chosen particular branch can use the next
free G/I/pressure profile coefficients and the nonzero-nu primitive.

Interpretation limits: eta, nu and P are fixed rational slices supplied
to the script, not free universal parameters. Scalar coefficients are
held epsilon-independent while extracting the displayed Fourier sectors.
The first-order axis perturbation contains only mode n, and the retained
quadratic correction only mode2n. Additional first-order harmonics or
resonant homogeneous beta modes require a separate calculation. A
nonzero mode2n compatibility on this slice is a necessary obstruction
irrespective of the omitted mean completion; a zero is not a proof of
existence of a full perturbation family.
