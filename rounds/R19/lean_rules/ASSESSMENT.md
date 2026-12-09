# Lean rules for (N): assessment and suggestions

Lean rule writer, 8 Dec 2026. I read `PROMPT.md`, `rounds/R19/strategy/strategy.tex`, `rules/COMMON.md`, `LANE.md`,
`REFEREE.md`, `statements/N_proof_nodes.md`, HOWTO "Lean", and the pinned toolchain (Lean and Mathlib v4.36.0 in
`~/Code/lean/mathlib_base`). I checked the toolchain by reading its sources and `lake --help`; I ran no import of
Mathlib. The web sources are listed at the end.

## 1. Verdict

- **The four roles are the right split.** Every large formalization since PFR has used it, and so have the AI-driven
  ones of 2026. Claude's FLT (August 2026) kept statements and proofs in separate files. Its agents worked from a DAG
  of statements, each with a natural-language description. At the end a tool compared the final statement with a
  trusted one by machine.
- **What the proposal misses is the point that makes the process light.** Lean checks proofs and checks how
  statements fit together. It never checks what a statement means. Apart from Lean's kernel and Mathlib, trust
  therefore sits in four places:
  1. the statement of (N), and every definition it unfolds to;
  2. every statement that is still a `sorry` or an assumption at the end (the hierarchy bridge (R1), Q ≡ 0,
     regularity, and (T\*\_4) until it is proved);
  3. the data files that enter 1 or 2 (the rows);
  4. native code, if it is allowed.

  An intermediate statement that is eventually proved is not in the trust base. If it is misformalized, either it
  cannot be proved or the proof of (N) does not fit together, and Lean reports both. So spend the statement referee
  on these four places, and check the rest lightly.
- **The proof referee can mostly be a script:** build, list the axioms, compare the statements. Only the gap notes
  need a short read. That gives three rule files and a script, not four agent roles for every node.
- **(N) is a non-existence theorem, and that is its main risk.** If "pair" or "elliptic" is defined too strongly,
  (N) holds because nothing satisfies the hypotheses. The cheapest strong test is a witness (§3).

## 2. Likely misconceptions about Lean

1. **A statement that compiles is only well typed.** It can still be false, vacuous, or trivially true. One 2026
   benchmark (arXiv 2606.31002) found gaps of up to 30 percentage points between statements that compiled and
   statements that were faithful. For the newest models (Opus 5.5, GPT-6 Astra), most of the remaining rejections
   came from the judge, not from real translation errors. Errors are rare but not absent, and they are not where a
   compiler looks.
2. **Lean gives every function a value everywhere ("junk values").** `x/0 = 0`, `Real.sqrt (-1) = 0`,
   `Real.log 0 = 0`, the `fderiv` of a non-differentiable function is `0`, `5 - 7 = 0` in ℕ, and `‖·‖` on
   `Fin 3 → ℝ` is the sup norm. A statement that lacks a differentiability or nonvanishing hypothesis still
   type-checks; it just silently means something else.
3. **A definition cannot hide a theorem.** "Let ψ be the function with dψ = (B×u)·dx" needs a proof that this form
   is exact. In a round without proofs that becomes a `sorry` inside a definition, which spoils every use of it. So
   write definitions as predicates, and quantify over the object:
   `∃ V ψ, IsOpen V ∧ Γ ⊆ V ∧ ∀ x ∈ V, gradient ψ x = B x × u x`. The same applies to (R1). Its objects are:
   - the Bishop frame;
   - the coefficients K, Q, g;
   - the constants h_F, …, which are Taylor coefficients of h and w, functions that exist only by (F2).
4. **`axiom` is dangerous.** A false axiom proves `False`, and then every theorem. Never use `axiom`. Instead:
   - put an assumption in the theorem itself (`Bridge → TStar4 → QZero → Reg → N`), so that the theorem shows its
     own trust base; or
   - write `theorem … := sorry`, which `#print axioms` lists as `sorryAx`.
5. **Statements are checked against each other only when the glue proof exists.** In R19 (no proofs), nothing
   checks that what the bridge outputs is what (T\*\_4) takes as input. Expect to revise R19's statements once
   proofs start, and make that cheap (§4).
6. **Size is no longer the bottleneck.** M153 and S4 estimated 65–156k lines and 3–16 person-years, but those are
   human rates. Claude's FLT was 13M lines in 11 days with dozens of agents. Math Inc.'s Gauss did the sphere
   packing in dimension 24 (about 120k lines) in about two weeks. In June 2026 Tao reported that AI tools finish
   almost every formalization task he sets within hours, and that his time now goes into scoping. The bottlenecks
   here are:
   - faithful definitions (agents are weakest there; arXiv 2606.13925);
   - coordination (FLT's first attempts stalled until it had the DAG of statements);
   - the library Mathlib lacks (frames and tube coordinates, places and Puiseux series, computable polynomials);
   - this workstation's memory.

## 3. The roles

### Statement writer: agree, and add the following

- **One natural-language source per statement, chosen before the lane starts.** The repository has three versions
  of (N):

  | Source | Fields | Hessian definite | Needs |
  |---|---|---|---|
  | `statements/N_proof_nodes.md` §1, graph [2f15dd88] | C² | at every point | |
  | `statements/KNOWN_THEOREMS.md` §3, M156 Corollary 3 | C¹ | at one point | Weyl's lemma |
  | M156 Corollary 2 | B in C⁶, u in C¹ | at one point | no Weyl |

  The user picks. I suggest the C⁶ one-point form as the target: it needs no Weyl and has the stronger conclusion.
  The C² form can follow as a corollary. The same choice exists twice more:
  - (R1) says "real-analytic", while M156 uses C⁶;
  - the (T\*) of `statements/N_proof_nodes.md` uses eight rows, and its l. 184 is stale; S4 proposes the four-row
    (T\*\_4).
- **The definitions come first, written by one lane, with one owner.** The most likely failure of R19 is parallel
  writers each defining `curl`, "pair" or "chart ring" in their own way. Statement files import `Defs/` and never
  redefine anything.
- **Conventions are fixed once,** in the Lean project's README, their one home:
  - **ℝ³:** `EuclideanSpace ℝ (Fin 3)`. In this Mathlib `WithLp` is a structure, so it is not definitionally equal to
    `Fin 3 → ℝ`, where `crossProduct` lives; the conversion is written out.
  - **Calculus:** curl and div are defined once, through `fderiv`. Mathlib has neither. It does have
    `VectorField.lieBracket`, `HarmonicAt` and `crossProduct`.
  - **Regularity:** `ContDiffOn ℝ 6 B N` together with `IsOpen N`.
  - **Closed loop:** an injective C¹ immersion of `AddCircle`.
  - **Constants:** each statement says whether they are real or complex.
  - **Types:** concrete ones only (ℝ³, ℂ¹⁴, and the chart ring as a localization of `MvPolynomial (Fin 21) ℚ` at
    t, c, d), with no generality the proof does not need.
- **The writer delivers a list of flagged ambiguities.** Each item gives the reading chosen and who decides: the user
  if it changes the theorem, the writer if it is harmless. Examples in (N):
  - **"∃ψ on N" against "∃ψ on some tube V ⊆ N".** On N the form need not be exact. Then "elliptic" could be false
    for every pair, and (N) would hold only vacuously. On a tube the form is exact, and that is the intended meaning.
  - **"Definite"** at every point or at one point.
  - **"Embedded C¹"** read as an injective immersion.
- **Witnesses that test the definitions.** For each statement in the trust base, state that its hypotheses can be
  met. Prove it as well, if the proof is small, in R19 already. For (N):
  - **W1:** take B = ∇φ = (−y, x, 0)/(x² + y²) (φ the azimuth) and u = (−y, x, 0). This is a pair along every
    horizontal circle around the z-axis, with ψ ≡ 0. So "pair along a closed loop" can be met, and this pair is not
    elliptic.
  - **W2:** the sub-predicate "the Hessian of ψ is definite on the normal planes of Γ" holds for ψ = x² + y² along
    the z-axis.
  - **W3:** an elliptic pair along an arc, from helical vacuum fields. It uses Bessel functions, so it is not
    elementary: state it, and prove it later or never.

  W1 and W2 take a few dozen lines of calculus each. They are the only machine check that the definitions of (N)
  mean anything. I recommend that the user allow these proofs in R19.
- **Data in statements** (the rows R_0..R_3 and the derivation D):
  - A committed script generates them from the project's files; nobody types them in. The sha256 of the output is
    recorded.
  - `MvPolynomial` is noncomputable in Mathlib. So the script also writes a computable list form, and an `#eval` test
    compares it with Python at random rational points.
  - Whether terms of 10⁴ monomials elaborate at all is pilot P1's question. Run P1 before the lane for the core
    statement, or together with it.
- **Leave out what needs a library first.** Stating (P3.1) needs "a smooth projective model with its saturated
  foliation"; other nodes need Puiseux series and the places of a function field. Each of these is a library project
  on its own, and S4 wants the surface nodes restated anyway. R19 should state:
  - (N);
  - the interface of the top layer: (R1), Q ≡ 0, and (T\*\_4) in ideal form;
  - the composition theorem (§4, item 5);
  - the nodes whose definitions Mathlib already has.

### Statement referee: the back-translation idea

Back-translation is sensible here, and cheap: a statement is 5 to 30 lines plus the definitions it uses. It is also
the standard check in the literature (round-trip translation). In arXiv 2606.31002, two LLM judges together agreed
with the human majority 91.5% of the time. I would adjust it in three ways.

- **Make the referee unfold the Lean, not read it as mathematics.** Read naively, back-translation misses Lean's
  semantics, so run it in three phases:
  1. **Blind.** The referee gets the Lean files with the comments stripped. It writes the statement in natural
     language, with every project definition unfolded down to Mathlib notions. It marks every place where a junk
     value can enter (§2, item 2) and says whether the hypotheses can be met.
  2. **Compare.** The referee compares its text with the source and with the writer's list of ambiguities. Every
     difference is either an error or an ambiguity nobody flagged.
  3. **Mechanical checks:**
     - the project builds;
     - there is no `axiom` and no `sorry` inside a definition;
     - no `local instance`, `notation` or `open … in` changes how a statement reads;
     - the witnesses are stated;
     - the `#eval` tests pass.
- **Use the other model family.** A Codex referee checks a Claude writer, or the reverse. This is COMMON's "second
  engine", applied to statements. An independent lane, which knows nothing of the project, is a natural setup for
  the blind phase.
- **Review in two tiers:**
  - **Tier A, the trust base:** (N), its definitions, every assumption that may stay, and the data. Run the full
  protocol with a cross-model referee. In addition, **the user reads (N) and its definitions**, about a page of Lean.
  The Lean FRO's point is that the formal statement is the trust anchor, and that reading it stays a human job.
  - **Tier B, intermediate nodes that will be proved:** one referee pass covering phases 2 and 3 only, with several
    statements per pass.

### Proof writer: agree, and add the following

- **Lean enforces the frozen statement, so nobody has to rely on honesty.**
  - `Statements/X.lean` holds `def X : Prop := …`, and `Proofs/X.lean` holds `theorem x : X := …`.
  - Lean 4.36 ships `lake comparator`. It checks that the statement matches, that only permitted axioms are used, and
    that the kernel accepts the proof when it replays it, all inside a `bwrap` sandbox. `bwrap` is installed here,
    but I have not tested it. `--paranoid` adds further kernels (nanoda, lean4lean and others).
  - `lake check` fails on any non-standard axiom, so it is the final check, not a running one.
- **Forbidden without the user:**
  - `axiom`, `decide +native` and `native_decide`, `implemented_by`, `extern`, `debug.skipKernelTC`;
  - edits under `Defs/` or `Statements/`;
  - raising `maxHeartbeats`, except with a note.
- **"Do not shut down your brain", made concrete:**
  1. Before writing Lean, write the node's proof at blueprint level, with every step a lemma statement, and note the
     gaps there.
  2. Time-box: a step that has resisted about 30 minutes of fighting Lean becomes a named `sorry` lemma with an exact
     statement and a note. Then move on.
  3. Keep **GAP** separate from **DEBT**.
     - A GAP means the natural-language proof is wrong or incomplete. Report it at once, marked URGENT if it touches
       the trust base.
     - A DEBT is true but tedious, a matter of Lean technique.
  4. If a hypothesis is too strong or a conclusion too weak, propose a new statement; never edit the frozen one. A
     restatement that is easier to prove from is fine, if it is proved equivalent.
  5. Search Mathlib first: `exact?`, `apply?`, grep in the local Mathlib source; tactics such as `grind`, `fun_prop`,
     `positivity` and `linear_combination`.
- **Keep proofs short, for a practical reason too.** Compile time and memory are this workstation's limit. FLT's
  proofs were long, and Gauss's code was hard to read.

### Proof referee: a script plus a short read

1. `lake build`.
2. `#print axioms` for every frozen statement. Expected: the three standard axioms, plus `sorryAx` exactly where the
   DAG puts it.
3. `lake comparator` at milestones.
4. A 15-minute read of the GAP and DEBT notes and of any new named `sorry`.

A GAP that changes the mathematics goes through `rules/REFEREE.md` as usual, because it touches the graph.

## 4. Left unspecified (Lean-specific)

1. **Where the project lives.** One Lean project in the repository, not one per lane:
   - a directory such as `lean/`, with the lakefile pinned to Mathlib v4.36.0 and `.lake/` ignored;
   - no Mathlib update in the middle of a round;
   - the layout `Defs/`, `Statements/`, `Proofs/`, `Lib/`, `Tests/`.
2. **How Lean runs.** `swarm/sw run` starts only Python.
   - Lean needs the same memory cap and core pinning (a `sw lean` command, perhaps) before the first lane starts. By
     COMMON, a Lean process killed outside it can stop every agent's session.
   - `import Mathlib` peaked at 6.6 GB. The imports `Defs` needs (`InnerProductSpace.PiL2`, `FDeriv`, `ContDiff`,
     `MvPolynomial`, `Derivation`, `Ideal`) are unmeasured.
   - Lean memory-maps its `.olean` files, so several Lean processes probably share most of that memory. Measure the
     proportional set size (PSS), not the resident set size (RSS).
   - `lake shake` and `#min_imports` cut the imports.
   - With about 2 GB free now, R19 fits one Lean lane at a time. The proof phase may need the cluster or a bigger
     machine.
3. **Freezing and re-review.** Record the sha256 of every reviewed file in `Defs/` and `Statements/`, in one list
   that a script checks. A change reopens the review of every file that imports the changed one.
4. **Status bookkeeping, in one home.**
   - The blueprint (S4-1) is the map, with `\lean{}` names.
   - The status (stated, reviewed, proved, depends on a `sorry`) is computed by a script from `#print axioms`, never
     written by hand.
   - Graph facts get their Lean name.
5. **The composition as a statement.** State `Bridge ∧ TStar4 ∧ QZero ∧ Reg → N` in R19: it is S4's milestone M1.
   It makes the DAG explicit, and type-checking it catches the grossest interface mismatches without any proof.
6. **Decisions the statement layer must take,** because the bridge (real arcs) and (T\*\_4) (complex constants) must
   meet:
   - real or complex;
   - constants as variables, or as a fixed point;
   - (T\*\_4) in ideal form or in the form about analytic solutions.
7. **What "no proofs yet" allows.** I suggest: the witnesses, the `#eval` tests, and the proof fields of instances;
   no proofs of nodes.
8. **Tools for agents.** Lean 4.36 ships `lean-beam-mcp`, an experimental MCP server for Claude and Codex clients.
   It shows the goals at a position and runs a tactic snippet without recompiling the file. I have not tested it
   here. For proof lanes it saves compile cycles, but it keeps the imports in memory.

## 5. What will likely go wrong (most likely first)

1. **Definitions diverge across parallel lanes.** Remedy: `Defs` first, written by one lane alone.
2. **A vacuous or junk definition in (N) passes review.** Remedy: the witnesses, the blind phase, and the user's own
   reading.
3. **`lake build` is killed for memory.** Remedy: `sw lean`, and measure the memory before the launch.
4. **Agents fight Lean in loops, or make a statement provable by weakening it.** Remedy: the time-box rule, frozen
   files and `lake comparator`.
5. **R19's statements do not compose.** Remedy: state the composition now, and budget a revision round when proofs
   start.
6. **Large polynomial data stalls elaboration.** Remedy: run P1 first.
7. **Bureaucracy.** About 50 nodes times 4 roles would be about 200 agent runs. Remedy: the two tiers, and the proof
   referee as a script.
8. **Statements are faithful but awkward to prove from** (ψ as an existential, curves as sets). Remedy: allow proof
   lanes to add restatements that they prove equivalent.

## 6. Suggested order for R19

0. **Orchestrator:**
   - set up the Lean project in the repository and `sw lean`;
   - measure the memory of the `Defs` imports;
   - write the conventions;
   - have the user pick the version of (N).
1. **One lane:** `Defs`, (N), the witnesses W1 and W2, and the composition statement. Tier-A review with a referee
   from the other model family; the user reads (N).
2. **Then, in parallel:**
   - the assumptions that may stay, (R1) and Q ≡ 0, at tier A. (R1) is the hardest tier-A statement (§2, item 3)
     and deserves its own lane;
   - (T\*\_4) in ideal form, with the rows as data, after P1;
   - the nodes as the blueprint lists them, at tier B.
3. **Later rounds:** proof lanes take nodes from the DAG, each closing one `sorry`; a script checks them.

**Rule files:**
- `STATEMENT_LANE.md`;
- `STATEMENT_REFEREE.md`, with the two tiers inside it;
- `PROOF_LANE.md`;
- `PROOF_REFEREE.md`, shrunk to the check script and about ten lines.

The conventions and the forbidden list live in the Lean project's README, their one home, and all three files point
there.

## Sources

- Anthropic, "Formalizing Fermat's Last Theorem" (Aug 2026): https://www.anthropic.com/research/formalizing-fermats-last-theorem
- L. de Moura, "Lean: How AI and Proof Automation Are Changing Mathematics", AITPM, Apr 2026: https://leodemoura.github.io/static/aitpm2026/
- Lean reference, "Validating Proofs": https://lean-lang.org/doc/reference/4.29.0/ValidatingProofs/
- comparator (merged into Lake as `lake comparator` in v4.35.0): https://raw.githubusercontent.com/leanprover/comparator/master/README.md
- "Beyond Compilation: Evaluating Faithful Natural-Language-to-Lean Statement Formalization", arXiv 2606.31002: https://arxiv.org/abs/2606.31002
- Ilin, Nugent, "Sorries Are Not the Hard Part", arXiv 2606.13925: https://arxiv.org/abs/2606.13925
- Sphere packing and Gauss: https://www.scientificamerican.com/article/what-happens-when-ai-starts-checking-mathematicians-work ; https://arxiv.org/pdf/2604.23468
- Tao, June 2026 (secondary report): https://eu.36kr.com/en/p/3864221936391430
- Round-trip checking: https://cs.stanford.edu/~daneshva/publications/roundtrip.pdf
- LeanArchitect (blueprint generated from Lean): https://arxiv.org/abs/2601.22554
