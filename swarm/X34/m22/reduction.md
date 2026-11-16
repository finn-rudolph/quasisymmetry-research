# Proposed polynomial reduction of M22's generic B(9) ideal

Scope: the 46 rational compatibility polynomials in
`swarm/M22/runs/certb_1s1s1s1sm1_L9.sing`, generated from the invariant
vacuum stage-9 equations with zero strain through the permitted orders
on the symmetry line, at `(a,h,k,r,t)=(1,1,1,1,-1)`.
No other second jet is covered. The raw Singular lift of this ideal is
already running on the cluster (job 29267109); it is not duplicated here.

Write the original active coordinates as
`u=k3v0, v=k3v1, w=k3v3, k=k4v0, a=k4v1, b=k4v2, k5,k6,k7`.
The first polynomial is

```
4*((2u-3)*v+(12u+3)*w).
```
Let `A=2u-3`, `B=12u+3`. Since `B-6A=21`, the equation
`Av+Bw=0` is globally parametrized over any characteristic-zero field by

```
v=B*t, w=-A*t, t=(v+6w)/21.
```
Indeed `B*t-v=2*(Av+Bw)/7` and `-A*t-w=-(Av+Bw)/21`.
This is a polynomial isomorphism after quotient by the first equation,
not a generic substitution requiring `A` or `B` nonzero. In particular
`v=w=0` iff `t=0`. The desired conclusion B(9) is therefore equivalent
to absence of solutions with `t!=0`.

After this first substitution, the third original generator is

```
(12u+3)*a-(4u+15)*b+R(u,t,k),
```
where the script computes R exactly. For `C=12u+3,D=-(4u+15)` we have
`C+3D=-42`. Its solution set is globally parametrized by

```
a=R/42+D*q, b=R/14-C*q,
q=(b-3a)/42.
```
(The signs in a generated substitution must be checked against the
convention `C*a+D*b+R=0`: the displayed particular solution gives
`C*(R/42)+D*(R/14)=-R`.)

On `t!=0`, one can next write `q=t*d`. Every remaining equation vanishes
when `t=q=0`, as can be verified by exact multiplication; hence every
transformed equation is divisible by `t`. Dividing it is valid on this
branch and can substantially lower both degree and coefficient growth.
The file `two_pivots.py` performs these substitutions and exports the
result. Exclusion would require an exact unit-ideal certificate for the
quotient equations. A finite-field unit ideal alone is insufficient.

Current evidence: algebraic reduction only; no characteristic-zero B(9)
certificate is asserted by this note before completion of the final
unit-ideal step and independent verification.

## Completed exact work

The independent exact replay and full source regeneration pass in
`verify_reduction.txt`. The boundary `4*k3v0-13=0` now has a checked
46-term Bezout identity over Q, proving the finite-jet vanishing result
stated with its full hypotheses in `theorem.md`.
The complementary necessary ideal has ten equations in four variables;
a direct rational Singular lift timed out at 110 seconds. This timeout
proves nothing. Its low-degree structure is better seen over
Q(k3v0): three polynomial variables of degree at most four. The separate
parameter-lift tool and cluster job retain denominators so that any
result has an explicit exceptional cubic locus.
