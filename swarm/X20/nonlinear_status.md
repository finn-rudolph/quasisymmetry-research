# Higher-contact analysis: exact outcome and unresolved gap

The stage10 second-order obstruction is a proved characteristic-zero
statement for both pressure examples: J900, mixed916, mixed+pure917.
See `q_obstruction.md`. It excludes every transverse first tangent,
including arbitrary symmetric first-order changes. It does not exclude
a later nonzero nonsymmetric coefficient after initially symmetric motion.

The following further ranks were computed exactly at two primes32003 and
32009. Except for the separately audited L10 ranks, they are reported as
**CLAIM, exact modular arithmetic**, not characteristic-zero augmented
rank upper bounds. In particular the final column is the dimension a
corank-one division argument would require IF these ranks hold over Q.

| Seed | L | J | mixed | mixed+pure | required singular-family dimension |
|---|---:|---:|---:|---:|---:|
|rotation|10|900|916|917|47|
|rotation|11|1173|1196|1197|45|
|rotation|12|1495|1526|1527|42|
|rotation|14|2302|2347|2348|38|
|rotation|16|3353|3406|3407|40|
|translation|10|900|916|917|47|
|translation|11|1173|1195|1196|46|
|translation|12|1495|1520|1521|48|

The unaugmented J ranks also have characteristic-zero upper bounds from
the proved extra analytic mode and N_L; their modular ranks therefore
prove exact Q equality. The caveat concerns the larger mixed matrices.
The scripts save nonzero augmented minors, tangent bases through their
deterministic generation, and all level/prime parameters.

There are proved embedded singular families with an extra transverse
kernel at every point:

- Rotation: six-parameter actual exceptional base plus seven persistent
  penultimate tails plus L+7 top tails, dimension L+20
  (`rotational_tail_family.md`). One additional finite pressure coefficient
  raises this to **L+21**, proved in `proof_audit.md`, Section6.
- Translation: arbitrary-current Gaussian exceptional base of dimension
  L+8, seven penultimate tails and L+7 top tails, dimension2L+22
  (`translation_family_tail.md`). The finite-pressure construction in
  `translation_finite_profile.md` raises it to **2L+23**, independently
  audited in `proof_audit.md`, Section5.

Thus even the improved proved families remain three dimensions short of
the observed large-stage rotation target and one dimension short of the
translation target. A dimension guess cannot replace an embedded family
with a persistent extra kernel. Adding the whole nine-dimensional
penultimate kernel is also invalid: the omitted two harmonic directions
have a transfer that changes under nonzero strain.

## Bounded deeper-tail attempt

`high_tail_family.md` proves an exact affine reduction for background and
mode corrections confined to the last d levels, provided L>=2d. The
ambient high fiber has dimension L+4d+8. At rotation L14 the two-prime
tests in `high_tail_test.py` give

| depth d | high fiber | extra constraints | persistent high dimension |
|---|---:|---:|---:|
|3|34|5|29|
|4|38|8|30|
|6|46|16|30|

Adding the six base parameters gives only35,36,36, below the needed38.
These remain modular calculations. In addition, a neighborhood theorem
would need constant rank along the geometric ratio z/R. Translating the
field center relative to a fixed Taylor center does not remove that
ratio by a finite-jet symmetry. This is a substantive independent gap.

## Restricted analytic alternatives

`pressure_family_search.md` records the enlarged invariant mode ansatz
v_R=R+b/R, v_z=-2z+f(R) as an explicit reduced system. No additional
exact exceptional family was obtained. A broader fixed-hyperboloid
equilibrium family with variable poloidal/toroidal profiles is exact,
but the tested stream-mode continuation forces the profiles back to
the original constant-amplitude example. This is only an ansatz failure.

No candidate nonlinear nonsymmetric germ emerged. The complete low-mode
spaces are already classified; raising linear Taylor order cannot remove
their genuine analytic mode. More raw mixed-rank sampling also cannot
supply the missing characteristic-zero family identity. A full local
nonlinear rigidity proof or a higher-contact branch remains open.

All computations listed here finished. There are no abandoned live runs.
