# X29/X27 exact rational lifts, degree-sorted generators

These are queued certificate attempts, **not new exclusions**. The sources
are the saved exact-Q equations; no finite-field input is promoted to Q.
The exporter sorts the original generators by total degree, then term count,
while retaining their permutation. It uses Singular `liftstd` so that the
transformation is accumulated during basis construction. Earlier attempts
largely started from the opposite generator order (highest degree first).
No improvement in runtime is promised.

From a repository checkout, export without solving:

```
python swarm/X34/cluster/x29_jobs.py
```

Every `EXPORTED ...manifest.json` identifies a source broken into <=1.3 MB
byte chunks. `source_sha256` checks the concatenation. To solve one manifest,
with the cluster allocation chosen by the orchestrator (initial suggestion:
1 CPU, 64 GB, 3 hours):

```
python swarm/X34/cluster/x29_replay.py swarm/X34/x29/cluster_a0_line.manifest.json --seconds 10800
python swarm/X34/x29/verify_lift.py swarm/X34/x29/cluster_a0_line.manifest.json
```

The first process does not itself certify anything. The verifier parses
all multipliers with python-flint and checks `sum(h_i*f_i)=1` **exactly over
Q**, using the original model's generator order. It validates source hashes,
the complete permutation, and all coefficient arithmetic independently of
Singular. Multipliers are emitted as bounded chunks, gzip-compressed during
verification; return all `.manifest.json`, `.verified.json`, source chunks,
multiplier chunks, count files and status/log files. The manifest and source
paths remain within `swarm/X34/`; no prior-lane files are altered.

Each job's exact scope:

| Suffix | Source second jet (a,h,k,r,t) | Additional hypotheses | Stage |
|---|---|---|---|
| `x27_generic` | (1,1,1,1,1) | W != 0 | 11 |
| `random1` | (2,-1/2,2,-3/2,-1) | W != 0 | 11 |
| `random2` | (1,-3,1/2,-2,-3) | W != 0 | 11 |
| `random3` | (-1/2,2,3,1,-2) | W != 0 | 11 |
| `random4` | (1/2,3/2,2,1,1) | W != 0 | 11 |
| `random5` | (-1/2,-2,1/2,-2,-1/2) | W != 0 | 11 |
| `random6` | (3/2,1,2,3,-2) | W != 0 | 11 |
| `a0_line` | (0,1,1,2,2s-2) | s != 0; W=-4 is forced | 11 |
| `h0_Wm2` | (1,0,1,1,1) | additional THIRD-jet condition W=-2 | 10 |

The `h0_Wm2` job is a useful smaller extra target, **not** an exclusion of the
whole umbilic second-jet slice. Its reduced ideal is exactly equivalent to
the source by the existing checked quartic-redundancy identities in X29.

All models use the stellarator parity sigma(x,y,z)=(x,-y,-z), harmonic chi,
B=grad chi, div u=0, [u,B]=0, u.B=1, with chi odd and u anti-invariant. The
physical normal form and source chart guards are recorded in the models.
If and only if exact multiplication succeeds, the algebraic ideal has no
zeros over any characteristic-zero field, and the established source chart
reduction transfers this to the specified finite-jet fiber. This does not
exclude other second jets or prove global toroidal nonexistence.

`NOT_UNIT`, timeout, crash, missing multiplier, or a failed identity means
no certificate. A solver `[1]` alone is not accepted. A successful lift over
F_p has only finite-field scope and is never called a Q proof.

## Optional cheaper CRT continuation on the smaller h0 fiber

```
python swarm/X34/cluster/x29_crt_continue.py
```

This is a distinct route: continue the existing **unsorted** 14-generator
`liftstd` computation at up to 30 primes, at most 180 seconds per prime and
7,000 seconds overall. The first three verified modular certificates are
reused read-only from X29; every newly produced file is in X34/x29/crt.
Estimated typical cost from the two existing large-prime timings is about
35 minutes, though actual time/space can change. Use one CPU and initially
8 GB. The exact source order/method is unchanged, which is required for
consistent reconstruction; this job is not combined with sorted lifts.

All 23,126 multiplier supports agreed across the three saved primes. A
75-bit CRT modulus only reconstructs rationals of roughly 37-bit height;
the earlier successful a0 dual certificate needed 419 bits. Thus absence
of reconstruction at three primes is not evidence that this continuation
must fail. Equally, stable support does **not** guarantee the modular
representatives are reductions of a common rational vector. No amount of
CRT agreement is accepted without literal exact-Q multiplication.

The driver prints `exact_rational_certificate` only after the copied,
audited X29 routine verifies all multipliers against the original rational
source. It immediately repeats that verification without Singular. If the
run stops before this condition it is still inconclusive, even if every
finite-field identity is valid. The output theorem would cover only
(a,h,k,r,t)=(1,0,1,1,1), W=-2, stage10, as in the table above.
