# X29 standalone cluster jobs

This package prepares exact polynomial jobs; it does not submit them,
contact a cluster, install software, or change `swarm/sw`. Run commands
from the repository root of a clean checkout containing X29's saved
models and these scripts. All new files remain in `swarm/X29/`.

The strongest proposed jobs are the **full invariant stage-eleven**
systems below. A final unit ideal excludes that entire explicitly
localized parameter slice over the selected field. A finite-prime
answer does not prove a characteristic-zero exclusion. A nonunit basis
requires dimension, point, and reality analysis before any existence
claim. A timeout or memory failure is inconclusive.

| Job | Exact physical second jet | Guards | Input |
|---|---|---|---|
| `generic_s_p32003` | a=h=k=1, r=t=s | s W != 0 | `swarm/X29/runs/restart_generic_s_L11.json` and its equation chunks |
| `a0_sw_p32003` | a=0, h=2+w, k=1, r=2, t=2s-2 | s w != 0, W=4w | clean build below; use its completed L11 model only |
| second-prime replicas | same physical maps | same guards | rebuild at 32009, or explicitly reduce a Q source; never reinterpret modular coefficients at another prime |

The parameter plane includes the earlier a=0 line at w=-1 and the h=0
stratum at w=-2. It does **not** invert h=w+2. It excludes zero strain
s=0, where exact Killing continuations are already known. No statement
about nested tori follows from these local finite jets.

## Software and resource contract

The existing project environment must already supply Python, numpy,
sympy and python-flint. The external solver job needs Linux `memfd`, a
C compiler, GNU `timeout`, `taskset`, `sha256sum`, and `msolve` on PATH.
No install step is supplied or authorized. The scripts use at most four
solver threads and at most 10800 seconds per invocation. Run only one
heavy X29 job at a time.

**Local default remains 4 GB.** `build_model.sh` always calls
`swarm/sw run X29` with `SW_MEM_GB=4`. Moreover the checked-in
`swarm/sw` hard-clamps that environment variable to at most 6 GB before
setting `ulimit -v`. Merely requesting a larger scheduler allocation or
setting `SW_MEM_GB=128` cannot give a Python model build that memory.
A larger Python build therefore needs an explicitly authorized,
cluster-provisioned runner arrangement from the orchestrator; this
package does not modify or bypass the runner.

Once exact input chunks exist, the **external msolve job uses no
Python**. `run_msolve.sh` defaults to its own 4 GB limit. On an already
authorized external high-memory allocation only, set
`X29_CLUSTER_EXTERNAL_ALLOCATION=1`; this preserves the allocation's
inherited memory limit instead of imposing the local one. It never
raises a hard limit. Set `X29_CLUSTER_CORES` to the assigned external
cores; the local default is 0-5. These variables configure a prepared
job and are not an authorization or scheduler submission.

## Clean-checkout model builds

Reproduce the generic one-parameter line:

```sh
bash swarm/X29/cluster/build_model.sh generic-s 32003
```

Build the unsplit two-parameter a=0 plane:

```sh
bash swarm/X29/cluster/build_model.sh a0-sw 32003
```

The expected completed outputs are respectively
`swarm/X29/runs/cluster_generic_s_p32003_L11.json` and
`swarm/X29/runs/cluster_a0_sw_p32003_L11.json`, including all equation
chunks named by those files. Each nonfinal stage nine or ten also saves
an exact checkpoint and bounded compressed shards. A limited run can
resume with:

```sh
SW_TIMEOUT=10800 SW_MEM_GB=4 swarm/sw run X29 swarm/X29/restart_compact.py \
  --resume swarm/X29/runs/cluster_a0_sw_p32003_L10.checkpoint.json \
  --tag cluster_a0_sw_p32003_resumed \
  > swarm/X29/runs/cluster_a0_sw_p32003_resume.txt 2>&1
```

Only a checkpoint from a full **nonfinal** step can be prolonged.
The earlier exact saved generic model can be used directly without
repeating its finished build. Do not mistake an L10 checkpoint for a
completed L11 export.

## Expand exact solver input into small plain chunks

For the already saved generic-s L11 model:

```sh
SW_TIMEOUT=120 SW_MEM_GB=4 swarm/sw run X29 swarm/X29/cluster/prepare_msolve.py \
  swarm/X29/runs/restart_generic_s_L11.json \
  --tag generic_s_p32003 --prime 32003 \
  > swarm/X29/runs/cluster_prepare_generic_s_p32003.txt 2>&1
```

After the a=0 plane finishes:

```sh
SW_TIMEOUT=120 SW_MEM_GB=4 swarm/sw run X29 swarm/X29/cluster/prepare_msolve.py \
  swarm/X29/runs/cluster_a0_sw_p32003_L11.json \
  --tag a0_sw_p32003 --prime 32003 \
  > swarm/X29/runs/cluster_prepare_a0_sw_p32003.txt 2>&1
```

`prepare_msolve.py` preserves every equation, inverse relation, and
variable. It adds no affine slice. For a Q model it explicitly reduces
each rational coefficient and rejects denominator primes; for a modular
model it refuses to change the characteristic. The outputs in
`swarm/X29/cluster/inputs/` are:

* `<tag>.ms.part0000.txt`, etc.: ordered plain pieces of the fully expanded
  msolve file, each at most 1,400,000 bytes;
* `<tag>.parts.list`: exact concatenation order;
* `<tag>.sha256`: checksums of all pieces;
* `<tag>.manifest.json`: source-file hashes, whole expanded-input hash,
  characteristic, physical map, guards, variables, and equation count.

No expanded input larger than 2 MB is written as one disk file.

## Execute msolve on an existing allocation

Local bounded command (4 GB, four threads, cores 0-5):

```sh
X29_CLUSTER_SECONDS=10800 bash swarm/X29/cluster/run_msolve.sh generic_s_p32003
```

Prepared external-allocation example (replace the core range with its
actual assigned CPUs; no scheduler or SSH command is included):

```sh
X29_CLUSTER_EXTERNAL_ALLOCATION=1 X29_CLUSTER_CORES=0-5 \
  X29_CLUSTER_SECONDS=10800 X29_CLUSTER_THREADS=4 \
  bash swarm/X29/cluster/run_msolve.sh generic_s_p32003
```

The shell verifies every input checksum, compiles the small provided C
wrapper, and invokes `timeout` and `taskset`. The wrapper concatenates
input pieces into an anonymous seekable `memfd`, which msolve opens via
`/proc/self/fd`. Solver output and logs use separate anonymous memory
files. On exit, it saves them as plain chunks no larger than 1.4 MB
inside `swarm/X29/cluster/results/`. Thus input/output expansion does not
create oversized disk artifacts. Each anonymous output has a 64 MiB
limit; exceeding it is an output-resource failure, not a mathematical
answer. The shell also records its wrapper exit status. SIGTERM is
forwarded to the solver and attempts a final bounded-output save;
SIGKILL or node loss may leave no final status.

Expected results are `<tag>.status.json`, `<tag>.wrapper_exit.txt`,
`<tag>.log.part*.txt`, and `<tag>.answer.part*.txt`. A successful exit
must be accompanied by the complete solver answer before reporting
anything. Preserve manifests and input hashes with results. Unit ideals
at several primes remain CLAIMs until a rational certificate or other
characteristic-zero argument is independently verified.

## Package validation

The C source passed `cc -std=c11 -Wall -Wextra -fsyntax-only`; the shell
launcher passed `bash -n`. This does not replace an end-to-end tiny
solver smoke test. The root lane schedules that test serially before
any cluster handoff. No cluster job has been launched by this package.
