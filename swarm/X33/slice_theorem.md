# A fixed third jet: exact exclusion criterion and explicit data

Status at preparation: the rational certificate has **not yet been run or
verified**. The implication in Proposition 1 is proved, but the exclusion
must not be promoted to LEMMA until its exact Bezout identity is verified.
The parent's reported unit ideal modulo 32003 is a separate finite-field
result and is insufficient for a characteristic-zero conclusion.

All coefficients below are ordinary monomial coefficients in M19's
weighted levels. Prescribe levels one through three by

```
p1 = x,
p2 = x^2+2xy+3y^2-xz-yz-z^2,
p3 = -(389/4)x^3+7x^2 z+60xyz+27xz^2+12y^2 z+9yz^2+4z^3,

B0 = (0,0,1),
B1 = (x+y+2z, -4x-2y+2z, x+2y+z),
B2 = (-33xy-62xz-30yz-6z^2,
      -(31/2)x^2-33xz+62yz+21z^2,
      -(83/2)x^2-40xy+(51/2)y^2+33yz),

C(p) = 2+p+0*p^2+...,
D(p) = 3+0*p+... .
```

These are obtained by setting all nine surviving level-three chart
parameters `k3_1,...,k3_9` to zero in X24's exact Z5 chart. The entries
above were independently read from the constant terms of its saved
level-three coefficient polynomials. The chart leaves all compatible
level-four and level-five data free; setting these nine coordinates
does not silently set those higher data to zero.

Direct checks of the nondegeneracy values give

```
B0=e_z, dp0=e_x, C0=2, F0=1, G0=2,
grad F0=(2,4,2), grad G0=(-22,64,32),
grad F0 cross grad G0=(0,-108,216), W0=216,
H=[[4,-1,0],[-1,-4,0],[0,0,0]].
```

In particular U and nonzero normalized strain hold independently of
the still-free higher coefficients. The constant W guard requires no
nonconstant saturation in characteristic zero. These facts concern
finite data; they do not assert that the prescribed data are the jet
of a field.

## Proposition 1 (conditional on the listed arithmetic certificate)

Let `f_1,...,f_19` be the rational polynomials in the manifest
`runs/slice0_Q_L10.json`, with variables

```
k4_2,k4_3,k4_4,k4_5,k4_6,k4_9,k4_10,k5_1.
```

If the multiplier files produced by `certify.py` satisfy the verified
rational polynomial identity

```
sum_i h_i * s_i * f_i = 1,
```

where each saved nonzero rational `s_i` is the optional primitive
generator scaling, then the displayed third jet has no complex
stage-ten MHS one-system completion. Consequently no real formal,
analytic, or smooth one-system solution germ has these prescribed
coefficients.

Proof. X24's constant-pivot Z5 chart covers every Z5 jet over the fixed
second jet, and the nine level-three kernel coordinates are exactly
fixed by the displayed third jet. X33's sequential compact reduction
solves constant symbol pivots at every level and retains the complete
M19 compatibility conditions. As proved in `audit_reduction.md`, Section
4, this operation preserves each simultaneous stage zero set by
induction. Additional substitutions solve only equations of the form
`c*v+g=0` with nonzero rational constant c and g independent of v;
their inverses are the recorded reconstruction formulae. Constant
linear row reduction preserves the polynomial ideal. The manifest
uses no pressure-tail gauge and no parameter-dependent division, so
no possible high-rank stratum of extensions is omitted.

Every stage-ten completion would therefore give a common zero of
the f_i. At such a point the displayed identity gives 0=1, impossible
over every extension field of Q. A solution germ would have such a
finite Taylor jet, proving the remaining statements. QED.

The model has 19 generators, eight variables, total degree at most
five, and 3961 monomials before optional generator scaling. These are
presentation counts, not algebraic independence claims. The theorem
excludes one prescribed third jet, not the full fixed-second-jet
29-parameter core and not the general toroidal equilibrium problem.

## Reproduction and independent verification

Prepare only (no solver process):

```
swarm/sw run X33 swarm/X33/certify.py swarm/X33/runs/slice0_Q_L10.json \
  --tag slice0_Q_bezout --method lift
```

The parent may run the same command with `--run --seconds 120`, within
the lane's single-heavy-process rule, and redirect output into runs.
The helper sets a file-size cap and has Singular write multipliers
as bounded string chunks. Its verifier then compresses these chunks
and uses independent python-flint rational multivariate multiplication
to test literal equality to one against the original input generators.
`--verify-only` repeats this check without running Singular. The source
hash, selected equation indices, variable order, scaling constants,
chunk paths and multiplier term counts are recorded in the certificate.
Successful verification, rather than the generating solver's printout,
is the arithmetic evidence required by Proposition 1.
