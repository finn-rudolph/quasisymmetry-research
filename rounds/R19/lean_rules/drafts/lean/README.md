# The Lean project of (N)

The formal statements, and later the proofs, of (N) and of the results its proof is assembled from. The rules for
the agents who work here are in `rules/lean/`. This file is the one home of the project's layout, conventions and
forbidden constructs, of how to run Lean, and of the check.

## Lean in a few lines

- Lean is a programming language whose type checker also checks proofs. A file declares named objects: `def` (a
  definition), `theorem` (a statement with its proof), `structure`, `instance` (see Conventions).
- A statement is a term of type `Prop` (a proposition). Here every statement is a definition `def X : Prop := ...`,
  with no proof attached; its proof is a separate `theorem X.proof : X := ...`.
- `sorry` stands in for a missing proof. Lean accepts it with the warning "declaration uses 'sorry'", and
  `#print axioms T` lists `sorryAx` for every theorem `T` that depends on a `sorry`, however indirectly.
- An `axiom` adds an unproved assumption to the logic; a false one proves everything. Forbidden here.
- Elaboration turns the source into terms; the kernel, a small trusted program, rechecks every term. A proof the
  kernel accepts is correct. What remains to trust: Lean, Mathlib, and that our statements say what we mean.
- Mathlib is the community library. `import Mathlib.X.Y` loads one compiled module (an `.olean` file); `import
  Mathlib` loads all of it (6.6 GB of memory).
- `lake` is the build tool: `lake build <module>` compiles a file and everything it imports.
- A tactic is a command inside `by ...` that builds a proof step by step (`simp`, `ring`, `linarith`, ...).

## Versions and layout

Lean v4.36.0 and Mathlib v4.36.0, pinned in `lakefile.toml`, `lake-manifest.json` and `lean-toolchain`. No update
during a round; an update is the orchestrator's, between rounds, with the user's go, and is followed by a full check.
`.lake/` (Mathlib's and our compiled files) is not in git.

| Path | Holds | Who writes it |
|---|---|---|
| `QS/Defs/` | definitions: fields, pairs, curves, the chart ring, ... | statement lanes |
| `QS/Statements/X.lean` | one statement `def X : Prop`, no proofs | statement lanes |
| `QS/Proofs/X.lean` | `theorem X.proof : X`, at first `:= sorry`; lemmas for it | statement lanes (the `sorry`), proof lanes |
| `QS/Lib/` | general lemmas, not about this project (Mathlib-like) | proof lanes |
| `QS/Data/` | generated data (rows, derivations) | generators in `gen/` |
| `QS/Tests/` | `#eval` tests of the data | generators, statement lanes |
| `STATEMENTS.md` | the register (below) | the orchestrator |
| `check.sh`, `comparator.json` | the check (below) | the orchestrator |

The library builds every file under `QS/` (a submodule glob in the lakefile), so `lake build` checks all of them and
nobody keeps a list of imports. Scratch files go into `scratch/` (not in git).

## Conventions

- **ℝ³** is `EuclideanSpace ℝ (Fin 3)`, named `E3` in `QS/Defs/`; never `Fin 3 → ℝ` for points and vectors, whose
  norm is the sup norm and which has no inner product. Mathlib's `crossProduct` lives on `Fin 3 → ℝ`, a different
  type in this Mathlib (`EuclideanSpace` wraps it; `WithLp.ofLp` and `WithLp.toLp 2` convert): the cross product on
  `E3` is defined once in `QS/Defs/`.
- **Concrete types only:** ℝ, ℂ, ℚ, `E3`, `MvPolynomial (Fin n) ℚ` and its localizations. No generality the proof
  does not need. Real or complex is explicit in every statement's types.
- **Calculus.** Derivatives through `fderiv ℝ` (the derivative as a linear map). From Mathlib: `gradient`,
  `VectorField.lieBracket ℝ V W x = DW(x)(V x) - DV(x)(W x)` (the usual [V, W]), the Laplacian `Δ`, `HarmonicAt`.
  Curl and divergence are not in Mathlib: defined once in `QS/Defs/`, through `fderiv`.
- **Regularity:** `ContDiffOn ℝ k f U` with `IsOpen U` (`k` a numeral; `ContDiff ℝ ω` means real-analytic here).
- **Curves.** A closed loop is a map `γ : ℝ → E3` with `Function.Periodic γ L`, `0 < L`, of class C¹, injective on
  `Set.Ico 0 L`, with nonvanishing derivative; an arc, the same on a compact interval. Mathlib has no manifold
  structure on the circle `AddCircle`, so curves are not maps from it.
- **Objects that exist by a theorem** (a potential ψ with dψ = ..., a frame, the Taylor coefficients of a function
  given by an implicit-function argument): a definition never needs a proof. Quantify over the object instead
  (`∃ V ψ, IsOpen V ∧ Γ ⊆ V ∧ ...` or `∀ ψ, ... → ...`); which quantifier the source means is an ambiguity to flag.
- **Statements are closed:** `def X : Prop := ∀ ..., ...`, with no arguments and no section `variable`s.
- **Assumptions that stay unproved** (the hierarchy bridge, for one) are hypotheses of a theorem (`Bridge → N`),
  never axioms. So the top theorem shows its own trust base.
- **Names:** `QS.X` in `QS/Statements/X.lean`, its proof `QS.X.proof`; `X` from the blueprint or the brief. Each
  statement's docstring (`/-- ... -/`) gives its source (file, section, graph id) and one line of plain reading.
- **Imports:** only the Mathlib modules a file needs (`import Mathlib.Analysis.InnerProductSpace.PiL2`), never
  `import Mathlib` in a committed file. `lake shake` lists unused imports.
- **Mathlib's names change often,** and your training data knows old ones. Check every name in the local source
  (`.lake/packages/mathlib/Mathlib/`, with grep) or with `#check`; the online documentation is for a newer Mathlib.
- The lakefile turns `autoImplicit` off: with it on, a misspelled name in a statement silently becomes a variable
  quantified over everything.

## Junk values

Lean gives every function a value everywhere, so a statement missing a hypothesis still compiles and silently means
something else:
- `x / 0 = 0`, `0⁻¹ = 0`, `Real.sqrt x = 0` for `x < 0`, `Real.log 0 = 0` and `Real.log x = Real.log |x|`;
- in ℕ, `5 - 7 = 0` and `7 / 2 = 3`;
- `fderiv`, `deriv` and `gradient` of a function not differentiable at the point are `0`;
- `‖·‖` on `Fin n → ℝ` is the sup norm; a sum `∑'` that does not converge is `0`.

Every such term in a statement needs a hypothesis that excludes the junk case, or a note why the junk value is
harmless.

## Forbidden

- **Everywhere:**
  - `axiom`; `set_option debug.*`; `#exit` (the rest of the file goes unchecked); `set_option autoImplicit true`;
  - imports from outside Mathlib and `QS`;
  - `set_option maxHeartbeats` (Lean's work limit per declaration) without a comment saying why; `maxHeartbeats 0`;
  - any edit of a frozen file;
  - unless the user allows it (pilot P1): `native_decide`, `decide +native`, `Lean.ofReduceBool`,
    `Lean.trustCompiler`, which trust compiled code instead of the kernel.
- **Everywhere except `QS/Tests/`:** `implemented_by`, `extern`, `unsafe`; metaprograms (`run_cmd`, `run_tac`,
  `elab`, `macro`, `syntax`) and `notation` of our own.
- **In `QS/Defs/`, `QS/Statements/`, `QS/Data/`:** `sorry`, `admit`, `opaque`, `partial`; local or scoped
  instances. An `instance` (it fixes what `+`, `≤` or `‖·‖` mean on a type) goes only into `QS/Defs/` and is
  reviewed like a definition.
- **In `QS/Proofs/`, `QS/Lib/`:** a `sorry` anywhere but as the whole proof of a named lemma.

## Data

- Data comes from a committed generator in `gen/`, run with `swarm/sw run`; nobody types it. Its register row gives
  the command and the sha256 of the output. Files stay under 2 MB (`rules/COMMON.md`).
- `MvPolynomial` cannot be evaluated by `#eval` (it is not computable). So the generator writes a list of terms, the
  `MvPolynomial` is built from that list in Lean, and a file in `QS/Tests/` evaluates the list at random rational
  points with `#eval` and compares with Python's values.
- Whether Lean can check identities of 10⁴ terms is pilot P1's question. Until it has answered, data enters only
  statements that need it.

## Running Lean on the workstation

- Always through `swarm/sw lean <ID> <command>`: your memory share (`SW_MEM_GB`, from your brief), your cores, a
  timeout (`SW_TIMEOUT`), the toolchain on the path, in your worktree's `lean/`. A Lean process outside it, killed
  for memory, can stop every agent's session (`rules/COMMON.md`).
- A fresh worktree first gets Mathlib's compiled files, with the command in `swarm/ORCH/HOWTO.md`, Lean (a local
  copy, about a minute). If `lake build` ever starts compiling Mathlib itself (thousands of files), stop it and say
  so: that takes hours and more memory than the workstation has.
- Check a file: `swarm/sw lean <ID> lake build QS.Statements.X`; errors print as `file:line:col: error: ...`. To
  look something up, write `#check name` or `#print name` into `scratch/<ID>.lean` and run `swarm/sw lean <ID> lake
  env lean scratch/<ID>.lean`.
- One Lean process at a time. No language server (`lake serve`) and no `lean-beam serve`: they hold the imports in
  memory for hours.
- The memory measured for the usual imports is in `swarm/ORCH/HOWTO.md`, Lean. If your imports do not fit your
  share, stop and say so: the work moves to the cluster. A build stopped by the cap or the timeout is unfinished, not
  an error in your Lean.

## Running Lean on the cluster

- A cluster lane runs whole inside one job on `mit_normal`: 12 h, never preempted. The job gives it a checkout on
  its own branch `lean/<ID>`, with the toolchain and Mathlib's files, and pushes the branch to GitHub every 15
  minutes and at the end. So the lane needs neither the workstation nor a Duo session.
- The job is your cap: run `lake` directly, without `swarm/sw`. `import Mathlib` fits in a scratch file. `lean-beam`
  shows the goals at a position and tries a tactic without recompiling the file (`lean-beam --help`); use it here.
- Commit with git on your branch; the job pushes. Read your inbox with `git fetch origin swarm && git show
  origin/swarm:swarm/<ID>/INBOX.md`.
- Lean prints absolute paths, which contain the cluster user name: never copy one into a committed file
  (`rules/COMMON.md`, Git); write paths relative to `lean/`. The job refuses to push a commit that contains one.
- No cluster requests and no `sbatch` from inside the job; delete nothing outside your checkout.
- Your time limit is in your brief; the job ends at 12 h regardless.

## The register `STATEMENTS.md`

One row per file in `QS/Defs/`, `QS/Statements/` and `QS/Data/`:
`| file | declarations | source | review | state | sha256 |`
- **source:** the natural-language source (file, section, graph id); for data, the generator and its command.
- **review:** `careful (N)` for (N) and every definition it uses; `careful (the user, <date>)` for a statement the
  user has marked; `light` for everything else.
- **state:** `planned`, `draft <lane>`, `review <referee>`, `frozen <date>, <review file>`.
- Only the orchestrator edits the register. Lanes propose rows in their `result.md`.
- **Frozen** means reviewed and never edited again. A deliberate change: the orchestrator sets the row back to
  `draft`, with the user's go for a careful one, and every file that imports it goes back to review as well.

## The check `check.sh`

One script, run on any checkout (a lane's worktree, the cluster checkout, a merge candidate); on the workstation
through `swarm/sw lean`. It prints a report and exits 0 (pass), 1 (fail) or 3 (unfinished: killed or timed out).
1. **Hashes.** Every frozen file has the sha256 of its row. A mismatch fails and names the files that import the
   changed one, directly or not. Files in `QS/Defs/`, `QS/Statements/`, `QS/Data/` without a row are listed.
2. **Forbidden constructs.** A search of every committed `.lean` file, comments excluded, for the list above, by
   directory; a hit fails with file and line. This is a first filter; steps 4 and 5 are the real checks.
3. **Build.** `lake build`; then the tests in `QS/Tests/`. Any error fails. It lists the declarations that use
   `sorry`; one in `QS/Defs/`, `QS/Statements/` or `QS/Data/` fails.
4. **Axioms.** A generated file runs `#print axioms` on every declaration in `QS/Defs/` and `QS/Statements/` and on
   every `X.proof`. Allowed: `propext`, `Quot.sound`, `Classical.choice` (Lean's standard axioms), and `sorryAx` in
   proofs only; anything else fails. Output, the status table: for each frozen statement, proved (standard axioms
   only), or the named `sorry` lemmas its proof still depends on.
5. **Comparator** (with `--comparator`, at milestones). `lake comparator` reads `comparator.json`: a challenge
   module that states the top theorem with `sorry` (for now (N), or the composition with its assumptions as
   hypotheses), a solution module that proves it, and the three permitted axioms. In a sandbox (`bwrap`, which runs
   on the workstation) it rebuilds the project, checks that the statement and every definition it uses are
   unchanged, and replays the proof through the kernel. `--paranoid` adds the independent kernels shipped with Lean.
   Heavy: on the cluster if the workstation cannot hold it.
6. **Blind packet** (`check.sh blind <files> -o <dir>`): copies the files and every project file they import,
   comments removed, for a careful review.

The final check of (N) is the comparator with `--paranoid`. Once nothing in the project is left unproved, `lake check
--paranoid` replays the whole project through every kernel; it fails on any `sorry` anywhere.
