Last updated 2026-11-26 22:54 by X45

# X45 cluster requests

## FIBRE

Priority 1 for measuring R3. One setup followed by nine independent elements, index 0..8, 16 cores, 64 GB and 2 hours per element. From the checkout root, use the project Python. The setup is needed once if the M70 cache is unavailable.

```bash
set -eu
export M70_TMP="$PWD/swarm/X45/scratch/models"
mkdir -p "$M70_TMP"
python swarm/M70/qmodel.py 15 4
python swarm/M70/evencore_q.py
```

Each array element runs the following. The cache may instead point to matching existing qmodel and evencore pickles. The driver rebuilds the small input. Compare its SHA-256 against fibre_hashes.txt.

```bash
set -eu
export X45_QMODEL="$PWD/swarm/X45/scratch/models/qmodel.pkl"
export X45_EC9="$PWD/swarm/X45/scratch/models/evencore_q.pkl"
export OMP_WAIT_POLICY=PASSIVE
python swarm/X45/cluster/fibre.py ../out/X45/FIBRE "$SLURM_ARRAY_TASK_ID" --threads 16 --rss 58 --timeout 5700
```

The three coordinates pairs in order are (3,7), (17818,27374), (31984,16887). The latter two are the first draws from random.Random(45). Each has a core, full low-jet, and I83 chain run. The ideal is saturated by eliminating the first variable in an explicit inverse equation, msolve master -e 1 --elim-drl 2 -g 2 -l 2. All unknown and inverse weights are one. This is the specified native contraction and length measurement with only g symbolic. A two-parameter unit line calibration does not apply. The wrapper's two-point toy has a spurious entire component at g=0 before saturation and returns length two after contraction.

Return the dimension and length, the control length at g=12345, and the intersection lengths printed. A finite special-fibre length counts bounded sheets with ramification and scheme multiplicities at THAT pair. A smaller length than 536 indicates loss from that chart after verifying generic degree 536. Core minus low measures loss on adjoining e5_1; other low coordinates may follow its pole by back-substitution. A positive-dimensional answer or failed 536 control needs separate interpretation. Three pairs do not prove the generic or mixed-characteristic answer. No radical or large basis transfer required.

## WALLPK

Priority 1 for R2, independent of FIBRE. One setup (1 core, 8 GB, 15 min) and two parallel 32-core, 128 GB, 8-hour jobs. Native transformed stage-9 wall, four exact stage-10 equations, P5=0, hs and kappa nonzero. All 5 remaining jet variables squared. Parameters ph, ps weight 1. Guard weights 4 and 16. The line is a unit at all three weights. CPU seconds and largest matrices for guards 1/4/16 were 12.8 / 6.8 / 3.1 and 114088x119716 / 15191x18147 / 25215x35394. Full line check in cal_PK2.txt. This is the first requested global test of this system.

Setup from repo root (run once, not concurrently with another rows_q generation in the same checkout). Before the solves, compare the printed hashes with r2_hashes.txt and r2_inputs.txt.

```bash
set -eu
mkdir -p swarm/X45/scratch ../out/X45/WALLPK
python swarm/X45/rows_q.py
python swarm/X45/wall.py ../out/X45/WALLPK --case PK
for gw in 4 16; do
  python -m qslib.msolve reweight ../out/X45/WALLPK/PK2.ms "../out/X45/WALLPK/PK2g$gw.ms" --guards "$gw"
done
```

Launch separately with gw=4 and gw=16.

```bash
qslib/cluster/gen_solve.sh -j 32 -t 27500 -G g1 -l 44 -- "../out/X45/WALLPK/PK2g$gw.ms"
```

Return answer, input hash, peak GB, time, build. A unit at either weight excludes every bounded-low point with h,s,kappa units and P5 in the maximal ideal at 65521, completing R2. Non-unit output in probabilistic mode needs exact confirmation on the plain/native system and a check of the remaining strata. A timeout is unfinished. R1 shares an unguarded projection but dropping kappa's guard gives a nonempty fibre already on the calibration line, so those are distinct questions.

## DOUBLE

Priority 1, R1. Three full planes, twins with guard weights 4 and 16, 32 cores, 128 GiB, 8 h per job (6 jobs). One setup, 4 cores, 12 GB, 20 minutes. The two transformed branches share the condition κ=0 and W2=[x²]W≠0. KU2nd has U=0; KP2nd has P5=0. Their union covers every genuine double-zero case with bounded low jet and unit hs. double is the native full stage-10 witness existence test (all 40 rows, all free directions), a requested independent comparison. All use jet Kummer exponent 2, ph,ps weight one, two guards (hs, W2). A unit for both transformed branches closes the true-double stratum, including escaping high jets. A unit for double alone excludes only native prolongations. A nonunit requires exact -l 2 confirmation; it would give an obstruction to the proposed exclusion, not a lift. Higher-order zeros have been deliberately left outside these tests. Their native positive-dimensional fibre at (3,7) was measured in r1_sample.txt.

Line L0 as in cal_PK2.txt. CPU (s) and maximum matrices (rows x columns) at guard weights 1 / 4 / 16 are below; logs cal_<case>.txt. Every indicated line gave [1].

| case | CPU 1/4/16 | largest 1/4/16 |
|---|---|---|
| KU2ndW2 | 2.6/1.1/0.3 | 59119x59318 / 8022x8221 / 2552x4384 |
| KP2ndW2 | 0.1/0.1/0.1 | 4813x5155 / 1207x1450 / 1237x1707 |
| doubleW2 | 2.7/1.1/0.3 | 59119x59318 / 8022x8221 / 5458x9047 |

Setup from repository root. Reuse the matching rational cache from WALLPK if available; run rows_q.py once otherwise (do not concurrently overwrite a shared cache).

```bash
set -eu
mkdir -p swarm/X45/scratch ../out/X45/DOUBLE
test -s swarm/X45/scratch/rowsQ.pkl || python swarm/X45/rows_q.py
python swarm/X45/double.py ../out/X45/DOUBLE KU2nd KP2nd double
for case in KU2ndW2 KP2ndW2 doubleW2; do
  for gw in 4 16; do
    python -m qslib.msolve reweight "../out/X45/DOUBLE/$case.ms" "../out/X45/DOUBLE/${case}g$gw.ms" --guards "$gw"
  done
done
```

Verify r1_hashes.txt against the intended files (first line is a timestamp). Then six independent solves, case and gw fixed as above. If using a no-write verification generator, supply -S to gen_solve.sh as for WALLPK.

```bash
qslib/cluster/gen_solve.sh -j 32 -t 27500 -G g1 -l 44 -- "../out/X45/DOUBLE/${case}g$gw.ms"
```

Return input hash, answer, build, wall time, memory. Even when a twin finishes, record each job's disposition.

## HCORNER

Priority 2. R4 on h=g=0 with bounded b, tau=g²t/κ and eta, including arbitrary original poles in t. Stage 9 plus the first three stage-10 obstructions; no rank or slope guards in the input, only sκ≠0. The augmented minor proves the required bounds on the ordinary open stated in strata.md. One exact solve with 16 cores, 64 GB and 6 h. Only s is symbolic. Native exponents one, two ordinary Rabinowitsch inverses; no two-parameter line calibration. At s=7, exact native -g 2 -l 2 yielded [1] in 1 s. The symbolic s run was unfinished at the local 105 s wall time, 1.53 GB peak. Unknown full answer, so use exact linear algebra. A unit covers the generic corner plus any point satisfying the explicit bounds. A nonunit gives candidates for the fifth equation and the relative valuations of h and g; return basis dimension/length if feasible.

Setup from root. Source and hash checked along with X45/DOUBLE; no need to rebuild a matching existing rational cache.

```bash
set -eu
mkdir -p swarm/X45/scratch ../out/X45/HCORNER
test -s swarm/X45/scratch/rowsQ.pkl || python swarm/X45/rows_q.py
python swarm/X45/corner_wall.py --generate-only
cp swarm/X45/scratch/corner_wall.ms ../out/X45/HCORNER/
```

Target corner_wall.ms SHA-256 ecb09fcda65c511c6337f52afb8083dc1d5e307c774d4219709e4fc60006374a, 78277 bytes. Use the project wrapper from root. With a check-only generator include -S as on WALLPK.

```bash
qslib/cluster/gen_solve.sh -j 16 -t 20000 -G g2 -l 2 -- ../out/X45/HCORNER/corner_wall.ms
```
