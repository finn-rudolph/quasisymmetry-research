Last updated 2026-11-26 22:39 by X45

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
