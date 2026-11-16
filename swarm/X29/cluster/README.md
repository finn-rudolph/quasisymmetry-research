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
| **`generic_s_reduced_p32003`** | a=h=k=1, r=t=s | s W != 0 | `swarm/X29/runs/restart_generic_s_span.json`; 37 equations, 10 variables, 229159 terms |
| **`a0_sw_reduced_p32003`** | a=0, h=2+w, k=1, r=2, t=2s-2 | s w != 0, W=4w | `swarm/X29/runs/restart_a0_sw_span.json`; 71 equations, 19 variables, 461510 terms |
| `generic_s_p32003` (archived larger input) | a=h=k=1, r=t=s | s W != 0 | `swarm/X29/runs/restart_generic_s_L11.json` and its equation chunks; 41 equations |
| second-prime replicas | same physical maps | same guards | rebuild at 32009, or explicitly reduce a Q source; never reinterpret modular coefficients at another prime |

The saved full generic-s model built successfully in the local 4 GB
budget. Its local msolve run at 32003 with pair cap 1000 terminated by
SIGSEGV after about 233 seconds; the last reported matrix was
119455 by 248632. The cause is undetermined. This is neither a unit nor
a nonunit result, and this package does not label it a memory failure.

The unsplit two-parameter model has also completed full stage eleven
under 4 GB. Exact post-export transformations give the two recommended
smaller inputs. `swarm/X29/restart_span.md` proves that the saved
invertible scalar row transformations preserve the generated ideal;
every resulting polynomial identity is verified. On the a=0 plane,
`swarm/X29/restart_rank_compact.md` first removes the two redundant graph
coordinates W=4w and iv_W=iv_w/4 by an explicitly verified consequence
of the original equations. It adds no guard and preserves s,w,
including h=0 at w=-2. These models are equivalent to their full L11
exported systems; they are not the separate necessary-only fallback.

Both reduced models remain undecided: their bounded 180-second
msolve runs at 32003, with pair caps 500 and 250 respectively, timed
out without a completed basis. These are the recommended cluster jobs.
A longer local retry of the broad model with pair cap 100 also timed
out at 900.104 seconds, on the same F32003 ideal under the unchanged
4 GB cap. Its saved status has return code 124 and no completed basis.
All local X29 runs have ended; `swarm/X29/result.md` records the outcome.

Separately, the exact-Q early-fixed-W source
`swarm/X29/runs/restart_cert_h0_Wm2_Q_L10.json` has completed and gives
unit ideals over both F32003 and F32009 already at L10. It fixes
(a,h,k,r,t)=(1,0,1,1,1) **and W=-2**; it has seven variables and 22
equations. `runs/restart_h0_chain_audit.json` verifies the source/pivot
chain and actual solver-input hashes. No Q certificate was recovered,
and the full umbilic second jet remains undecided. This narrower result
does not decide either recommended parameter model.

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

The expected completed outputs of these reproduction commands are respectively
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

For fresh reproductions, the same optional post-export reductions are
available in `restart_rank_compact.py` and `restart_span.py`. Their
proofs and commands are in the two Markdown files cited above. The
already saved recommended reduced models may be used directly.

## Expand exact solver input into small plain chunks

Prepare the recommended generic-s reduced input:

```sh
SW_TIMEOUT=120 SW_MEM_GB=4 swarm/sw run X29 swarm/X29/cluster/prepare_msolve.py \
  swarm/X29/runs/restart_generic_s_span.json \
  --tag generic_s_reduced_p32003 --prime 32003 \
  > swarm/X29/runs/cluster_prepare_generic_s_reduced_p32003.txt 2>&1
```

Prepare the recommended unsplit two-parameter reduced input:

```sh
SW_TIMEOUT=120 SW_MEM_GB=4 swarm/sw run X29 swarm/X29/cluster/prepare_msolve.py \
  swarm/X29/runs/restart_a0_sw_span.json \
  --tag a0_sw_reduced_p32003 --prime 32003 \
  > swarm/X29/runs/cluster_prepare_a0_sw_reduced_p32003.txt 2>&1
```

Both recommended preparations have completed. The generic-s input is
7,560,056 bytes in six chunks; the unsplit a=0 plane input is
13,718,115 bytes in ten chunks. Their exact manifests, ordered lists,
and checksums are present under `inputs/` with the displayed tags.

The archived larger generic-s L11 input was prepared with:

```sh
SW_TIMEOUT=120 SW_MEM_GB=4 swarm/sw run X29 swarm/X29/cluster/prepare_msolve.py \
  swarm/X29/runs/restart_generic_s_L11.json \
  --tag generic_s_p32003 --prime 32003 \
  > swarm/X29/runs/cluster_prepare_generic_s_p32003.txt 2>&1
```

For an unreduced fresh-build a=0 plane, use:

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
X29_CLUSTER_SECONDS=10800 bash swarm/X29/cluster/run_msolve.sh generic_s_reduced_p32003
```

Prepared external-allocation example (replace the core range with its
actual assigned CPUs; no scheduler or SSH command is included):

```sh
X29_CLUSTER_EXTERNAL_ALLOCATION=1 X29_CLUSTER_CORES=0-5 \
  X29_CLUSTER_SECONDS=10800 X29_CLUSTER_THREADS=4 \
  bash swarm/X29/cluster/run_msolve.sh generic_s_reduced_p32003
```

The shell verifies every input checksum, compiles the small provided C
wrapper, and invokes `timeout` and `taskset`. The wrapper concatenates
input pieces into an anonymous seekable `memfd`, which msolve opens via
`/proc/self/fd`. Solver output and logs use separate anonymous memory
files. On exit, it saves them as plain chunks no larger than 1.4 MB
inside `swarm/X29/cluster/results/`. Thus input/output expansion does not
create oversized disk artifacts. Each anonymous output has a 64 MiB
limit; exceeding it is an output-resource failure, not a mathematical
answer. The launcher requires a fresh output tag to avoid mixing old
and new chunks; supply it as an optional second argument. Compiler
temporary files stay in `swarm/X29/cluster/tmp/`. The shell also records
its wrapper exit status. SIGTERM is
forwarded to the solver and attempts a final bounded-output save;
SIGKILL or node loss may leave no final status.

Expected results are `<tag>.status.json`, `<tag>.wrapper_exit.txt`,
`<tag>.log.part*.txt`, and `<tag>.answer.part*.txt`. A successful exit
must be accompanied by the complete solver answer before reporting
anything. Preserve manifests and input hashes with results. Unit ideals
at several primes remain CLAIMs until a rational certificate or other
characteristic-zero argument is independently verified.

## Package validation

The archived unreduced generic-s solver input is 11,596,330 bytes,
41 equations and 10 variables in nine bounded chunks. The recommended
reduced inputs have the sizes given above. An independent final byte
inspection of **28 actual saved inputs**, including both recommended
jobs and the strengthened umbilic L10 calculations, passed: every
explicit coefficient literal is below its prime, there
are no fraction tokens, and every equation parses in FLINT's exact
modular ring. Hashes and exact audited file scope are saved in
`swarm/X29/runs/restart_cert_parser_audit.json`. Historical anonymous
inputs whose bytes were not saved are outside that audit's scope.

The C source passed `cc -std=c11 -Wall -Wextra -fsyntax-only`; the shell
launcher passed `bash -n`. The root's end-to-end artificial unit-ideal
smoke test also passed: return zero, complete unit basis, bounded output
chunks. The launcher received additional cancellation, fresh-tag,
local-core, and own-directory temporary-file checks. No external
cluster job has been launched by this package.

The supplied artificial smoke fixture is the inconsistent pair
`x=0, x-1=0` over F32003. Prepare and run it with:

```sh
SW_TIMEOUT=20 SW_MEM_GB=1 swarm/sw run X29 swarm/X29/cluster/prepare_msolve.py \
  swarm/X29/cluster/smoke_model.json --tag smoke --prime 32003
X29_CLUSTER_SECONDS=20 bash swarm/X29/cluster/run_msolve.sh smoke
```

The expected complete answer is the unit basis and exit zero. This
validates transport and execution only, and has no research meaning.

Root end-to-end check completed successfully: the supplied two-equation
unit fixture was prepared into exact chunks, compiled/launched through
`run_msolve.sh` on local cores0-5 with the4GB default, and returned
`[1]` at characteristic32003. The wrapper recorded returncode0 and
saved both bounded log and answer chunks. Artifacts:
`results/smoke_unit_checked.*` and `../runs/cluster_smoke_driver.txt`.
The launcher now also records setup failures, rejects reused result tags,
forwards cancellation through timeout, reaps the driver, confines compiler
TMPDIR to this directory, and enforces local cores0-5. Independent source
review is `../cluster_review.md`. No external cluster computation ran.
