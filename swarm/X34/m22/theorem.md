# Exact boundary result for M22's generic zero-strain B(9) slice

Evidence: **LEMMA, computer-assisted exact rational proof.**

Let the coefficients of a stellarator-invariant stage-nine vacuum
witness jet satisfy

```
Delta chi=0, div u=0, [u,grad chi]=0, u.grad chi=1,
chi(x,-y,-z)=-chi(x,y,z),
u(x,-y,-z)=-diag(1,-1,-1)u(x,y,z).
```
Here `chi` is retained through degree nine, `u` through degree eight,
harmonicity/divergence/bracket through degree seven, and `u.grad chi=1`
through degree eight. Impose zero strain on the symmetry line to the
available orders, namely the coefficients of `x^j` in
`d_y u_x+d_x u_y` vanish for `0<=j<=6`.
Fix the second jet `(a,h,k,r,t)=(1,1,1,1,-1)` in X27's normal form:

```
chi = z + x*y + x*z + O(|x|^3),
u = (0,1,1) + (y+2*z,-x,-2*x) + O(|x|^2).
```
In the polynomial kernel chart used in the exact exporter, impose the
additional cubic condition `k3v0=13/4` (equivalently `W=-30`, with
`W=B0.(grad F cross grad G)`, `F=B.B`, `G=B(F)`). Then **the entire
quadratic part of u vanishes**. This holds over every field extension
of Q; in particular over R and C. No assertion about the other cubic
values or other second jets follows from this partial theorem.

## Proof

M22's exact harmonic/parity jet elimination expresses the allowed
higher coefficients by polynomial operations and divisions by nonzero
rational constants. The 46 compatibility polynomials are stored in
`swarm/M22/runs/certb_1s1s1s1sm1_L9.sing`. The independent source-rebuild
check in `verify_reduction.py --source` reconstructs those polynomials
from the original jet assembly and checks equality, together with

```
alpha_y=-2*k3v1, alpha_z=2*k3v3, W=-8*k3v0-4.
```
The remaining quadratic components of u are fixed linear combinations
of these two alpha values by the same chart (M22's Proposition 2).

Let `u=k3v0,v=k3v1,w=k3v3`. The first compatibility polynomial gives
`(2u-3)v+(12u+3)w=0`. The constant identity
`(12u+3)-6(2u-3)=21` shows that every solution is represented uniquely as

```
v=(12u+3)*T, w=(3-2u)*T, T=(v+6w)/21.
```
Thus some alpha is nonzero precisely when `T!=0`.
A second globally polynomial change eliminates one level-four variable:
with `A=12u+3`, `B=-(4u+15)`, the next retained relation is
`A*a+B*b+R(u,T,k4v0)=0`, and `A+3B=-42`. Its complete parametrization is

```
a=R/42+B*Q, b=R/14-A*Q, Q=(b-3a)/42.
```
No u-dependent factor is inverted. On the presumed nonzero-alpha
branch write `Q=T*d`. All remaining compatibility polynomials are
exactly divisible by T. Their quotients must vanish.

Exact rational row operations and one constant-coefficient elimination
reduce these necessary equations to the fourteen equations in
`two_pivots.json`. Set `u=13/4`. Further exact rational row operations
and constant-coefficient eliminations give the eight equations in
`h_zero.json`, involving only `T=k3v1` (now the new normalized T) and
`k4v0`.

`verify_reduction.py` independently checks the two polynomial quotient
maps, their constant inverses, exact division by T, every recorded
constant pivot, and every rational row-space inclusion. Thus every
hypothetical jet in this theorem with nonzero alpha would yield a common
zero of the eight final polynomials `f_i`.

The saved coefficients `h_zero_h1.txt.gz` through
`h_zero_h8.txt.gz` satisfy the literal polynomial identity

```
sum(i=1..8) h_i*f_i = 1
```
over Q. They contain 46 monomial terms in total. The multipliers were
produced by Singular; `lift.py --verify-only` checks their full sum by
independent exact `python-flint` rational polynomial multiplication.
Therefore these eight polynomials have no common zero over any
characteristic-zero extension field. The presumed nonzero-alpha branch
is impossible. Both alpha values, hence the whole quadratic part of u,
vanish. QED.

## Reproduction and scope

Run only through X34's runner:

```
swarm/sw run X34 swarm/X34/m22/verify_reduction.py --source
swarm/sw run X34 swarm/X34/m22/lift.py swarm/X34/m22/h_zero.json 1 --verify-only
```

This is a finite-jet vanishing result on a specified cubic slice. It is
not a nonsymmetric-field nonexistence theorem; symmetric completions
are compatible with the conclusion. The full generic B(9) second-jet
fiber still requires the complementary `4*k3v0-13!=0` case. The original
20-hour cluster lift of the full fiber remains unduplicated.
