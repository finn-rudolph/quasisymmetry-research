# Other first-variation modes: exact model preparation

Status: the full mode2 Laurent model passed exact coefficientwise
validation against the audited rational-field checkpoint. Generation
through physical order4 took 12.59 seconds; comparison of all 34
terminal sectors took 5.16 seconds. The evidence is
`runs/scope_laurent_mode2_comparison.json` and `.txt`, with generation
log `runs/scope_laurent_mode2_full_generate.txt`. Full mode3/mode4
generation and exact normalization are now complete, as described
below. No exclusion for these other modes is asserted: their full
quadratic systems remain undecided.

## Why the Laurent implementation represents the same recurrence

The audited normalized recurrence uses rational coefficients in
`y,nu,p` and polynomials in the remaining scalar data. Inspection of its
operations shows that the only parameter divisions are by nonzero
rational constants and powers of `y,nu`. The operations which remove
the radial polynomial `u^2+v^2` are exact polynomial divisions with a
zero-remainder assertion; they do not invert a parameter polynomial.
Thus every coefficient belongs to

    Q(i)[y,nu,p,w,c20,c2c,c31,c33,c40,c42,c44,J,Q,K,k2,T,1/y,1/nu].

This Laurent polynomial ring embeds injectively in the rational
function field used by `audit_normalized_generate.py`. The explicit
negative exponent vectors in `audit_laurent_generate.py` implement
the same additions, products and inverses of `y,nu`. No exceptional
parameter divisor is lost by changing the coefficient representation.

The second optimization computes a determinant by homogeneous
convolution. If `V_i` is homogeneous of radial degree `i`, then
`d_u V_i` and `d_v V_j` have degrees `i-1,j-1`; the frame derivative
`F(V_k)` preserves degree `k`. The base tangent is the degree0 term.
Consequently

    degree det(d_u V_i,d_v V_j,F(V_k)) = i+j+k-2.

The recurrence only requests degree `nn-1` at that step. Exactly the
triples `i+j+k=nn+1` contribute. Omitting the other triples before
forming their products equals projecting the full determinant
afterwards. Epsilon truncation commutes with this radial projection.

`scope_laurent_compare.py` independently expands both saved expressions
into Gaussian-rational Laurent coefficient dictionaries. It compares
every terminal row and every monomial, including both Fourier signs
and the quadratic mean sectors, and records source hashes. This is a
coefficientwise check of the full mode2 model, beyond the 17 rows used
in the obstruction systems.

## Mode dependence and exact outputs

For a pure first mode `n`, the Fourier key `m` means the physical
frequency `n*m`; therefore differentiation multiplies by `i*n*m`.
The first two stellarator-symmetric Riccati coefficients are

    s1 = 2nu*(y-1-w)/n,
    s2 = [nu*(3-7y+s1^2)/2 + 2nu*w
          + 2nu*(y-1)*k2 - 2nu*T]/(2n).

These are the only explicit mode inputs to the common normalized
recurrence. In particular changing `n` does not justify substituting
into the mode2 exceptional-divisor formulas: those pivots must be
computed afresh. The natural coefficient base is unchanged for every
fixed nonzero integer `n`; division by this fixed integer is rational
content, not a new geometric guard.

After validation, the generator was run with arguments `2 4 3` and
`2 4 4`. It wrote mode-specific `audit_laurent_mode{n}_e2_n4` files.
The existing `scope_normalize_raw.py` then exported the base, first
harmonic and doubled second harmonic, with sole saturation `sat*x*y-1`
and physical interpretation `x=nu^2>0,y=eta^4>0`. The resulting prefixes
are `runs/scope_eta_mode3_e2` and `runs/scope_eta_mode4_e2`, each with
matching `.json`, `.ms`, `.sing` and `.txt` files. Each system contains
17 exact necessary equations plus the one saturation equation. Mode3
generation took 12.84 seconds and normalization 14.15 seconds; mode4
took 14.41 and 16.95 seconds. The logs are
`runs/scope_laurent_mode{3,4}_generate.txt` and the normalization logs
under the prefixes just given.

`scope_modes_pivots.py` accepts each normalized JSON and computes every
maximal minor of the order2, order3 and order4 scalar blocks without
branch division. It filters epsilon degree at most1 before selecting
the blocks. No rank-drop claim is based on a single chosen pivot.

## Exact scalar-block rank lemma for modes2,3,4

**Evidence: exact polynomial identities with a direct coefficient
check.** For the three first-order scalar blocks, the new matrices
are equal to the mode2 matrices up to the following nonzero rational
row scales, in the source equation order:

| Mode | Order2 block | Order3 block | Order4 block |
|---|---|---|---|
| 3 | (1,1) | (1,1,1,1) | (4,1,2,1,2) |
| 4 | (1,1) | (1,1,1,1) | (1,1,1,1,1) |

`scope_modes_compare_blocks.py` verifies every matrix entry in these
identities by exact polynomial subtraction. The full matrices,
maximal minors and output logs are
`runs/scope_mode{3,4}_pivots.json` and `.txt`; the row-identity
certificate is `runs/scope_modes_compare_blocks.json` and `.txt`.

Proof of the rank assertion: multiplying rows by a nonzero rational
number is an invertible diagonal matrix operation at every parameter
value. Thus the new matrices have exactly the same ranks as mode2
everywhere, not only generically. In particular on xy!=0 the lower
exceptional divisors are still `w=2y-1` and `w=2y-2`, and all five
maximal order4 minors vanish simultaneously exactly at `y=3,w=2`.
The order4 rank there remains3 by the mode2 three-by-three witness.
This proves the asserted rank lemma. QED.

The forcing columns and compatibility polynomials do change with the
mode. Equality of scalar blocks therefore does not transfer any mode2
inconsistency certificate to mode3 or4. It does make the same finite
chart organization and guarded linear elimination applicable to their
new exact equations. No solver result for these new systems is
recorded here, and their real or complex solvability remains open.

The proof of the highest-first-mode lemma in `scope_audit.md` remains
valid for every integer `n`: if a first variation has finite support
at most `n`, only the pair of top coefficients can force second mode
`2n`. A future pure-mode obstruction can therefore exclude the same
top coefficient in such a mixed first variation, under the same
particular-beta hypotheses. It does not establish an obstruction for
the higher modes in advance.
