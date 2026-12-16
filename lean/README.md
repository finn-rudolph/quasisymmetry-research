# The Lean project of (N)

Lean v4.36.0, Mathlib v4.36.0. Layout, conventions, modules, pitfalls, how to run Lean, and the check.

## Layout

| Path | Holds |
|---|---|
| `QS/Defs/` | definitions: fields, pairs, curves, the chart ring, ... |
| `QS/Statements/X.lean` | one statement `def X : Prop`, no proofs |
| `QS/Proofs/X.lean` | `theorem X.proof : X`, at first `:= sorry`; the lemmas of its proof |
| `QS/Lib/` | general lemmas, not about this project |
| `QS/Data/` | generated data (rows, derivations) |
| `QS/Tests/` | tests: `#eval` and `#guard` of the data, `example`s about definitions |
| `gen/` | the generators of `QS/Data/` |
| `statements/X.md` | the English text of a careful statement `QS.X` and its witnesses |
| `STATEMENTS.md` | the register: one row per file in `QS/Defs/`, `QS/Statements/`, `QS/Data/` |

`lake build` builds every file under `QS/`; a `.lean` file under `QS/` outside these directories fails the check.
Scratch files go into `scratch/` (not in git). Add a row `draft <ID>` to `STATEMENTS.md` for each new file in
`QS/Defs/`, `QS/Statements/` or `QS/Data/`. A file whose row says `frozen` is never edited.

## Conventions

- **ℝ³** is `E3 := EuclideanSpace ℝ (Fin 3)` (`QS/Defs/`), never `Fin 3 → ℝ`, whose norm is the sup norm. Mathlib's
  `crossProduct` lives on `Fin 3 → ℝ` (convert with `WithLp.ofLp`, `WithLp.toLp 2`); the cross product, curl and
  divergence on `E3` are defined once in `QS/Defs/`.
- **Concrete types only:** ℝ, ℂ, ℚ, `E3`, `MvPolynomial (Fin n) ℚ` and its localizations. Real or complex is explicit
  in every statement.
- **Calculus:** `fderiv ℝ`, `gradient`, `VectorField.lieBracket ℝ V W x = DW(x)(V x) - DV(x)(W x)` (the usual
  [V, W]), the Laplacian `Δ` (`open Laplacian`), `InnerProductSpace.HarmonicAt`.
- **Regularity:** `ContDiffOn ℝ k f U` with `IsOpen U`. `ContDiff ℝ ∞` is smooth, `ContDiff ℝ ω` real-analytic
  (`open scoped ContDiff`).
- **Curves:** a closed loop is `γ : ℝ → E3` with `Function.Periodic γ L`, `0 < L`, C¹, injective on `Set.Ico 0 L`,
  with nonvanishing derivative; an arc, the same on a compact interval.
- **Objects that exist by a theorem** (a potential ψ, a frame, Taylor coefficients of an implicit function): a
  definition never needs a proof. Quantify over the object (`∃ V ψ, IsOpen V ∧ Γ ⊆ V ∧ ...` or
  `∀ ψ, ... → ...`); which quantifier the source means is an ambiguity to flag.
- **Statements are closed:** `def X : Prop := ∀ ..., ...`, no arguments, no section `variable`s. Named `QS.X`, proof
  `QS.X.proof`; the docstring gives the source (file, section, graph id) and one line of plain reading.
- **Assumptions that stay unproved** (the hierarchy bridge, Weyl's lemma) are hypotheses of a theorem
  (`Bridge → N`), never axioms.
- **Imports:** only the Mathlib modules a file needs, never `import Mathlib`.
- **Mathlib's names change often,** and your training data knows old ones: check every name in the local source
  (`.lake/packages/mathlib/Mathlib/`) or with `#check`. The online documentation is for a newer Mathlib.

## Modules

Every file under `QS/` is a module of Lean's module system, as in Mathlib: its first line is `module`. A module
exports only declarations marked public, a definition's body only if it is exposed, and an import only if it is
public. The header of a file in `QS/Defs/`, `QS/Statements/` and `QS/Data/`:

```lean
module

public import QS.Defs.Pairs
public import Mathlib.Analysis.Calculus.VectorField

/-! An optional module docstring. -/

@[expose] public section

namespace QS
...
end QS
```

- **`QS/Defs/`, `QS/Statements/`, `QS/Data/`:** as above, every import `public`. Without `@[expose]` no other file
  can unfold a definition: `rfl`, `unfold` and `simp [X]` on it fail there, inside proofs too. A generator writes
  this header into its data file.
- **`QS/Proofs/`, `QS/Lib/`:** `public import` of the statement file and of every file that the statement of a
  public lemma needs; plain `import` for what only proofs use (tactics, lemma files). Then `public section`, with
  helpers `private theorem`; or no section and `public theorem X.proof`. A declaration without `public` cannot be
  used outside its file: `X.proof` and every lemma another file uses are public.
- **`QS/Tests/`:** `module`. A file whose data `#eval` or `#guard` evaluates is imported twice, `import X` and
  `meta import X` (evaluation at compile time needs the meta phase); `example`s need only `import X`.
- **Scratch files** start with `module` too. A file without it sees everything its imports import, a module only
  what they import publicly: a lemma found in a non-module scratch file can be unknown in `QS/`.
- **`Unknown constant`, or `fun_prop` or `simp` with "No theorems found for ...", for a Mathlib name that exists:**
  a module does not see what its imports import privately. Import the file that declares it (find it with
  `grep -rn` in `.lake/packages/mathlib/Mathlib/`). Example: `PiLp.hasFDerivAt_apply` and the `fun_prop` lemmas of
  `WithLp.ofLp` need `Mathlib.Analysis.Calculus.FDeriv.WithLp` and `Mathlib.Analysis.Calculus.ContDiff.WithLp`.

## Junk values

A statement missing a hypothesis still compiles and silently means something else:
- `x / 0 = 0`, `0⁻¹ = 0`, `Real.sqrt x = 0` for `x < 0`, `Real.log 0 = 0` and `Real.log x = Real.log |x|`;
- in ℕ, `5 - 7 = 0` and `7 / 2 = 3`;
- `fderiv`, `deriv` and `gradient` of a function not differentiable at the point are `0`;
- `‖·‖` on `Fin n → ℝ` is the sup norm; a sum `∑'` that does not converge is `0`.

## Forbidden

- **Everywhere:** a file under `QS/` that is not a module (`module` its first line); `axiom`; `set_option debug.*`;
  `#exit`; `set_option autoImplicit true`; imports from outside Mathlib and `QS`; `import Mathlib`; `set_option
  maxHeartbeats` without a comment saying why, and never `0`; editing a frozen file; `native_decide`, `decide
  +native`, `Lean.ofReduceBool`, `Lean.trustCompiler` (unless the user allows them).
- **Everywhere except `QS/Tests/`:** `implemented_by`, `extern`, `unsafe`; our own metaprograms (`run_cmd`,
  `run_tac`, `elab`, `macro`, `syntax`, `simproc`, `initialize`, elaborator attributes) and notation (`notation`,
  `infix`, `prefix`, `postfix`).
- **In `QS/Defs/`, `QS/Statements/`, `QS/Data/`:** `sorry`, `admit`, `opaque`, `partial`.
- **Local or scoped instances,** except `letI` (or `let`) inside a proof in `QS/Proofs/` or `QS/Lib/`, for a
  structure Mathlib does not provide (e.g. `letI := f.toAlgebra` for a ring hom `f`). Never give a type a second
  instance of a class it already has: build one, and let Mathlib derive the rest from it. Not `haveI`, nor `have`
  of a class: they hide the definition, so lemmas that need it get stuck. An `instance` goes only into `QS/Defs/`.
- **In `QS/Proofs/`, `QS/Lib/`:** `sorry` or `admit` anywhere but as the whole proof of a named lemma
  (`theorem foo : ... := sorry`).

## Data

- Data comes from a committed generator in `gen/`, run with `swarm/sw run`; nobody types it. Its register row gives
  the command and the sha256 of the output. Keep related inputs together. Do not split files to meet a size threshold.
- `MvPolynomial` cannot be evaluated by `#eval`. The generator writes a list of terms, the `MvPolynomial` is built
  from it, and a file in `QS/Tests/` evaluates the list at random rational points and compares with Python's values.
- **Kernel reduction on large `Nat`s** (`decide +kernel`, a checker): the kernel's caches hash a `Nat` literal by
  its low 64 bits, so many literals that agree there (multiples of a large power of 2; packed rows whose lowest
  slot is 0) make reduction quadratic: an order-47 determinant did not finish (M173, `swarm/M173/result.md`). Keep
  the low bits varied: residues mod a large odd number, a salt in the lowest slot. This holds for stored
  coefficients too, in M169's frozen `checkSum` and `CertBranch`: A1 with every coefficient times 2^64 takes 167 s
  instead of 4.7 s (`swarm/M173/REVIEW.md`; today's frozen data are clean). Lint new data for integers ≥ 2^64 or with
  large powers of 2 (`swarm/M173/review/lint64.py`), chunk, and time one real step before planning a proof.
- **Resultants from sympy:** sympy's `resultant(f, g)` has the opposite sign to Mathlib's `Polynomial.resultant`
  when `deg f < deg g` and both degrees are odd (M177 REVIEW, `swarm/M177/review/sympy_sign_survey.txt`). A generator
  computes resultants from the Sylvester determinant in Mathlib's layout, or with flint, never with sympy's `resultant`.

## Running Lean

- Always `swarm/sw lean <ID> <command>`, with `<command>` one of `lake`, `lean`, `lean-beam`, `lean/check.sh` and
  its arguments, paths relative to `lean/`. It runs in your worktree's `lean/` with your cores, a memory cap
  (`SW_MEM_GB`, from your brief) and a timeout (`SW_TIMEOUT`, default 900 s). Stopped by the cap or the timeout, it
  exits 3: unfinished, not an error in your Lean.
- Build a file: `swarm/sw lean <ID> lake build QS.Statements.X`. Look something up: `#check` in
  `scratch/<ID>.lean`, run with `swarm/sw lean <ID> lake lean scratch/<ID>.lean` (not `lake env lean`, which turns
  `autoImplicit` back on).
- One `swarm/sw lean` command at a time; no language server (`lake serve`, `lean-beam serve`). `lake build` of
  several modules compiles as many side by side as Lean has threads, each a process of 1.2-1.6 GB; `swarm/sw lean`
  sets `LEAN_NUM_THREADS` to one per 2 GB of your share (at most your cores). Raise it only if your share allows.
- If `lake build` starts compiling Mathlib itself (thousands of files), stop it and say so.
- If your imports do not fit your memory share, stop and say so.
- Memory is not a design constraint. Small changes that lower a check's memory are welcome; never make a proof
  significantly longer or more complicated only to fit your share. If a check needs more, say so in your status line
  (`MEMORY: <which check, how much>`).

## The check

`swarm/sw lean <ID> lean/check.sh` checks the files on disk and exits 0 (pass), 1 (fail) or 3 (unfinished).
1. **Hashes:** every frozen file has the sha256 of its row; every file in `QS/Defs/`, `QS/Statements/`, `QS/Data/`
   has a row.
2. **Forbidden constructs:** a search of every file under `QS/` for the list above.
3. **Build:** `lake build` of everything (it never compiles Mathlib); a `sorry` in `QS/Defs/`, `QS/Statements/` or
   `QS/Data/` fails.
4. **Axioms** of every declaration outside `QS/Tests/`: only `propext`, `Quot.sound`, `Classical.choice`, and
   `sorryAx` in `QS/Proofs/` and `QS/Lib/`. The status table: for each `X.proof`, proved, or the named `sorry`
   lemmas it still depends on.
5. **Comparator** (`--comparator`, with `--paranoid` for the final check): `lake comparator` checks in a sandbox
   that the proof of the top theorem in `comparator.json` proves exactly its frozen statement, with the three
   standard axioms; `--paranoid` replays it through Lean's independent kernels.

`lean/check.sh blind <files> -o <dir>` writes the blind packet for a careful review: the files and every project
file they import, comments removed, with `FILES.txt`. `<files>` are relative to `lean/`, `<dir>` to the checkout's
root. `lean/check.sh selftest` runs the check's planted errors (`check_tests/`).
