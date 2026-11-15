# Characteristic-zero exclusion of one invariant vacuum second jet

Evidence level: **LEMMA, computer-assisted exact rational proof**.
The certificate is a complete rational left kernel of a finite Bezout
matrix, together with a nonzero modular minor. It is not an inference
from agreement of finite-field unit ideals.

## Theorem

Let sigma(x,y,z)=(x,-y,-z). Consider the normalized vacuum witness system

    Delta chi=0, div u=0, [u,grad chi]=0, u.grad chi=1,

with chi odd under sigma and u anti-invariant:

    chi(sigma x)=-chi(x), u(sigma x)=-D sigma u(x).

There is **no invariant stage-ten jet over any characteristic-zero
extension field of Q** having the second jet

    chi = z + x*y + x*z + terms of degree >=3,
    u   = (0,0,1) + (2*y+z, x, -x) + terms of degree >=2.       (1)

Equivalently, in X27's normal form this is

    (a,h,k,r,t)=(0,1,1,2,1).

Here stage ten means chi is specified through degree ten and u through
degree nine; harmonicity holds through degree eight, div u and the
bracket vanish through degree eight, and u.grad chi-1 vanishes through
degree nine. Every permitted higher coefficient is unrestricted.
Consequently no formal, real analytic, complex analytic, or smooth
germ solving the displayed system has this normalized second jet.

The hypotheses are exactly this fixed normalized second jet, the stated
parity and the displayed vacuum witness equations. No global topology,
magnetic-axis regularity, analyticity or Euclidean-symmetry assumption
is used in the finite-jet exclusion. No other second jet is excluded by
this theorem.

## 1. Guards at the specified second jet

Write B=grad chi, F=B.B and G=B(F), using the polynomial bilinear
extension of the Euclidean squared norm over nonreal fields. The normalization is

    B0=e_z, u0=(0,a,1),
    H=DB0=[[0,h,k],[h,0,0],[k,0,0]],
    U=Du0=[[0,r,ah+k],[t,0,0],[-ah-k,0,0]].

The strain entry is s=(r+t)/2. For (1), s=3/2 is nonzero.
At a=0, every stage-three solution necessarily satisfies

    grad F=2k e_x,
    grad G=2k(h-r)e_y,
    W=e_z.(grad F cross grad G)=4k^2(h-r).

Indeed differentiating u(F)=0 and G=B(F), using u0=B0, gives
grad G=(DB-Du)^T grad F. Substituting H and U proves the formulas.
Thus in the proposed fiber

    grad F=(2,0,0), grad G=(0,-2,0), W=-4.                    (2)

The rank-two condition W!=0 is therefore automatic for any hypothetical
stage-ten solution of (1). Localizing at s and W cannot discard a
solution in this fiber. Notice that a=0 is retained; no division by a
is made. The rank condition is imposed by its defining relation, rather
than by assuming a free cubic coordinate can be solved for W.

## 2. Exact reduction to ten rational polynomials

The source is `runs/a0_s_Q_L10.json`, produced by
`parametric_model.py` over Q. Its physical one-parameter line is

    a=0, h=k=1, omega=2-s,
    r=s+omega=2, t=s-omega=2s-2, s!=0, W=-4.                (3)

In particular this is **not** a line with omega held fixed. The source
metadata records `affine_coordinate_relations={omega:2-s}` and the
physical map (3). The selected fiber s=3/2 has exactly r=2,t=1.

Here is why every hypothetical raw stage-ten solution gives a zero of
the exported source equations. The code expands chi in the full
homogeneous harmonic basis with free monomials of z exponent zero or
one, and retains exactly the invariant chi and u coefficients. At each
level n the equations are affine in the new coefficients:

    A_n x_n + b_n(lower coefficients)=0.

The constant matrix A_n depends only on B0,u0. It is reduced by exact
rational row operations, with its transformation matrix retained. The
pivot rows express pivot coefficients in terms of every free symbol
coordinate. The remaining rows are necessary compatibility equations.
The actual fixed a=0 symbol is used; the exporter does not specialize
a generic formula containing 1/a. Its kernel dimension is
floor(n/2)+3, with the direct a=0 proof in
`degenerate_analysis.md`, Section D.

Subsequent eliminations solve only affine equations whose coefficient
is a nonzero rational scalar times a monomial in the explicitly
inverted units s and W. Their inverse relations are included in the
polynomial ideal. Laurent cancellation uses only those relations.
Constant-coefficient row-space reductions preserve the generated ideal.
No other variable-dependent divisor is inverted. For this concrete
source, all thirty recorded affine pivots and their reciprocals remain
nonzero and mutually inverse after s=3/2,W=-4. The light audit verifies
this exactly, as well as the constant symbol denominators.

The saved level-ten source was exported during a run whose final target
was level eleven. Its `compatibility_only` flag at level ten is **false**:
the level-ten symbol was solved in full. This does not weaken or shift
the theorem. The file contains the compatibility equations accumulated
through level ten only, and was exported before level eleven. An
equation of level ten couples levels i,j only when i+j-1=10, so no
coefficient of level eleven can enter. The claimed exclusion is already
at stage ten.

The source contains thirteen equations in nine retained variables:
ten nonlinear residuals, W+4=0, s*iv_s-1=0 and W*iv_W-1=0.
`compact_model.py --specialize 's=3/2'` adds the **true-fiber equation**
s-3/2=0 and performs reversible constant-affine elimination. Its final
reconstruction is exactly

    s=3/2, iv_s=2/3, W=-4, iv_W=-1/4,

with the five other coordinates unchanged. There are no dropped free
variables in this compaction. Every one of the fourteen augmented
source equations, after this substitution, is literally either the
corresponding surviving polynomial or zero. An independent light audit
repeats all fourteen polynomial identities over Q.

The resulting ideal I=(f_1,...,f_10) is stored in
`runs/a0_alt_Q_L10.json`, in the variables

    k3v0, k3v2, k3v3, k4v0, k4v4.

Its equation-list SHA256 is

    a6969667c2c3986d3fb4284e0b32e32188fde6bc1d489a9e8118cf9312804bbd.

The compaction and the dual certificate both record this same list,
not a reordered, additionally sliced, or approximate system. It is
enough for the exclusion that every raw solution maps to a zero of I;
in fact the recorded symbol solves and unit pivots are reversible on
the stated localized source chart.

## 3. The finite rational Bezout matrix

For each f_i choose the finite monomial support H_i recorded in
`runs/a0_alt_fixed_support_p32003.json` and its chunk files. These
supports were obtained from one modular Bezout identity, but their
origin is irrelevant to the following rational argument: any finite
supports would be admissible.

Define A over Q by taking, for every i and m in H_i, the coefficient
column of the rational polynomial m*f_i. The rows are all monomials
occurring in those products, together with the constant monomial. The
result has 2765 rows, 3457 columns and 349518 nonzero entries. Let b be
the coordinate vector of the constant monomial, which is row zero.
Then

    A*c=b  over Q                                             (4)

is exactly a rational Bezout identity sum_i h_i f_i=1 with multiplier
supports contained in H_i.

The metadata is checked, rather than assumed: row monomials are unique,
have nonnegative integer exponents and are in deterministic order;
multiplier monomials have nonnegative integer exponents; polynomial
indices are between one and ten; columns are unique; the row set is
exactly the union of product supports and the constant; and
`constant_rhs_row` really identifies the all-zero exponent tuple.
The original rational f_i are reloaded and their source hash checked
when constructing any matrix entry.

## 4. Exact dual consistency certificate

The certificate supplies two independently checkable facts.

**Rational rank lower bound.** The recorded 2614 original row indices
R and 2614 column indices K select a square minor A[R,K]. All rational
denominators occurring in it are nonzero modulo 32003. Its determinant
is 5180 modulo 32003. The verifier independently rebuilds this minor
from the rational f_i and recomputes that residue. Thus the rational
minor is nonzero and

    rank_Q A >= 2614.                                        (5)

**Complete rational left kernel.** The compressed artifact
`runs/a0_alt_dual_Q_basis.part0.json.gz` contains 151 rational row
vectors l_f. Here f ranges over the 151 rows complementary to R.
The verifier checks all the following exactly:

    l_f[f]=1 and l_f[g]=0 for every other complementary row g,
    l_f*A=0 on every one of the 3457 rational columns,
    l_f*b=0.

The identity submatrix on the complementary rows proves that these
151 vectors are linearly independent over Q. Writing them as a matrix
L gives rank_Q A <= 2765-151=2614. Together with (5),

    rank_Q A=2614, and the rows of L are the complete left kernel.

Therefore Col_Q(A) is contained in ker_Q(L), and both subspaces have
dimension 2614. They are equal. Since L*b=0, b belongs to Col_Q(A),
proving (4). Hence 1 belongs to I over Q. Any common zero of the f_i
over any extension field of Q would give 0=1, which is impossible.

For construction only, the rational vectors were recovered after
fourteen primes and a 419-bit CRT modulus. Their normalization used the
same fixed R,K at every prime, making each candidate unique on the
selected columns. **Neither CRT agreement nor modular rank deficiency
is used as a rational proof.** The final rational products, identity
normalization, zero constant-target pairings and nonzero minor are all
verified exactly. The stored summary and the separate re-verification
log report these checks as passed.

## 5. Completion of the theorem and scope

A hypothetical raw invariant stage-ten solution with (1) has s=3/2 and
W=-4 by (2). It therefore survives every explicit localization in the
source chart (3), supplies a zero of the specialized source equations,
and hence a zero of I after reversible compaction. Section 4 proves
that no such zero exists. This contradiction proves the theorem.

This is a characteristic-zero exclusion of **one fixed second jet**,
already at stage ten. It does not prove emptiness of the whole a=0
stratum, the whole line (3), all second jets, or all invariant vacuum
germs. In particular it is consistent with the exact zero-strain
continuations proved elsewhere in this lane. It is not a global
stellarator or nested-torus nonexistence theorem.

## 6. Audit and reproduction

The concrete chain and metadata audit is
`rational_exclusion_audit.py`; its successful output is
`runs/rational_exclusion_audit.{txt,json}`. It checks the physical fiber,
all thirty pivot coefficients at that fiber, all fourteen compaction
pullbacks, hashes, support indices and the complete rational identity
normalization. It took 0.29 seconds and runs no matrix rank or determinant.

The final exact dual verification is implemented in `dual_certificate.py`:

```
SW_TIMEOUT=60 SW_MEM_GB=4 swarm/sw run X29 swarm/X29/dual_certificate.py \
  swarm/X29/runs/a0_alt_fixed_support_p32003.json \
  --tag a0_alt_dual --verify-only \
  > swarm/X29/runs/a0_alt_dual_verify.txt 2>&1
```

It uses the saved rational basis; no new Groebner calculation or CRT
prime is required. It verifies every rational left product and rechecks
the nonzero minor. `runs/a0_alt_dual.json` records the complete exact
certificate, and `runs/a0_alt_dual_verify.txt` records a successful
independent re-verification.

The original Q source is reproducible by the a0 parameter-line command
in `reproduce.md`, retaining its level-ten export. Its fiber is reproduced
by `compact_model.py` on that export with `--specialize 's=3/2'` and
output tag `a0_alt_Q_L10`. These rebuilds are separate from the quick
certificate verification and must respect the lane's one-heavy-job rule.
