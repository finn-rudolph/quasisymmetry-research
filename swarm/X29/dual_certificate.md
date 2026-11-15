# Rational consistency from a complete verified left kernel

Let A be the rational fixed-support Bezout matrix defined in
`fixed_support_rank.md`, and b the coordinate vector for the constant
monomial. The present matrix has 2765 rows and 3457 columns. The saved
production rank calculation found a nonzero 2614-square minor modulo
32003, with determinant residue 5180. Thus rank_Q A >= 2614.

## Exact dual criterion

Suppose L is a 151-by-2765 rational matrix satisfying all of:

1. L*A=0 exactly over Q;
2. L has rank 151;
3. L*b=0 exactly over Q.

Then rank_Q A <= 2765-151=2614. The saved nonzero minor gives equality,
and the rows of L are the complete rational left kernel of A. Its
annihilator is the column space of A. Consequently b belongs to that
column space, so rational coefficients c exist with A*c=b. This is a
rational identity sum h_i*f_i=1, proving the rational input ideal is
the unit ideal. Explicit primal multipliers are unnecessary.

The rational-rank lower bound must be supplied independently. Merely
finding many modular left relations, or checking their product with b,
does not establish rational consistency.

## Fixed normalization removes representation ambiguity

Let R and K be the 2614 original row and column indices of the saved
nonzero minor M=A[R,K]. They are fixed once, identically at all primes.
The rational M is invertible. Let F be the complementary 151 original
row indices.

For each f in F, define a candidate row vector l_f by l_f[f]=1, by zero
on every other index in F, and require l_f*A[:,K]=0. These requirements
uniquely determine its coefficients on R through the invertible M.
Thus the normalized candidate is a unique rational vector before any
modular computation. At every prime preserving M and the input
denominators, the modular solve computes its reduction. This eliminates
the arbitrary choice among the original primal Bezout representations.

The candidate initially annihilates only the selected columns K. It
must still be checked against **all 3457 columns** of A. The tool does
this modulo each prime and, after reconstruction, exactly over Q. The
identity submatrix on columns F proves independence of all 151 rows
over Q without another large rational rank calculation.

## Implementation and evidence boundary

`dual_certificate.py` constructs one 2614-by-2765 augmented modular system
with the fixed square block and all 151 right-hand sides. It rejects a
prime if that block is not invertible. It saves the complete normalized
modular basis, checks every original column sparsely, then combines the
same normalized coordinates by CRT. A subsequent run with the same tag
and a new prime adds to this saved reconstruction.

No success is inferred from a modular basis or rational reconstruction
alone. On a candidate rational basis, the script checks every entry of
L*A exactly using the original rational input polynomial coefficients,
checks L*b=0, and verifies the identity free-column normalization. It
then independently rebuilds the selected square minor at 32003 and
recomputes its determinant, requiring the saved nonzero residue 5180.
Only after all these checks does it set `Q_unit_ideal_certified=true`.

The artifact records source hashes, fixed pivot row/column indices,
normalized free rows and compressed rational basis chunks. The
`--verify-only` path repeats the exact rational products, normalization,
RHS test and nonzero minor without computing any new modular basis.
Every artifact is kept below two megabytes.

## Usage

Root schedules each production run as the lane's single heavy job:

```
SW_TIMEOUT=60 SW_MEM_GB=4 swarm/sw run X29 swarm/X29/dual_certificate.py \
  swarm/X29/runs/a0_alt_fixed_support_p32003.json \
  --prime 1000000007 --tag a0_alt_dual \
  > swarm/X29/runs/a0_alt_dual_p1000000007.txt 2>&1
```

For another CRT prime, use e.g. 1000000009 with the **same tag**. The
saved summary lists primes already incorporated. `--recover-only` retries
reconstruction from saved normalized modular bases without another RREF.
If the exact proof succeeds, run the same base/tag with `--verify-only`.

The small self-test uses columns 2x+3y and 2x+3y+1. It reconstructs the
complete normalized left relation (0,-2/3,1) on rows (1,y,x) from two
primes, verifies all rational products and the nonzero two-square minor,
and confirms the dual unit-ideal criterion. No production run was made
by the helper while preparing this tool.

Any resulting unit theorem concerns exactly the supplied exported
algebraic fiber. The exporter/compactor's reversible reduction is still
needed to transfer it to the original fixed second-jet slice. It cannot
exclude other second jets or the known zero-strain continuations.
