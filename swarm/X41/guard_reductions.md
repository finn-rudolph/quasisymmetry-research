Last updated 2026-11-22 16:48 by X41 (Codex), parameter-input assistant

# Original-J11 reductions on the removed parameter lines

These are exact polynomial computations relative to the saved original
Jacobian, with an elementary equivalence argument below. They have not received
an independent engine check or referee acceptance. No Groebner basis was run.
The source is `prior/runs/J_L11.json.gz`, SHA256
`2c1d48c575cbbf9f62db468c1945f9de3961edac3b19a5a3d9beadaea1c9fb35`.

## Entire punctured lines, without new parameter exclusions

`guard_reduce.py` first substitutes `(h,g)=(tau,c*tau)` for
`c=-16,-8,2,8`, or `(h,g)=(0,tau)`. It then imposes only the normal-coordinate
normalization `v_s0=1`. All original background coordinates `a2..a8` and all
21 remaining normal columns are retained during elimination. Every selected
normal pivot is a nonzero rational multiple of a power of `tau`. Row
normalization removes only rational units and powers of `tau`.

Thus every system below covers its WHOLE complex punctured line `tau!=0`.
This condition is exactly `g!=0` on these five parameterizations; no further
finite parameter value was removed.

| Line | Unit normal pivots | Distinct residual rows | Active normal coordinates | Free residual normal coordinates |
|---|---:|---:|---|---|
| g=-16h | 18 | 49 | s1v,nr2,nr3 | none |
| g=-8h | 18 | 51 | nr2,nr3,ni2 | none |
| g=2h | 17 | 55 | s1v,s2v,ni2,ni3 | none |
| g=8h | 18 | 51 | nr2,nr3,ni2 | none |
| h=0 | 18 | 46 | s1v,ni2 | ni8 |

The saved equations and reverse-reconstruction pivots are
`runs/guard11_{g_m16,g_m8,g_2,g_8,hzero}.json.gz`. Their sizes are 128--150KB.
Strict rational msolve inputs with matching stems and suffix `_p0.ms` are
244--351KB; all five lint clean (`runs/guard_reduce_lint.txt`). Each includes
`invguard*tau-1`. Actual variable orders and projection counts appear in the
corresponding `_p0.input.json` files. The main log is `runs/guard_reduce.txt`,
and `runs/guard11_summary_all_p0.json` collects hashes and counts. All five runs
together took about17seconds, with peak RSS64352KB.

The writer drops `a8v` from every residual ideal, and also `u_ni8` on `h=0`.
These are recorded product coordinates, not forgotten columns: they remain in
the original-column metadata and may enter reconstructed pivot variables.
There are no literally zero original normal columns on any of the five lines.

For `g=2h`, unused parameter-only coefficients include
`-tau*(18*tau^2+1)/12` on `s2v` and
`-tau*(10*tau^2+1)/4` on `ni3` in row `T[2,1,0]`.
They have complex zeros, so neither was divided out. Both quadratic factors
are positive on real tau. Optional future charts can use one factor at a time;
the present input already retains their entire complex zero loci.

## Why the reduction preserves the normalized solution scheme

Work in the ring `Q[tau,tau^-1,a2,...,a8]`. Each pivot row has the form
`C*v_j+B=0`, where C is a unit in this ring and B is affine in the remaining
normal variables (the coefficient of `s0` is its constant term). For another
row `c*v_j+D=0`, replace it by `C*D-c*B=0`. Given the pivot equation, this is
equivalent to the original other row, because multiplication by C is
invertible. Dividing a row by a rational scalar or a power of tau also preserves
its ideal. Removing a repeated equation changes no ideal.

Iterating these operations and retaining each pivot equation therefore gives
an isomorphism between the original normalized solution scheme and the
residual solution scheme with every pivot variable reconstructed in reverse
order. A residual-unused coordinate contributes a free affine factor even if
it enters reconstructed variables. This argument does not claim that a
normalized solution exists, and it does not equate normalized existence with
failure of full column rank.

## Exact homogeneous tail kernel on h=0

`guard_tail_check.py` reads the original coefficient dictionaries independently
of the elimination output and verifies, on all87rows, the polynomial identity

    J11|_(h=0) * (-8*e_s7v + e_ni8) = 0.

It holds for arbitrary g and arbitrary background coefficients. Changing -8
to -7 produces a nonzero product in four rows, so the checker detects the
planted error. See `runs/guard_tail_check.txt` and `.json`; no sampling is used.
In particular the full Jacobian fails to have full column rank everywhere on
`h=0`. This vector has `v_s0=0`; it supplies no normalized resonance by itself.
The residual `ni8` product coordinate above represents this exact direction.

## Full affine guard audit

`affine_guard_audit.py` factors every recorded parameter guard of the generic
affine reductions, not just their pivot coefficients: all85 at stage10 and
all92 at stage11. Each factorization is multiplied back exactly over Q. In both
cases the union of nonconstant irreducible factors is exactly

    h, g, g+8h, g+16h, g-2h, g-8h.

No additional nonconstant row-content guard occurs. Rational scalar contents
are units over Q; this audit alone makes no assertion at any finite prime.
Evidence: `runs/affine_guard_audit.txt` and `.json`, whose SHA256 is
`f479501ad8e118ff8f64a53edd6e26e818cbfb121601d9038ab5ef1dd4c9709f`.

## Regeneration and next use

From the repository root, using the authorized lane wrapper:

    SW_TIMEOUT=240 swarm/sw run X41 swarm/X41/guard_reduce.py --line all --prime 0

`--line` also accepts one of the five names in the table's file stems.
`--prime65521` is spelled `--prime 65521`; a finite-prime run audits every
removed rational normalization scalar and source denominator and rejects a
bad prime. The script performs no solver call. Future long solves can use
these original-chart inputs without specializing any divided generic formula.
No additional cluster request is registered by this document.
