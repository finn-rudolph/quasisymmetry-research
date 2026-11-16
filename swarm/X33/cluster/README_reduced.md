# X33 reduced cluster jobs: both branches of the fixed-second-jet MHS problem

The stage-10 question is still undecided. This package uses the exact
second-transfer reductions to lower the variable count. It must solve
**both** branches below to exclude the full rank-two slice over X24's fixed
generic second jet.

For the original X24 retained-minor target, prioritize the generic branch:
the exact rank-drop theorem proves Delta!=0 implies L!=0 at this fixed
second jet. The L=0 jobs address its complement and are necessary only for
excluding the larger full W-guarded slice. The lower-degree43-variable lift
with `generate.py --off-L` is another preferred original-target job; see
`README.md`. It keeps degree<=7 rather than expanding Laurent Schur rows.

## Inputs already generated locally

Both full L=0 stage10 inputs are ready in `generated_reduced/`:
`reduced_zero_fast_p32003.solver.json` and
`reduced_zero_fast_p32009.solver.json`. Each has30 guarded variables,
34 equations and degree11, with approximately9.3MB in six hashed parts.
Their30 compatibility equations contain341200 and341201 terms respectively.
Each unsectioned local solve timedout30s at degree8 (about79k by359k F4
matrix), with no mathematical decision. These inputs can go directly to
larger solves; generation need not be repeated.

**Prefer the further pressure-reduced inputs**
`reduced_zero_pressure_p32003.solver.json` and
`reduced_zero_pressure_p32009.solver.json`. They apply the verified constant
pivot -160 to those source polynomials:29 compatibility equations in25
active coordinates, fully guarded29variables/33equations,degree11,
about8.72MB in five hashed parts. Source part hashes and the verified
substitution are recorded in their model manifests. The old inputs remain
as an equivalent intermediate cross-check.

The fully reduced low-coordinate alternatives are also complete:
`reduced_zero_low_p32003.solver.json` and
`reduced_zero_low_p32009.solver.json`. These have27 compatibility equations
in23 low coordinates; with all four guard inverses they have31 equations
in27 variables. Degree rises to13 and each input is about35MB in20 hashed
parts. `postprocess_extra.py` verifies the invertible constant row
combinations and records source hashes. Compare these with the smaller
degree11 pressure-reduced inputs rather than assuming fewer variables
must be faster. The local32003 low-core probe timedout30s before reporting
any F4 progress; no decision was obtained.

The generic L!=0 generator completedstage9 but exceeded4GB formingstage10.
It still requires cluster generation. ORCH confirmed submission of the
priority `generate.py --off-L` jobs at both primes in its23:43 bulletin
message; JOBS.md lists them at23:50. No outcome was recorded at the final
local check on15Nov2026 at23:56EST. These external jobs belong to the
orchestrator; all X33 local runs have ended.

Use a clean checkout of branch `swarm`, from the repository root. The
prepared cluster Python needs `python-flint` and `numpy`; the scripts use
no network or installation. They write only below `swarm/X33/`. Local
invocations must instead run through `swarm/sw run X33` with the lane's
memory, core, and timeout limits.

## Four primary jobs

Start with unsectioned generation and solving at both primes:

```
python swarm/X33/cluster/generate_reduced.py --branch generic --prime 32003
python swarm/X33/cluster/generate_reduced.py --branch zero --prime 32003
python swarm/X33/cluster/generate_reduced.py --branch generic --prime 32009
python swarm/X33/cluster/generate_reduced.py --branch zero --prime 32009
```

The default tags are `reduced_generic_p32003`, `reduced_zero_p32003`, and
their 32009 counterparts. Default output is
`swarm/X33/cluster/generated_reduced/`; model checkpoints remain in
`swarm/X33/runs/`. Context compression is enabled by default, and large
reconstruction jets are not exported. `--no-compress` is a diagnostic
option. A small pipeline smoke test adds `--stage 8 --tag reduced_smoke8`;
it tests generation/export only and does not decide stage 10.

The generator calls the reduced model and safe solver exporter in one
process, releasing the model first. It verifies every selected determinant
and adjugate identity, the eliminated equations, branch scope, and final
presentation bounds. A determinant requiring any unapproved inverse stops
generation and saves a partial model; the wrapper does **not** present that
partial model as a completed stage-10 solver input.

Both branches also attempt the now-proved pressure fourth-transfer
elimination, accepting only an explicitly verified Laurent-unit coefficient.
The final equation substitution is checked. If its particular row basis
has no individual permitted-unit coefficient, it records a skip and exports
the valid intermediate core. The theoretical24/26 generic and25/29 zero
cores need no new guard (`../pressure_fourth_theorem.md` and
`../pressure_on_divisor_theorem.md`). The generic executable step passed a
restricted smoke test; the zero step passed on both completed full inputs.
No fullgeneric stage10 model is yet available locally.

Initial resource suggestion: generation 1 CPU / 64 GB / 2 hours; solving
32 CPUs / 256 GB / 12 hours. These are starting allocations, not measured
requirements. The smaller variable count can increase polynomial degrees
and term counts. The uncompressed 43-variable alternative below may be
preferable for F4 despite its larger number of variables.

## Inputs, bounded parts, and solver invocation

The safe exporter prints `EXPORTED` lines for `.solver.json` manifests and,
when small enough, complete `.ms` inputs. A `.package.json` is an index and
scope record; neither JSON file is itself msolve input.

For a split input, read `stream.parts` from its `.solver.json` and concatenate
those files **in the listed order**, with no inserted bytes. Verify each
part's SHA-256 and the assembled stream's `stream.sha256`. Assemble on
cluster scratch rather than committing a large file. Individual artifacts
in the lane are smaller than 1.8 MB. Do not concatenate by a wildcard: old
parts with the same prefix may exist from a previous run.

The stream has the standard msolve format: variable names, characteristic,
then comma-separated expanded polynomials. Coefficients are reduced modulo
the prime before printing, avoiding the known large-coefficient reader bug.
The default order puts higher k-level variables first, then lower ones and
the guard auxiliaries; `--order source` or `--order low-first` can generate
comparison inputs if useful.

```
msolve -f ASSEMBLED_INPUT -o RESULT -g 1 -t 32 -v 2
```

For a nonunit ideal retain dimension/leading-ideal information and rerun
with `-g 2` if a full basis is useful. Preserve the generator log, solver
log/result, coefficient field, branch name, and input hash with every
reported outcome.

## Why the two branches cover the problem

Use the original chart names `a=k3_6`, `b=k3_7` and define

```
L=a-4b-42,
W=216-8a+16b.
```

The normalized strain and G0 are fixed nonzero constants. The new divisor
L=0 is distinct from W=0 and meets W!=0; for example a=42,b=0 has W=-120.
It must not be dropped.

| Branch | Substitution and inverse | Presentation before guard auxiliaries |
|---|---|---|
| Generic, L!=0 | `a=ell+4b+42`, `ell*ivell-1=0` | At most26 rational conditions in24 low coordinates;25/27 intermediate fallback |
| Zero, L=0 | `a=4b+42`; only constant determinants inverted | At most27 polynomial conditions in23 low coordinates after extra-transfer postprocessing;25/29 default-generator intermediate |

The bounds describe presentations, not dimensions or algebraic independence;
zero or redundant generators can disappear. The generic model clears all
Laurent denominators by powers of the unit ell and includes the explicit
inverse relation. The zero model has no ell inverse. Both retain W!=0 using
`satW*W-1`, with

```
generic: W=-8*ell-16*b-120,
zero:    W=-16*b-120.
```

The exporter also includes the harmless constant guards
`2*satG-1`, `544*satH-1`, `480*satChart-1`. Thus the generic full export has
up to29 variables and31 equations (30/32 if pressure elimination is
skipped), and the zero export up to29 variables and33 equations (30/34
if its pressure step is skipped).
Eliminating the three uniquely determined constant-guard variables leaves,
respectively,26/28 (or27/29) and26/30 (or27/31) variable/equation counts.
These alternative counts include the nonconstant inverse guards and should
not be confused with the physical-coordinate counts in the table.
The further23/27 zero-core postprocessing has27 guarded variables and31
equations; eliminating its three constant inverses leaves24 variables and
28 equations including W's inverse.

The earlier27-coordinate zero-branch presentation retains one terminal
affine direction starting at level8 which is absent from all stage10
conditions. Forgetting it gives26 effective coordinates before the pressure
pivot reduces that count to25.
Restore that one-dimensional fiber if comparing those two presentations;
other omitted terminal jet freedoms are separate.

The additional zero-branch pressure elimination is justified separately in
`../pressure_on_divisor_theorem.md`. It does not assert fullhighrank onL=0;
indeed that branch has at least27 homogeneous tails and rank at most768.
The later `../extra_third_on_divisor_theorem.md` proves equality everywhere:
rank768, tail675, kernel27, with zero level-six projection. It provides the
additional constant row identities used by `postprocess_extra.py`, and
explicitly makes no ambient finite-type inference on this rank-drop branch.

No X24 769-minor guard is imposed: these two reductions retain every high
matrix rank stratum in their respective L branches. Their disjoint union
covers the entire W!=0 stage-10 problem at the fixed second jet, and hence
also the originally requested nonzero-minor patch. Exact finite-level
proofs and certificates are in `../direct_transfer_theorem.md`,
`../second_transfer_theorem.md`, and the `runs/transfer_direct_n*.json`
files. No all-n statement is needed to justify stages 8,9,10.

## Outcomes and fallbacks

- Unsectioned unit ideals for **both branches** at one prime exclude this
  fixed-second-jet U slice in that characteristic. Repeating at two primes
  is a characteristic-zero **CLAIM**, not an exact-Q certificate.
- A unit ideal for only one branch leaves the other branch open. A nonunit
  ideal requires component/dimension analysis and, if appropriate, real
  lifting and stage-11 testing. Finite jets are not solution fields.
- Timeout, memory exhaustion, or a stopped pivot is not a mathematical
  decision. Save the last checkpoint and log.
- Optional `--sections 0,1,2 --seed 330033` adds random affine sections after
  the unsectioned input. Their emptiness is only a restricted calculation;
  without a genericity certificate it is not a dimension upper bound.
  Sections are in the exported coordinate embedding, including an existing
  inverse coordinate on the generic branch.

The fallback `generate.py`/`README.md` package keeps the 43-variable,
45-equation polynomial lift, degree at most 7, and performs no L-dependent
elimination. It covers both L branches in one system and may have better
degree/term behavior. Keep it as an independent lower-degree input if the
reduced models become too large. A unit ideal there directly excludes both
branches over that prime.

All conclusions concern one fixed rational second jet. Neither route proves
nonexistence at other second jets or constructs a local or toroidal field.
