# Bounded-degree Macaulay route to a rational certificate

The failed Singular lifts do not exhaust tractable certificate routes.
`restart_macaulay.py` constructs a degree-bounded linear Bezout problem
directly from the exact Q h=0,W=-2 stage-ten model. Census is the default;
the optional rank job is heavy and must occupy root's sole compute slot.
The root completed the controls, censuses and bounded rank tests;
the actual outcomes are recorded at the end of this note.

## Exact linear-algebra question

Let `f_i` be the source equations over Q, with total degrees d_i.
Use these **source degrees** when constructing the map over Q or after
coefficient reduction to F_p. A leading coefficient may vanish modulo p,
so the reduced polynomial's actual degree can be smaller; the script
deliberately keeps the prescribed Q-degree support bounds. For a chosen
D and either coefficient field K, define

    M_D : direct_sum_i K[x]_(<=D-d_i) -> K[x]_(<=D),
          (h_i)_i -> sum_i h_i*f_i.

A summand with D-d_i negative is zero. Columns are coefficient vectors
of all monomial multiples `x^alpha*f_i` with `|alpha|<=D-d_i`; rows are
their union of monomial supports, with the constant monomial included.
Thus a certificate on this support exists exactly when

    rank([M_D | 1]) = rank(M_D).

One exact modular RREF of the augmented matrix gives both ranks: the
rank increases precisely when its last column is a pivot. If it does
not, set free multiplier coefficients to zero and read off a particular
solution from the last RREF column. The script reconstructs every h_i
and independently verifies the literal polynomial identity
`sum_i h_i*f_i=1` in F_p before accepting or saving anything.

A negative result excludes only this prescribed Q-degree support over
that prime. If a leading coefficient disappeared modulo p, it need not
even exclude the larger support obtained by recomputing bounds from the
reduced degrees. It does not show that the ideal is nonunit: higher-degree
identities may exist. It also does not prove the corresponding Q rank
comparison, since rank can change on reduction modulo a prime.
A positive modular identity likewise is not a Q certificate.

## Why degree nine is plausible locally

Before computing the actual degree histogram, a schematic distribution
of two cubics, one quintic, seven septics and twelve nonics would give
the following maximum-support sizes in seven variables:

| D | Multiplier columns | All monomials of degree <=D |
|---|---:|---:|
| 7 | 703 | 3,432 |
| 8 | 1,760 | 6,435 |
| 9 | 4,026 | 11,440 |

These are planning estimates, **not measured degrees of the saved
equations**. The actual census records the exact degree histogram,
column count and sparse support union. At the schematic D=9 size, one
augmented native word matrix occupies about 369 MB. The implementation
assigns sparse entries directly to FLINT, avoiding a dense Python list
of millions of boxed integers. It therefore appears worth testing under
4 GB before declaring the Q-certificate route locally exhausted.

The pre-allocation gate requires at most 90 million dense entries,
20,000 rows/columns, 3 million sparse products, and a peak-memory planning
estimate below 2,800 MiB. The estimate is a scheduling heuristic, not a
formal memory bound; the runner's 4 GB cap remains mandatory. A failed
gate is inconclusive and performs no dense allocation.

An independent source review found the augmented-RREF recovery and saved
manifest format consistent with the existing support tools for the
intended seven-variable target. Its recommended pre-enumeration check
has been added: the binomial multiplier count is tested against the
column cap before creating a monomial tuple. Thus unusually large new
source rings are rejected before that support allocation. This is an
implementation safeguard, not an additional rank or certificate result.

## Saved support and next exact step

A consistent rank result saves bounded compressed multiplier files and
a manifest compatible with `restart_cert_support.py` and
`fixed_support_rank.py`. The free-zero particular solution may use far
fewer columns than the initial Macaulay map. Census that actual support
before starting further dense work. Existing fixed-support minor and
normalized left-relation machinery can then attempt a genuine Q
certificate. Only its exact rational verification would upgrade the
finite-prime evidence.

The `*_D9_rank.json` record describes the full Macaulay support. For the
existing recovery tools use the separate `*.lift_manifest.json`, whose
associated modular multipliers have already passed a literal identity
check. Do not feed the raw census/rank record to the old dual verifier.

Commands, scheduled serially by root:

```sh
SW_TIMEOUT=10 SW_MEM_GB=1 swarm/sw run X29 swarm/X29/restart_macaulay.py swarm/X29/restart_macaulay_smoke.json --tag restart_macaulay_smoke --degrees 2 --rank-degree 2 > swarm/X29/runs/restart_macaulay_smoke.txt 2>&1
SW_TIMEOUT=10 SW_MEM_GB=1 swarm/sw run X29 swarm/X29/restart_macaulay.py swarm/X29/restart_macaulay_nonunit_smoke.json --tag restart_macaulay_nonunit_smoke --degrees 2 --rank-degree 2 > swarm/X29/runs/restart_macaulay_nonunit_smoke.txt 2>&1
SW_TIMEOUT=30 SW_MEM_GB=1 swarm/sw run X29 swarm/X29/restart_macaulay.py swarm/X29/runs/restart_cert_h0_Wm2_Q_L10.json --tag restart_h0_macaulay --degrees 7,8,9 > swarm/X29/runs/restart_h0_macaulay_census.txt 2>&1
SW_TIMEOUT=600 SW_MEM_GB=4 swarm/sw run X29 swarm/X29/restart_macaulay.py swarm/X29/runs/restart_cert_h0_Wm2_Q_L10.json --tag restart_h0_macaulay --degrees 9 --rank-degree 9 --prime 32003 > swarm/X29/runs/restart_h0_macaulay_rank.txt 2>&1
```

The first two commands are tiny artificial checks of the consistent and
inconsistent RREF branches. The expected positive identity is
`y*x-(x*y-1)=1`; neither toy has research significance.
The final command first repeats the small census and refuses dense work
if its gate fails. No new equations, saturation or geometric assumptions
are introduced. The original physical scope remains fixed second jet
`(1,0,1,1,1)` with the additional **third-jet fiber W=-2**.

## Completed outcomes

Both artificial controls passed after native-integer serialization of
FLINT exponents was fixed. The actual source degree histogram differs
from the planning sketch above. Its D8 matrix has 5150 rows and 4717
columns; at F32003 the ranks are 1999 and 2000 after adjoining 1.
Its unreduced D9 matrix has 9619 rows and 11236 columns, exceeding the
original gate. D10 exceeds the initial column cap.

Exact quartic redundancy elimination, proved in
`restart_h0_redundancy_proof.md`, leaves 14 generators with the same
degree-bounded span. The resulting D9 matrix has 9619 rows and 4900
columns and passes the original gate. It completed in 27.98 seconds,
with ranks 4608 and 4609 over F32003. Thus neither tested support
contains an identity at that prime. This is not a nonunit-ideal or Q
conclusion. The reduced D10 estimate is 4.772 GB and no matrix was
allocated. Actual D9 command:

```sh
SW_TIMEOUT=180 SW_MEM_GB=4 swarm/sw run X29 swarm/X29/restart_macaulay.py swarm/X29/runs/restart_h0_redundant_reduced.json --tag restart_h0_reduced_D9 --degrees 9 --rank-degree 9 --prime 32003 > swarm/X29/runs/restart_h0_reduced_D9_rank.txt 2>&1
```

A separate reduced-generator liftstd subsequently produced verified
modular identities on a larger support. Its Q recovery remained
inconclusive; see `result.md` and `runs/restart_h0_reduced_liftstd.json`.
