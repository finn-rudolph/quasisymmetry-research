Last updated 2026-11-24 13:01 by the orchestrator (Claude Opus 5.5)

# qslib: the shared library of the quasisymmetry project

Code that lanes import instead of rewriting it: msolve input and output, exact-arithmetic helpers, the acceptance
tests for a candidate, a generic cluster driver, and reference copies of two jet engines with a regression suite. No
mathematics of its own.

## Policy

- Small and essential: only what at least two future lanes will plainly need, or what prevents a known class of
  silent error. When unsure, leave it out.
- Every public function has a docstring and at least one test. The whole suite runs in two to three minutes on four
  cores under 3 GB (command below).
- Dependencies: only those pinned in `pyproject.toml` / `uv.lock` (numpy, scipy, sympy, mpmath, python-flint, jax,
  matplotlib; pytest for the tests). A new one needs the orchestrator. Heavy ones (jax, sympy) are imported inside
  the function that needs them: `import qslib.msolve` costs only the standard library.
- Stable, explicit interfaces; no printing in library functions (the command line of `qslib.msolve` prints); no disk
  caches; deterministic. Inside the package imports are relative, so a lane's own module of the same name cannot
  replace a library module.
- The library does not replace the second engine: a decisive claim is still cross-checked by an independently
  written engine (`rules/COMMON.md`, Standards). It makes that check cheap.

## Modules

| Module | What | Needs |
|---|---|---|
| `qslib.msolve` | strict msolve input format: writer, linter; runner; answer parser; `vdim` | standard library (numpy in `vdim`) |
| `qslib.exact` | rationals, residues mod p, rational reconstruction, primality, sympy <-> flint | sympy / python-flint only in the converters |
| `qslib.acceptance` | acceptance tests of `PROBLEM_STATEMENT.md` for a closed-form candidate | jax, numpy |
| `qslib/cluster/gen_solve.sh` | generic cluster driver: generator, then msolve on each target, honest exit status | bash, python3, msolve |
| `qslib.engines` | reference jet engines: `pline`, `pcross`, `axis` (M35: symmetry line and axis-type point, vacuum and pressure), `jetsys` (M36: generic points of U) | python-flint (`jetsys`: numpy) |

Scripts run from the repository root (`swarm/sw run` puts it on `PYTHONPATH`): `from qslib import msolve`.

## Usage: `qslib.msolve`

```python
from qslib import msolve

# polys: python-flint mpolys (fmpz, fmpq, nmod, fmpz_mod), sympy expressions, {exponents: coefficient} dicts,
#        or strings in the strict grammar.  Rationals are reduced mod p (char p) or cleared (char 0).
info = msolve.write_input("swarm/M41/runs/ax_p65521_nr2.ms", polys, 65521,
                          variables=None,          # default: the names of the first polynomial's context
                          guards=[16*h0 + g0],     # assumed non-zero: adds zg0 and (16*h0+g0)*zg0 - 1
                          target=nr2)              # Rabinowitsch: adds zt and nr2*zt - 1
# info.variables, info.n_polys, info.dropped_variables (unused ones are not declared), info.sha256

run = msolve.run_msolve(info.path, timeout=600, mode="g2", threads=4, max_pairs=2000)   # timeout is required
ans = run.answer                    # run.returncode, run.seconds, run.max_rss_kb, run.rlimit_as, run.timed_out
if not ans.ok:                      # crash, kill, timeout, empty / truncated output, rejected input
    ...                             # NO ANSWER: not a result.  ans.reason says why
elif ans.is_unit:                   # [1]: the target is in the radical, modulo this prime: a CLAIM
    ...
else:
    ans.basis, ans.leading_monomials(), ans.vdim()     # vdim: number of solutions with multiplicity (None: infinite)

msolve.extend_input("base.ms", "next.ms", equations=["nr2"], target="ni2")   # append a proved target as an equation
msolve.lint_file("old.ms").summary()            # 'OK' | 'WARN: ...' | 'ERROR: coefficient-not-first x3, ...'
msolve.read_answer("cluster/x.answer", mode="g1")       # the same Answer for a file from the cluster
```

Command line (exit status in brackets):

    python -m qslib.msolve lint FILE...                    [1 if a file is outside the strict format]
    python -m qslib.msolve answer FILE [--mode g1|g2|solve]  [3 for NO ANSWER]
    python -m qslib.msolve run FILE --timeout S [--mode ..] [--threads N] [--pairs M] [--elim K]   [3 for NO ANSWER]

`ans.is_unit` raises `NoAnswerError` when there is no answer, and `bool(ans)` is an error: a failed run cannot be read
as "not the unit ideal". `run_msolve` lints the input first (an input with errors is not run), removes a stale output
file, sets `OMP_NUM_THREADS` for the child, kills the process group at the timeout, and accepts the output only if
msolve exited with status 0 and the output is complete (as many elements as its header announces, closed by `]:`).

## Usage: `qslib.exact`

```python
from qslib import exact
exact.to_fraction("-9/4")                  # Fraction(-9, 4); floats are refused
exact.mod_p("-9/4", 65521)                 # 16378; ZeroDivisionError if p divides the denominator
exact.rational_reconstruction(16378, 65521)   # Fraction(-9, 4), or None: a candidate, check it at another prime
exact.is_prime(2**31 - 1)                  # deterministic below 3.3e24
names, terms, modulus = exact.poly_terms(f)   # f: flint mpoly, sympy expression / Poly, or dict with variables
exact.sympy_to_flint(expr, ["x", "y"])     # fmpq_mpoly; with modulus=p an nmod_mpoly
exact.flint_to_sympy(f)
```

## Usage: `qslib.acceptance`

```python
import jax, jax.numpy as jnp
from qslib import acceptance

def B(x): ...            # x (3,) -> (3,)   closed form, JAX-traceable
def psi(x): ...          # x (3,) -> scalar
diag = acceptance.make_diag(B, psi)                  # or make_diag_map(X, psi_of_q, k=1) for B = dX/dq_k
res = acceptance.evaluate(diag, [surface_1, surface_2, surface_3], dpdpsi)   # point arrays [N, 3], one per surface
res["per_surface"]       # div, force, two_term, current, triple, Bvar: residuals must sit at round-off (< 1e-12)
res["killing"]           # defect ~ 1e-16: a Euclidean symmetry (axis, pitch given); 1e-3 .. 1: none
res["equilibrium"], res["quasisymmetric"], res["b_varies"], res["no_symmetry"], res["accepted"]
```

Templates: `tests/test_acceptance.py` with `tests/qs_test_fields.py` (a Cartesian closed form; a candidate given by a
coordinate map). Reference numbers: helical equilibrium: all residuals 1e-14 or below, Killing defect 2e-16, screw
pitch 1/k; Solov'ev: defect 1e-16, rotation; Landreman's family 1 at eps = 0.1: force 6e-15, two-term 0.11-0.15,
defect 0.085. Not tested by the library: that the surfaces are compact nested tori; and a `FOUND` needs a symbolic
identity or a 40-digit check in addition (`rules/COMMON.md`).

## Usage: `qslib/cluster/gen_solve.sh`

    sbatch ... swarm/ORCH/cluster/shell_job.sbatch <lane> \
      'qslib/cluster/gen_solve.sh -g "python -B swarm/<lane>/gen.py --p 65521 --tag a" -t 30000 -m 2000 -G g1 \
           -o <outdir> -- swarm/<lane>/runs/a_base.ms swarm/<lane>/runs/a_nr2.ms'

Runs the generator, then msolve on each target (linted first) with the timeout, `-t $SLURM_CPUS_PER_TASK` and `-m`;
prints per target sha256, the linter's verdict, the command, exit status, seconds, peak memory and the head of the
answer. Exit status 0 only if every target has an answer; 1 if any target has none (timeout, crash, kill, empty or
truncated output, missing, stale or rejected input); 2 if the generator failed. So `afternotok` fires and a
"COMPLETED" job holds every answer. It finds `qslib` from its own location (no `PYTHONPATH` needed).

## Usage: `qslib.engines`

```python
from qslib.engines import axis                       # the finite statements (AX) / (AX_p) at an axis-type point
system = axis.axis_system(L=9, par=dict(h0=4, g0="-9/4", s0="-3/2"), p=65521, vac=True, mode="i")   # 13 s, 90 MB
files = axis.write_axis_inputs(system, "swarm/<lane>/runs", tag="a")      # {'base': WrittenInput, <target>: ...}
ans = msolve.run_msolve(files["base"].path, timeout=600, mode="g1", threads=2).answer
ans.vdim()                                           # 536: the degree of the stage-9 ideal on this slice (mod p)

axis.axis_system(9, dict(h0="sym", g0=6), vac=True, mode="iib", parameter_pivots=True).guards   # [h0, h0 + g0/16]

from qslib.engines.jetsys import JetSys              # stage-L jet equations at a generic point, bilinear, numpy
S = JetSys(9); S.residual(X); S.jacobian(X); S.residual_exact(X_as_fractions_or_ints, p=None)
from qslib.engines.pcross import crossing, conditions    # the engine itself: series in the adapted line data
```

As a cluster generator: `python -m qslib.engines.axis --L 9 --mode iib --h0=sym --g0=6 --pelim 1 --plast 1 --tag t
--out DIR` (the flags of `swarm/M35/ax1.py`, plus `--out`; negative values as `--g0=-9/4`).

The engines are copies of lane files; each file states its source (lane, sha256) and every change. They are pinned
by `tests/test_engines.py`:

| Known result | Through the library | Second engine |
|---|---|---|
| (AX)(i), vacuum, stage 9, mod 65521: degree 536 at (h0, g0, s0) = (4, -9/4, -3/2), 535 at (1, 6, 1) | `axis` (13 s each) | `swarm/M31/qexp.py` imported from its lane (0.5 s): same degrees, different unknowns |
| (AX)(i), stage 10 at (1, 6, 1): unit ideal (28 raw conditions) | `axis` (29 s, 130 MB) | `swarm/M31/qexp.py` |
| (AX_p)(ii-b), pressure, stage 9: s1, nr3, ni3 in the radical at (1, 6, 1/2, -1/3); none on 16 hh + g0 = 0 at (1, -16, 0, 0) | `axis` (14 s each) | - |
| (AX)(ii-b), vacuum, g0 = 6, h0 symbolic, stage 9: targets in the radical off h0 (16 h0 + g0) = 0; the guards are found by the elimination | `axis` with parameter pivots (15 s) | the numeric slices h0 = 1, 5/3 at stage 8: same reduced basis after specialisation |
| the conditions are the Cartesian residuals of the one-system, level 8 (knowledge K38) | `pline`, `pcross` | the referee's `swarm/M35/review_checks/cart8.py`, run unchanged against the copies (4 s); a deliberately wrong constant in the copy makes it print FAILED |
| M36's certified real stage-9 jet: exact residual 1.6e-59 over the 765 equations | `jetsys` | - |
| X3's and X12's certified centres solve stage 9; q10 maxima 2244.73059 and 3.3557e-6 | `jetsys` | `swarm/M16/vj.py` imported from its lane |

All of these are statements modulo one prime, on slices, or numerical: regressions of the engines, not proofs. Not in
the suite: stage-11 results (generation takes more than 15 minutes), M18's stage-10 jets, M31's engine as a library
module (it divides by g0; it stays the cross-check in its lane). python-flint keeps polynomial contexts for the life
of the process (about 40 MB per slice): run many slices in separate processes, as `tests/engine_checks.py` does.

## msolve format pitfalls (msolve 0.11.0; master)

Use `write_input`; lint anything else. The strict grammar (module docstring of `qslib/msolve.py`): one polynomial per
line, separated by commas; a term is `[sign] integer [* var[^int]]...` with the coefficient first, every variable at
most once, no parentheses; like terms combined; every variable declared on line 1; in characteristic p integers only.
Each line below was observed with msolve 0.11.0 and is pinned by `tests/test_msolve_live.py` (table
`tests/msolve_cases.py`). "Silent" = exit status 0 and a complete, plausible answer. The column "master" is msolve
master 0ae16f24 (the cluster's second build, `rules/CLUSTER.md`) on the same cases, run once by M84
(`swarm/M84/runs/pitfalls_master.txt`, `swarm/M84/pitfalls_master.py`) and not pinned by a test: "refused" = exit
status 1, no answer; "silent" = misread as by 0.11.0; "-" = not run on master. The linter stays mandatory for both.

Silent misreadings (0.11.0):

| Input | msolve 0.11.0 reads | Linter code | master |
|---|---|---|---|
| `z*16*x` (number not first in its term) | `z*x` | coefficient-not-first | refused (char p and 0) |
| `2/3*x-1` in characteristic p | `2*x-1` | rational-in-char-p | refused |
| a variable missing from line 1 (`x-1, z-2` over `x,y`) | drops it; here `[1]` | undeclared-variable | refused |
| `x**2` | `x` | power-operator | refused |
| `(x-1)*(y-2)`; `sat*(-12*x)-1` | no expansion; `[1]`; `sat-1` | parenthesis | refused |
| `x+x-2`; `2*x+3*x-5` (like terms) | keeps one: `x-2`; `3*x-5` | like-terms | **silent** (also `x-1+1+y`, and in char 0) |
| `x*x`, `x^2*x` (variable twice in a term) | `x` | repeated-variable | refused (char p and 0) |
| `y-1+0*x` (zero coefficient, not first) | `y-1+x` | zero-coefficient | **silent**; in char 0 too (0.11.0 spins there) |
| `2*x+-3*y` (`+-`, `--`, `-+`) | an extra constant term 1: `2*x+1-3*y` (lost only if a constant follows) | double-sign | refused (`+-` in char p and 0, `--`) |
| `2x-4`; `1.5*x`; `1e3*x`; `2*-x` | `[1]`; `x`; `x`; wrong | syntax | refused |
| blank or comment line before the variables; `#` line in the body | `[1]` | header, syntax | refused (blank first line, `#` in the body) |
| first-written coefficient of a polynomial >= 2^31 (char p) | truncated to 32 bits | coefficient-ge-2^31 | **silent** (2^31, 2^32 + 3, constant 2^31) |
| any coefficient >= 2^63 (char p) | saturated at 2^63 - 1 | coefficient-ge-2^31 | **silent** (2^63, 2^64 + 9) |
| exponent >= 65536 | modulo 65536 (`x^65536` = 1) | exponent | - |
| characteristic not prime | computes "modulo" it | characteristic | - |
| `x/2-1` in characteristic 0 | `[1]` (`2/3*x`, `x-1/2` are read correctly there) | division | refused |

Not silent, but no answer (0.11.0): empty list of polynomials (exit status 0, NO output); the polynomial `0`; a
coefficient divisible by p or `0*x` written first (exit status 1); leading `+` (segmentation fault); `0*x` in
characteristic 0 (does not terminate, floods stderr at 25 MB per second); a variable declared twice; characteristic
>= 2^31. Master: the same, except leading `+` (exit status 1), `y-1+0*x` in characteristic 0 (silent misreading,
row above) and a characteristic >= 2^31 (read with `-g`: 2^31 + 11 gave the right basis; the writer and the linter
still refuse it).

Read correctly (the linter accepts them; some with a warning): spaces and tabs between tokens (msolve drops ALL
white space, so `1 0*x` is `10*x` and `x y` is `xy`: the linter rejects white space inside a number or a name);
indentation and trailing spaces; implicit coefficient 1; negative coefficients; `x^1`; coefficients in [p, 2^31) (warning `unreduced-coefficient`); variable names that
contain one another (`x`, `x1`, `x10`; `s`, `sat`); terms of several thousand characters; several polynomials on
one line, a polynomial over several lines, a trailing comma, CR LF, no final newline, blank lines between
polynomials (warning `layout`); unused declared variables (warning: they change the dimension msolve sees); a
repeated polynomial; a non-zero constant generator.

Environment: under a virtual-memory limit (`ulimit -v`; `swarm/sw run` set one until 23 Nov and now caps resident
memory with a cgroup, `SW_ULIMIT=1` restores the old limit) msolve started WITHOUT `OMP_NUM_THREADS` segfaults
(3 GiB; empty output file) or runs for ever at 100 % CPU (2 GiB); with the variable set it runs. `run_msolve` and
`gen_solve.sh` set it; a plain shell does not. Always use a timeout.

Reading the answer (the details behind `rules/COMMON.md`, msolve; not re-tested here except where a test is named):
- `[1]` (`-g 1` or `-g 2`) means the unit ideal mod p: a CLAIM; two primes are the minimum. Guards enter as
  `guard*t - 1`, targets as `target*t - 1` (Rabinowitsch); `write_input` does both.
- A result with free parameters holds off the guard loci only; each guard locus is a separate statement.
- Parameter slices miss isolated exceptional parameter values. A statement for all parameters needs the parameters
  symbolic (or an argument); when the symbolic run is not `[1]`, eliminate to the parameters (`elim=k`,
  `Answer.elimination_ideal()`) to find the exceptional values and test them one stage higher.
- Characteristic 0 (multi-modular) is evidence, not a certificate. In characteristic 0 `-e k -g 2` prints only the
  elimination ideal; in characteristic p the whole basis in the block order.
- `-l 44` (probabilistic linear algebra) is silently replaced by `-l 2` for p < 2^15; a `[1]` with `-l 44` at a prime
  in (2^15, 2^16) is sound, a non-unit answer is not (`Run.probabilistic`). `-m <pairs>` caps the pairs per F4 matrix:
  same basis, less memory.
- Locally, two symbolic parameters at stage 10 usually exceed 3 GB within minutes: prepare a cluster request.
- Singular as the second engine: it reads `x^2/3` as `x^(2/3)` and carries on after an error; give it
  `(2/3)*x^2`, and require that its output holds no `?` line (`tests/test_msolve_live.py`, `singular_basis`).

## Tests

    MALLOC_ARENA_MAX=2 swarm/sw run <ID> -m pytest -q qslib/tests            # whole suite, 2.5 minutes
    MALLOC_ARENA_MAX=2 swarm/sw run <ID> -m pytest -q qslib/tests --deselect qslib/tests/test_engines.py   # 35 s
    python -m pytest -q qslib/tests/test_msolve_format.py                    # no msolve, no jax: under a second

JAX under a 3 GiB address-space limit aborts unless malloc arenas are
capped; `qslib.acceptance` does this itself at its first use of JAX, the variable covers scripts that use JAX before.
Tests that need msolve or Singular are skipped where these are not installed; the tests named "pitfall" pin msolve
0.11.0 and are skipped for another version (then re-run the probes and update the table above). The pin is keyed on
the binary: msolve master also answers `-V` with 0.11.0, and `msolve_version` reports a build whose help text lists
`--elim-drl` as '0.11.0+dev', so with master on PATH the pitfall tests are skipped, not run against it.

| File | Tests |
|---|---|
| `tests/test_exact.py` | `qslib.exact`; primality against flint, conversions round trip |
| `tests/test_msolve_format.py` | parser, linter (every code), writer (round trips, fault injection of the self-check), answer parser (every NO ANSWER case), `vdim`, command line |
| `tests/test_msolve_live.py` | writer -> msolve = Singular `std` at two primes and over Q; tolerated inputs; the pitfall table; runner (crash, spin, timeout, stale and truncated output, the `OMP_NUM_THREADS` trap) |
| `tests/test_acceptance.py` | helical, Solov'ev, Landreman fields; coordinate map against the Cartesian form; Killing defect on synthetic samples |
| `tests/test_cluster_driver.py` | `gen_solve.sh` on tiny inputs: exit status 0 / 1 / 2, stale and rejected targets |
| `tests/test_engines.py` (+ `engine_checks.py`, `data/`) | the regression table of "Usage: `qslib.engines`"; flint-heavy checks in subprocesses; needs the lane directories `swarm/M31`, `swarm/M35/review_checks`, `swarm/M16` for the second engines (skipped without them) |

## Adding to the library

1. The need: at least two lanes, or a class of silent error. Say which in the commit or the lane's `result.md`.
2. Lanes do not edit `qslib/`: develop in the lane's directory, with tests; the orchestrator moves it in after review.
3. A public function has a docstring that states inputs, outputs, evidence level of what it returns, and what it
   does NOT check; and a test against something independent (a second tool, a known closed form, fault injection).
4. No new dependency without the orchestrator (`pyproject.toml`, `uv lock`, `uv sync`); heavy imports inside the
   function; no printing, no caches on disk, no global state, no paths into a lane's directory.
5. Keep the suite fast: tiny msolve inputs with a timeout, small JAX samples, one subprocess per flint-heavy test.
