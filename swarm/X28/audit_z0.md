# Exact exclusion of the z=0 nearly circular stratum

**Evidence: LEMMA, exact rational algebra with a written proof and a
compact finite-field Bezout certificate.** This uses the proved Frenet
recurrence in `higher_order_reduction.md` and the audited polynomial
implementation `circular_parametric.py`.

## Statement and hypotheses

Fix the same normalization, stellarator symmetry, and pure first axis
mode as in `circular_theorem.md`, with `g=1`, `eta=-1`, `sigma0=0` and
real `nu!=0`. Now impose zero first torsion variation:

```
kappa=1+epsilon cos(2phi)+O(epsilon^2),
tau=O(epsilon^2),                    z=0.
```

Pressure P and all higher scalar profile/strength data are free real
numbers. Use the phi-independent particular beta branch. It is forced
if there are no periodic homogeneous magnetic differential modes through
degree3, for example if `m*nu` is not an integer for m=1,2,3. At the
other resonances the result concerns this particular branch and does
not silently remove other possible beta coefficients.

**There is no C2 axis-amplitude family of formal P5 solutions under
these hypotheses**, even after arbitrary second-order axis and scalar
corrections are allowed. The obstruction is at epsilon squared in
toroidal mode4. No exact spatial field or universal QS nonexistence
assertion is made.

## 1. Solving every possible first-order branch

The exact reduced system has the eleven unknowns and equations defined
in `circular_theorem.md`. Specialize z=0 **before** division. The
two order-two equations have determinant `-16nu^2/3` in `(b20,b2c)` and
give

```
b20=-(2P nu^2+2P+2nu^4-5nu^2)/(4nu^2),
b2c=(4P-nu^2-4)/(12nu^2).
```

The four order-three equations have coefficient matrix in
`(b31,b33,j,I4)`

```
[ 4nu,  6nu,  1/2,  0 ],
[ 2nu,    0,    1, -1 ],
[   0, -6nu, -1/2,  0 ],
[-2nu,    0,    1, -1 ].
```

It has rank3 and left null vector `(1,-1,1,1)`. Pairing the exact right
side with this vector gives the necessary compatibility

```
[P A(nu)+B(nu)]/(2nu^3)=0,
A(nu)=2nu^4+14nu^2-3,
B(nu)=nu^6-14nu^4-10nu^2+6.
```

There is no lost A=0 branch. Put x=nu^2, A=2x^2+14x-3 and
B=x^3-14x^2-10x+6. The exact identity

```
2B=(x-21)A+277x-51
```

would force x=51/277 at a common root, but
`A(51/277)=-27207/76729!=0`. Thus A and B have no common root,
and every possible first-order branch satisfies P=-B/A with A!=0.

After this substitution, the first three order-three rows have
determinant `-24nu^2` in `(b31,b33,I4)`, leaving only j free. The five
order-four equations are then linear in

```
(b40,b42,b44,P2,j)
```

and have determinant

```
-16384nu(10nu^2+1)/625.
```

For every real nu!=0 it is nonzero. Consequently every lower datum is
a unique rational function of nu; no free I4 or other lower-profile
direction is lost. For reference,

```
j=(1668nu^16+7500nu^14-28275nu^12+33565nu^10
   +83225nu^8-32509nu^6+8449nu^4-840nu^2-180)
  /[12nu^3(10nu^2+1)(2nu^4+14nu^2-3)^2].
```

The scripts `audit_z0_explore.py`, `audit_z0_stage4.py`, and
`audit_z0_quadratic.py` implement these exact linear solves directly
from the unsolved parametric recurrence. The last script substitutes
the results into all eleven original equations and proves that they
vanish identically in Q(nu). Their logs record the matrices and every
denominator factor relevant to the argument.

## 2. Two incompatible quadratic minors

At second order leave the mode4 axis coefficients k2,t2 free. The
first three reduced rows (physical orders2,3,3, in coefficient order
`u`, `v^2`, `u^2`) give an augmented determinant

```
D0=-R(nu^2)/[8nu^2(10nu^2+1)^2 A(nu)^4].
```

Replace its last row by the physical-order4 coefficient of v^3. The
new determinant is

```
D1=-S(nu^2)/[120nu(10nu^2+1)^2 A(nu)^4].
```

The integer polynomials R and S, in **ascending** coefficient order,
are

```
R = [-9259272,-72736164,1060590672,2859128514,-47562931864,
     110842260833,2760243384,-74347783671,22557495534,-5916441930,
     1562077630,50117440,-133900496,283808,1636320],

S = [-172432800,-1703267352,26256389760,69460408332,-1539198823275,
     4544160861493,-1079159159686,-3666867442283,2942552997584,
     -654874593505,-105622045782,4478284852,-463078976,
     1023574688,179811552,4961280].
```

These determinants are computed over Q(nu) by
`audit_z0_quadratic.py` and `audit_z0_extra.py`. The former uses the
unsolved epsilon-squared recurrence through physical order3; the latter
uses its first physical-order4 row. No generic formula dividing by z
is used.

R and S are coprime. A short independently reproducible certificate is
available modulo101. Their reductions have the following coefficient
arrays, again ascending:

```
r=[4,97,75,11,54,6,42,100,95,3,15,28,52,99,19],
s=[56,82,5,17,35,96,70,58,90,62,48,99,65,86,40,59],
u=[94,95,24,75,88,82,61,99,60,76,10,13,67,81,94],
v=[42,25,30,19,53,45,85,4,6,87,38,98,54,81].
```

Polynomial multiplication gives `u*r+v*s=1` over F101[x]. Both original
degrees,14 and15, are preserved because their leading residues19 and59
are nonzero. Hence R and S have no nonconstant common factor over Q.
This certificate is checked by `audit_z0_gcd.py` and recorded in
`runs/audit_z0_gcd.json` / `.txt`; the script also independently matches
the printed integer coefficient arrays to the previously computed
determinants.

A second agent independently re-expanded both three-by-three
determinants using their six signed products, matched the two rational
expressions, and checked coprimality both over Q and modulo101 with
preserved degrees. See `circular_z0_independent_check.py` and
`runs/circular_z0_independent_check.txt`. It also independently checked
that A and B are coprime.

At a real admissible nu every denominator in D0,D1 is nonzero. If both
augmented minors vanished, R and S would have the common root nu^2,
contrary to the Bezout certificate. At least one augmented minor is
therefore nonzero. A linear system with the two unknowns k2,t2 cannot
have an augmented rank of3. This proves the claimed second-order
incompatibility for every real nu!=0 and every P.

## Scope of the exclusion

The zero-Fourier epsilon-squared Riccati correction and other
second-order axis modes are not imposed. Dropping them only weakens
the necessary system: at an axisymmetric base their linear effects
preserve toroidal Fourier mode and cannot change mode4. Higher scalar
profiles have mode0 and cannot repair the displayed augmented minors.
The previous recurrence proves that terminal geometry and B5 do not
enter C5.

The result excludes the z=0 denominator stratum at eta=-1 under the
stated pure leading mode and beta hypotheses. It does not settle
generic nonzero z, the nu=0 limit, other eta values or leading modes,
or resonant beta branches outside the stated particular solution.
