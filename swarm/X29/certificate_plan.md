# X29 exact-certificate and component audit

Prepared by the delegated certificate auditor. No heavy solver job was
run during this audit; root owns the single heavy-job slot. A lightweight
AST parse through `swarm/sw run X29` verified the helper's Python syntax.

## Evidence that is sufficient

For exported rational polynomials f_i (including every inverse relation),
a literal rational polynomial identity

    sum_i h_i f_i = 1

proves that the selected jet slice has no point over any extension field
of Q. Together with reversible exact symbol solves and substitutions,
it proves nonextension of that slice in characteristic zero. The full
jet family, or another parameter slice, is not covered by this identity.

More generally, an independently verified identity with right side
P(a,h,k,r,t) proves that every projected second jet in the selected chart
obeys P=0. It is an inclusion in the projected algebraic locus, not
automatically a complete elimination ideal, nor an existence assertion
at zeros of P.

`bezout_certificate.py` implements the method used successfully by X13:
exact Singular `lift(I,ideal(target))`, then an independent python-flint
multivariate rational multiplication/addition. It supports X13/X27's
chunked model format, checks the characteristic, includes input hashes,
and keeps all outputs under X29. Individual files are bounded below
2 MB. Its success criterion is the identity itself; a solver return code
alone is insufficient. Use only when root's heavy-job slot is free:

```
SW_TIMEOUT=660 SW_MEM_GB=4 swarm/sw run X29 swarm/X29/bezout_certificate.py \
  swarm/X29/runs/MODEL.json --tag MODEL_bezout --seconds 600 \
  > swarm/X29/runs/MODEL_bezout_driver.txt 2>&1
```

For a saved certificate, repeat with `--verify-only` and the same tag and
target. A timeout or output-size failure is simply inconclusive.

## Modular and solver cautions

* msolve 0.11.0's installed help explicitly says `-g` prints a basis for
  the **first prime characteristic** even when input coefficients are
  rational. Such output is not a Q certificate. `-g 1` gives leading
  monomials only; actual elimination polynomials require `-g 2`.
* The exact sparse default `-l 2` is appropriate for finite-field claims.
  `-l 42` and `-l 44` are explicitly probabilistic. A completed exact
  calculation with basis [1] excludes all algebraic-closure points in
  that characteristic, for that slice and localization only.
* Finite-field exclusions at two, ten, or any prescribed finite set of
  primes do not themselves prove rational emptiness. For example
  `(p_1 ... p_m) x - 1` has a rational zero but reduces to a nonzero
  constant at every selected prime.
* Local Singular `/usr/share/singular/LIB/modstd.lib` documents that
  `modStd(I,1)` in a nonhomogeneous global polynomial ring verifies a
  standard basis **containing I**, and equality only with high
  probability. In particular [1] passes that containment test for every
  ideal. Do not substitute this output for an ideal-membership proof.
* Direct exact rational `std`/`slimgb` yielding [1] is a legitimate
  computer-assisted exact result. An explicit checked identity makes
  the result independently auditable and is preferable.

Tracking modular Nullstellensatz multipliers and reconstructing them by
CRT/rational reconstruction could avoid large intermediate rational
coefficients, but msolve's CLI does not expose these multipliers. Singular
`lift` could produce them modulo p. Their support and coefficient heights
may vary with p; only a final exact Q identity would certify the lift.
Building a full naive Macaulay matrix is not the first choice here:
X27's fixed slice already has 8 variables and degree-12 equations. It is
better to try a bounded exact lift, or first find a smaller residual
subsystem/triangular core, than to enumerate all degree-D monomials.

## Component audit of X27's exporter

`InvariantModel.symbol` forms an exact rational augmented symbol matrix,
row-reduces it, and records the cokernel rows. `Model.step` solves only
constant-coefficient pivots of that matrix. Fixed second-jet values h=0
or r+t=0 affect the inhomogeneous polynomial terms, not the symbol.
They are therefore valid inputs to the fixed-first-jet exporter and are
not silently excluded. The `--generic` all-a chart intentionally
localizes h and s=(r+t)/2 and cannot be used to study either zero stratum.

`constant_eliminate` without inverse pairs solves only c*x+f=0 for
nonzero scalar c. With inverse pairs, it also accepts monomial coefficients
in explicitly declared units; multiplying by the corresponding inverse
is reversible because the exported ideal contains each xy-1 relation.
It does not divide by a sum of monomials or a hidden h/s factor. The
`invert` legacy flag is unsafe unless its corresponding nonvanishing
hypothesis is recorded; X27's invariant CLI does not set it.

The rank chart changes one third-level coordinate using a nonzero
constant coefficient of W. At fixed k!=0 it is reversible and the W
inverse is included in the exported model. If no such coefficient
exists it raises an error, which is an unsupported-chart result, not
emptiness. `use_rank_chart` updates reconstructed coefficients rather
than the accumulated residual equations; its intended level-three call
is safe only because those residuals vanish identically. This should be
asserted when generalizing the chart.

For parametric elimination, selected low parameters should be protected
from `constant_eliminate` (or their reconstruction relations retained).
Eliminating one by a constant pivot preserves emptiness but can erase
the information needed to identify the projected second-jet locus.

### Symbol at a=0: no extra kernel dimensions

The generic a!=0 formulas split the kernel into pieces that overlap at
a=0, but the dimension formula itself remains valid. Here is a direct
proof, valid for homogeneous level n>=2 over characteristic zero (and
in characteristic p sufficiently large for the displayed derivatives).

Write v for the degree-(n-1) witness variation and q for the harmonic
degree-n potential variation. At a=0, B0=u0=e_z, so the symbol is

    Delta q=0, div v=0, partial_z v=partial_z grad q,
    v_z+partial_z q=0.

The bracket gives v=grad q+w(x,y). Differentiating the dot equation in z
then gives 2 q_zz=0. Consequently

    q=f(x,y)+z*g(x,y),

where f and g are homogeneous planar harmonic polynomials of degrees n
and n-1. Invariant parity makes f odd in y and g even in y, so each is a
one-dimensional space. The dot equation gives w_z=-2g. Since q is
harmonic, divergence gives partial_x w_x+partial_y w_y=0. Thus

    (w_x,w_y)=(partial_y psi,-partial_x psi)

for a homogeneous degree-n stream polynomial psi even in y. This space
has dimension floor(n/2)+1. Conversely every such f,g,psi solves every
symbol equation with the required parity. The representation is unique
at positive homogeneous degree. The total nullity is therefore

    2 + floor(n/2)+1 = floor(n/2)+3,

exactly the assertion and allocation used by X27's fixed-a exporter.
The a=0 specialization should therefore not be rejected merely because
X27's proof used a!=0. Transfer ranks at a=0 are a different question;
this argument says nothing about their generic values or solvability.

### Rank guard at a=0

For every stage-three solution with a=0 the rank scalar is determined by
the second jet alone:

    W = 4 k^2 (h-r).

Indeed the vacuum identity gives u(F)=0 to the degree needed here. Since
u0=B0=e_z, differentiating u(F)=0 and G=B(F) at the origin gives

    grad G = (DB-Du)^T grad F.

The normal form has grad F=2k e_x and first rows of DB and Du respectively
(0,h,k) and (0,r,k). Hence grad G=2k(0,h-r,0), and the displayed W
follows by taking the z component of grad F cross grad G. In particular,
the a=0 rank-two stratum requires k!=0 and h!=r. It is not legitimate to
introduce W by solving for a third-jet coordinate on this stratum; the
correct exporter retains W-4k^2(h-r)=0 and W*iv_W-1=0, or substitutes
the nonzero constant directly when all second data are fixed.
