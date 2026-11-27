Last updated 2026-11-26 22:30 by X45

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
