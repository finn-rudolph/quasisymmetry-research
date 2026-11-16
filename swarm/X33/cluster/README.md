# X33 cluster package: MHS stage 10 over X24's generic second jet

The full task is **undecided**. Please generate and solve the following inputs
from a clean checkout of branch `swarm`. No network or package installation is
used by these scripts. Python needs `python-flint` and `numpy`; source imports
from X24/M19 are read-only. The generator writes only below `swarm/X33/`.

## First jobs

For the **original X24 nonzero-769-minor target**, prefer the same lower-
degree lift with an explicit L saturation:

```
python swarm/X33/cluster/generate.py --prime 32003 --off-L
python swarm/X33/cluster/generate.py --prime 32009 --off-L
```

These default to `cluster_full_offL_p32003` and `cluster_full_offL_p32009`.
The new exact rank theorem proves that every769minor is divisible by
`L=k3_6-4*k3_7-42` at this fixed seed. Thus X24's namedminor patch lies
inside L!=0. Adding `satL*L-1` to this45eq/43var lift gives50 equations in
48 variables with the five explicit guards, retaining degree<=7. It avoids
the higher degrees of rational second-transfer elimination and may be the
best original-target cluster job. The fullpipeline stage7 smoke passed;
see `runs/offL_lift_smoke7.txt`. No stage10 solve is claimed.

The unsaturated-by-L commands below additionally cover the rank-drop
complement. A nonunit result there could come entirely from L=0, and would
not settle the originally requested namedminor patch.

Give generation initially **48 GB / 1 CPU / 2 hours**. Local generation reaches
stage 9 in about one minute; expanding the final compatibility rows exceeds
the workstation's 4 GB cap. This is a memory failure, not a solver result.

```
python swarm/X33/cluster/generate.py --prime 32003 --tag cluster_full_p32003 --sections 0,1,2
python swarm/X33/cluster/generate.py --prime 32009 --tag cluster_full_p32009 --sections 0
```

Generation asserts the original Z5 chart identities, and at the end checks
45 equations / 43 effective variables / degree <=7 / joint affinity in the
higher variables. It then prints `EXPORTED <file>` lines. A `.solver.json` file
is a manifest, **not** an msolve input. For a small input the following `.ms`
line names the input. Large inputs are split into `.ms.partNNNN` pieces;
concatenate `stream.parts` in manifest order in the cluster job's scratch area
and verify the whole `stream.sha256` before passing the assembled stream to
msolve. Every committed artifact is below 1.8 MB individually.

Suggested first solve allocation: **32 CPUs / 256 GB / 12 hours**. The exact
choice is up to the orchestrator. Use exact linear algebra and retain the
leading ideal:

```
msolve -f ASSEMBLED_INPUT -o RESULT -g 1 -t 32 -v 2
```

If a solve is nonunit, rerun with `-g 2` to retain its full basis/dimension
information. The order is high jet variables first, then lower variables,
then the four guard inverses; compare another order only if useful.

The generator can also make a smaller specified slice using `--fix` with a
JSON mapping from the original chart coordinates `k3_1,...,k3_9,k4_2,...` to
rational constants. Such a job concerns only the slice. A small positive
pipeline test is `--stage 7 --tag smoke_p32003`, which does not decide stage10.

## What is being solved

The second jet is exactly X24's `generic` seed:

```
p=x+x^2+2xy+3y^2-xz-yz-z^2+...
B=(x+y+2z,-4x-2y+2z,1+x+2y+z)+...
C=2+p+..., D=3+...
```

The 29-parameter Z5 chart is read from X24's saved rational artifact. Constant
symbol and first-transfer elimination produces a polynomial lift instead of
expanding the 769-minor Schur fractions. The two finite pressure tails allow
c6=c7=0 through stage10. The resulting 43-variable system has 45 equations,
19 variables jointly affine, and no parameter-dependent elimination pivots.
The construction and exact equivalence proof are in `../structure.md` and
`../audit_reduction.md`.

Guards are `satW*W-1`, `2*satG-1`, `544*satH-1`, `480*satChart-1`.
Here W=216-8*k3_6+16*k3_7 before elimination, and H is the **normalized**
strain. The chart and the physical F0,C0,dp guards are nonzero constants.
The saved X24 high-block Delta guard is deliberately unnecessary in this
lift: **all rank strata are retained**. Thus a unit ideal for this larger
system implies the requested exclusion on Delta!=0 as well. Nonunit
components must still be checked for Delta!=0 before any finite-type use.
The modular exporter expands all terms and reduces every coefficient below
the prime, preventing the known msolve coefficient-reader bug.

## Outcomes and limits

- Unsectioned `[1]` with `-g 1/2`: no stage10 jet over this fixed second jet
  on U in that characteristic. Repeating at two primes is a **CLAIM** about
  characteristic zero; it is not an exact-Q nonexistence proof.
- Unsectioned nonunit: retain basis/dimension. Components may be complex-only
  or lie on Delta=0; finite jets do not prove existence of any field.
- Unit ideals after one or two random hyperplanes are **dimension probes**,
  not certified dimension bounds; genericity is unproved. Empty particular
  affine sections can miss positive-dimensional components.
- Timeout, memory exhaustion, or crash: no mathematical decision.

Report outputs in `swarm/ORCH/cluster/JOBS.md` and the bulletin. X33 will keep
working locally on exact smaller restrictions while these jobs run.
