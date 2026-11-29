Last updated 2026-11-29 by the orchestrator: the final message of a read-only Opus agent, copied verbatim

# Where each lesson should live: proposal

The user's question (29 Nov): `knowledge/LESSONS.md` is hardly read when a decision is made. Where should each lesson
live so that it changes the decision it is about? The agent read both lessons files, every candidate home
(`qslib/README.md`, all of `rules/` including `close/`, `swarm/ORCH/HOWTO.md`, the graph README, `statements/` with
its dictionaries), the graph index and about 40 facts by id, `rounds/R13/STRATEGY.md`, M120's brief, and the old
knowledge base at 1c3e235. Where one old line bundles unrelated lessons, its row splits them. Nothing was changed.

**In short:** 60 rows.
- About 16 are dropped because their home already says them.
- About 16 go to tool docs: the qslib README, HOWTO, and the checkpoint driver's header.
- 14 go to the rules, which only the user edits.
- About 14 go to the notes of graph facts.
- 2 go to statement dictionaries.

## Tools

| # | Lesson | Home | Proposed wording | Why there |
|---|---|---|---|---|
| 1 | **msolve past the linter** | `qslib/README.md`, "msolve format pitfalls", first paragraph | "The linter checks syntax only. A generator bug that writes valid syntax passes it (a truncated file; a missing comma before a negative term is only a warning), so compare some written polynomials with the generator's. Do not use `-q 1`: it refuses inhomogeneous input and crashed on a homogeneous one." | Everyone who writes msolve input reads this section, and COMMON sends them there. Master's remaining misreadings, `-S` and `-P 1` are already in it. |
| 2 | **Pair cap; a run that looks stuck** | README, "Reading the answer", the `-m` bullet; HOWTO, Cluster step 6 | README: "`-m 300` removes stalls on dense cores but cost time at plane size (IIA10W: 23 h with it, 6.4 h without): measure it at plane size." HOWTO: "msolve's log is block-buffered even under `stdbuf -oL`. Judge a run that looks stuck by its CPU time (`sstat`), not by its log." | The cap is chosen when the command is written. "Stuck" is judged by the orchestrator before a cancel. |
| 3 | **Faster builds and traces** | Master part merged into row 9; Groebner.jl part: drop | — | "Master is 3-6x faster, a constant that moves no wall" belongs with Structure first. Traces were measured once, gave no gain, and nobody proposes them. |
| 4 | **Spin-wait on direct calls** | README, the "Environment" paragraph of the msolve pitfalls | "A plain shell sets neither `OMP_NUM_THREADS` nor `OMP_WAIT_POLICY=PASSIVE`. Call msolve through `run_msolve` or a driver: a direct call at 16 threads on AMD nodes ran 12-22x slower." | That paragraph explains the first variable. The second is explained only for qslib's own calls. |
| 5 | **Checkpoint sizing and quirks** | `rules/CLUSTER.md`, Submitting, checkpoint bullet; header of `swarm/M84/cluster/msolve_ckpt.sbatch` | CLUSTER: "Request 2.4-2.7x msolve's expected peak memory: Slurm counts the image writes (msolve 129 GB, job peak 343 GB)." Header: "`dmtcp_command --interval` does not change a running job's interval. After you copy a run directory, a read from another node can bump the copies' mtimes, and a restore needs an image newer than `cpu.sig`: reset the mtimes with `touch -r` and check `image -nt cpu.sig`." | The memory request is set at submission from CLUSTER.md. The header is the driver's usage text. Restoring only on the same CPU type, and room for two images, are already in both. |
| 6 | **Singular and environment traps** | The Singular, `ulimit` and JAX parts: nowhere. "Report CPU time": `rules/COMMON.md`, Running code | "The workstation can suspend, so wall-clock times jump: report CPU time." | The README already covers `x^2/3`, shadowed ring variables, `ulimit -v` and `MALLOC_ARENA_MAX`. "Fails at N GB under ulimit -v" concerns only runs before 23 Nov. |
| 7 | **Shared library, shared bugs; fault injection** | README, Policy bullet 4; COMMON, pitfalls | README: "A decisive check keeps one leg off qslib's msolve writer and parser and off its Singular converters (the runner may be shared): a bug there passes both legs." COMMON: "A checker that has never failed proves little: make it fail once on purpose (change one coefficient). Singular reading stdin printed VERIFIED after an error." | The README states the library's limits, but today only for Singular. Fault injection matters to everyone who writes a checker. |
| 8 | **Ignored evidence files; COMPLETED jobs** | nowhere | — | Already covered: COMMON Git (cite `.txt` or `.json` files; commit the generator, command and sha256), REFEREE (`git ls-files`), and the README's exit statuses. |

## Formulation and Gröbner bases

| # | Lesson | Home | Proposed wording | Why there |
|---|---|---|---|---|
| 9 | **Structure first** | `rules/LANE.md`, Cluster, after "Use it to choose a direction …" | "The cluster does not rescue an unreduced formulation. Multi-parameter runs without a reduction stayed undecided at 128-380 GB for 11-48 h; reformulated (monomial pivots, split charts, weights), the same statements took minutes to hours. A faster build is a constant factor (master 3-6x) and moved no wall. After a run without an answer, reformulate before you resubmit." | The lane decides whether to ask again. LANE.md's "requests are cheap" needs this counterweight. |
| 10 | **Elimination rules** | README, new section "Formulating a system for msolve" | "Eliminate linear unknowns fraction-free with constant pivots. Any other pivot is a guard (`guards=`), and its locus is a statement of its own. No dense cores. Append proved targets as equations (`extend_input`; 6-10 h became 1 s). Never send a row subset chosen at sample points; send the full chart." | Read by whoever builds an msolve input, next to `write_input` and `extend_input`. |
| 11 | **Monomial pivots; specialise, don't rebuild** | same section | "Pick pivot rows by block structure, so that each pivot is a constant times a parameter monomial; promote a guarded coordinate to a parameter if needed. Record every `cleardenom` content as a guard. Specialise a symbolic core or chart to a line or point; never rebuild it there (a rebuilt chart can split on another factor)." | Same readers. CORE10's own reason is in fact [cf78fbd6]. |
| 12 | **Charts instead of saturation; the pressure wall** | README section (first half); (AX_p) [5120c321] notes (second half) | README: "To drop a known component (the symmetric jets), work in charts where its normal coordinate is a unit, instead of saturating: (ii-a) on 8h0 + g0 = 0 took 12 min against 7.7 h." [5120c321]: replace "the h^ direction is the wall, K61" by "with h^ and c0, whole (c0, p0)-planes take 30 s with numeric pivots; the h^ direction is the wall". | The trick is general. The pressure numbers belong to one open question. |
| 13 | **Kummer weighting** | drop | — | README "Weighted inputs" and CLUSTER.md already say all of it: sound for any variable, g = 4 by default, a line gives the sign not the size, vdim x prod w, never weight solve mode. |
| 14 | **Price each parameter direction** | README section. The (AX)(i) part: nowhere | "Price each parameter direction before a large run: a line, then a plane, then the volume. On M60's core, line to plane cost 60-90x and plane to volume 400-1000x; the ratios differ by system." | Decided when a request is written. "DRL on (i)'s full system or a plane is closed" is already in [73f54d5f] and [0ff527cf]. |
| 15 | **A control for every `[1]`** | README, "Reading the answer", after the `[1]` bullet | "Give a `[1]` a positive control that is not `[1]`: the same run at stage L-1, or stage L-1 plus one polynomial checked to lie outside I_(L-1) (CORE10's core[14] was a multiple of core[2]). A planted point tests only the writer, the guards and the parser." | This is where a `[1]` is read. |
| 16 | **Interpolated exports** | M47's G4 export [6610a882]: words in place of its two "K62"; otherwise nowhere | "Measure the degree on a line that moves every parameter; check the interpolant off the grid." | Only one export used it, and `qslib.exact.rational_function` already insists on hold-out samples. |
| 17 | **Choosing the stage** (counts; plan L+1) | (AX) at finite stages [71997388], notes | "A count of conditions against unknowns picks a stage but never shows emptiness; counts were wrong at least 8 times. Compute it as a rank at a random point with the exporter over dual numbers, after imposing forced zeros. Statements that held on random slices at their first stage L failed at exceptional parameters where L+1 held and was cheaper: plan L+1 (heuristic, (AX) family)." | Whoever briefs a part of (AX) opens this fact. The count for (AX_p) is already in [5120c321] and [028c727c]. |

## Certificates and lifts

| # | Lesson | Home | Proposed wording | Why there |
|---|---|---|---|---|
| 18 | **Rank certificates over the parameter field** (includes R13's two certificate entries) | (AX)(ii-a) first target [f55883cb], a new "Method" note; [f785685f] points to it | "Rank certificates decide the generic case cheaply. Build a Macaulay matrix with multipliers from one lift mod p. Lower bound: its rank mod p at one point. Upper bound: fraction-free elimination over Z[params] along a pivot schedule chosen mod p, or functionals at infinity (M119; no schedule needed). (ii-a) at stage 15 took 1 min and (i) in three parameters 5 min, both under 2 GB; whole-system lifts and Gröbner bases over Q time out. Generic only: what remains is the exceptional set." | M120 and the next (i) lane start from these facts (STRATEGY Sec. 0). |
| 19 | **One parameter over Q** | same note | "On a curve or line: fixed-support certificates, and the gcd over two column orders. Orders of one family share factors, so a shared factor can be an artefact; decide it by an elimination. The support sets the size, a rescaling does not. Padé projections need two independent weights." | M120's step (c) is a one-parameter certificate on each curve. |
| 20 | **Two parameters over Q** | same note. The Cramer-circuit part: nowhere | "For every point of a plane: three certificates with explicit low-degree denominators and a local intersection bound (M57, M59). Mod p, identities on lines plus one complete line make a plane certificate (X38). For three parameters there is no all-points method over Q." | STRATEGY's fallback is "M57's shape". The circuit part is already in [ea4faafd] and [c1729b41]. |
| 21 | **Small fibres, background linearisation, l-adic bounds** | nowhere | — | Described in the evidence of the near-symmetric facts they proved ([3806c377], [b10530d6], [2b24f666]). Put the method names there in place of the K numbers. |
| 22 | **Uniform escape by one embedded length** | drop | — | It proved the generic validity of (i) [fc3ae9bc], whose evidence holds it. Rank certificates are now the generic tool. |
| 23 | **Generator level excludes, ideal level decides** | nowhere | — | Already in [36dd3176] and [edcba67e]. The "edges of a decided plane" half served the lift route that R13 dropped. |
| 24 | **One-prime lift** | (AX)(i) at finite stages [f785685f], one clause | "The one-prime lift was dropped in R13 (STRATEGY Sec. 3): three-parameter thick units hit 380 GB, and the pointwise route stops where several directions are unbounded at once." | The criterion is in [029cccaf]; where the lift stopped is in [ea4faafd] and [0ff527cf]. STRATEGY freezes with the round, but the fact is where the question will be taken up again. |

## Engines and jets

| # | Lesson | Home | Proposed wording | Why there |
|---|---|---|---|---|
| 25 | **Second engines and how to compare them** (includes R13's "direct engine") | `rules/REFEREE.md`, phase 1, the decisive-claim bullet | "The cheapest independent exporter is often the statement's own definitions: M119's referee computed stage 9-10 of (AX) at a rational point in about 1 s. Compare exports polynomial by polynomial after giving the second engine the first's pivot labels, or by F_p spans per stage at random parameters. Equal vdim is no test (a one-coefficient fault kept vdim 536), and a stage-L claim needs a stage-L export." | Referees build the second engine; COMMON states only the principle. |
| 26 | **Cartesian residuals as a second engine** | drop | — | Superseded by row 25. The README's engine table still names the Cartesian check for `pline` and `pcross`. |
| 27 | **Sign symmetry of (AX)** | (AX) [1ca0e753], notes | "(AX) is invariant up to sign under (h0, g0, s0) -> -(h0, g0, s0), by the reflection z -> -z (exact). Exceptional sets come in ± pairs, a census needs half the points, and eliminants on lines through 0 are even." | This is a property of the statement, not a lesson. |
| 28 | **Points that are families** | README, "Engines outside the library", caveat cells of `m40_engine.py` and `m56_qmodel.py` | `m40_engine`: "A solution point can be an affine family (five free directions at invariant stage 9, more at h = 0): repeat tests at random free coordinates." `m56_qmodel`: "Models that hold e7_4 = 0 (this one, M65's and M79's evaluators, M70's cores) are singular on s = 0 without an error; at s = 0 use a chart that holds e7_0." | Whoever imports these engines reads that column. The detail stays in [388e24d8]. |
| 29 | **CORE10's common factor** | README, caveat cell of `m46lib.py` (a pointer). The arc-limit half: drop | "Rows carry g h^a s^b: divide it out before any bound or statistic ([9c93afb9])." | [9c93afb9] already says it. The arc half concerns work at E_T's wall, which is parked. |

## Numerics and sampling

| # | Lesson | Home | Proposed wording | Why there |
|---|---|---|---|---|
| 30 | **Slices and censuses** | COMMON, pitfalls, a clause on the first bullet | "A census of F_p points locates exceptional parameters (with a positive control) but counts about one point per component over Q, whatever its degree: never a size." | Reading a census as a size is a silent error. The slice half is already there. |
| 31 | **Certifying real points** | COMMON, pitfalls (two traps). The methods: nowhere | "Python's `max` and `<` do not order arb balls. A Krawczyk certificate at the midpoint parameters says nothing for the rest of the box: put the parameters in the box." | Both traps silently gave wrong results. The methods (Gauss-Newton on the unreduced system, Krawczyk, at least 50 digits) are in the evidence of [13aaadad], [9afce359] and [5b284e96]. |
| 32 | **Calibrate before reading a floor; searches drift** | COMMON, pitfalls (the floor); Q5 [b4e9106f] notes (the searches) | COMMON: "A stall or least-squares floor is not an obstruction until calibrated (planted solutions, coverage, the Jacobian spectrum at the floor): about ten were withdrawn." Q5: "Searches at the first overdetermined stage drift to degenerate loci. About 370k runs found no zero and exclude no isolated one: another such search is unlikely to decide." | The first can falsify a numerical claim anywhere. The second matters when Q5 is taken up. |
| 33 | **Truncated jets; escaping roots** | Q5 [b4e9106f] notes for the first; drop the second | "A truncated jet looks non-symmetric: test symmetry on degrees <= n - 2 only." | Following a root over at least 3 values of eps is narrow, and the escape numerics at E_T's wall are parked. |
| 34 | **Test T is a filter; periodic problems** | [796115d9] notes for the first; drop the second | "The surface-free test T is a necessary filter for fields without a flux label; never minimise it." | Construction lanes start from this fact. The one-torus test is closed as a route ([4db99d57]). |
| 35 | **Sizing what F4 cannot** | nowhere | — | Already in the evidence of [29d8475f], [902f1626] and [edc3b52d]; sizing E_T is parked. |

## Mathematics

| # | Lesson | Home | Proposed wording | Why there |
|---|---|---|---|---|
| 36 | **Symmetric seeds; force balance** | Q5 [b4e9106f], notes | "Searches from symmetric seeds return symmetric solutions (near-symmetry rigidity, proved; still open: E113 = 0 and isodynamic seeds). Without force balance, non-Killing quasisymmetries exist locally (C4, M14): a proof must use force balance." | A brief writer for Q5 opens this fact. |
| 37 | **Non-symmetry from the low jet** | Q5 notes | "'u not Killing' does not mean 'B non-symmetric': read non-symmetry from the low jet on U, and attack class (b) by the witness system, not by det O_2." | Same reader. |
| 38 | **The core far from symmetry** | Q5 notes | "Far from symmetry, every route met the stage-10/11 core, which is nonlinear at levels 3-5 (heuristic): a Q5 lane must say how it handles it. Flux-torus identities, non-isometric equivariance (germs only) and the linear one-torus test are not routes." | Same reader. |
| 39 | **Axis points without symmetry** | nowhere | — | [2d14d9a0] already says to brief (AXG'_L), not (AXG_10), and (AXG'_9) is refuted in the graph. |
| 40 | **Regular singular point; the theorem's scope** | drop | — | The scope half is in BRIEF_INDEPENDENT and in every statement. The crossing idea is built into all current finite statements. |
| 41 | **Exceptional loci without real points** | [71997388] notes, next to row 17 | "Exceptional loci often have no real points (M18-M26, X23): a non-unit ideal is no counterexample, so decide leftover points over R." | This is M120's step (d). |
| 42 | **No real mechanism; samples decide nothing** | nowhere | — | Already in [30948700], [4fdfb117], [1c454826] and [773c608c]; STRATEGY parks sampling. |
| 43 | **Identities decide (i) only off E_T** | nowhere | — | Already in the notes of [73f54d5f] and in [accd84a5]. |
| 44 | **Pressure gives axisymmetry** | Q4 [4b61b244] notes | "Ported to pressure, the conclusions become axisymmetry. Look for exact low-stage counterexamples first, and guard isodynamic jets in pressure campaigns outside (AX_p); inside it, K(x0) = 1 excludes them." | [5120c321] already says there is no container; the rest belongs to Q4. |
| 45 | **Optimised fields and near-axis families** | [796115d9] notes | "Optimised QA fields stall at the Garren-Boozer floor; explicit near-axis families die at order 4-5 (L1, X31)." | For construction lanes. |
| 46 | **Published families and ansätze** | [796115d9] notes; also replace its `files` entry, which names LESSONS.md | "Published exact families fail QS in (B) and (W). Ansätze and brute force gave only symmetric or isodynamic fields, and the isodynamic and degenerate branches are closed except at named gaps: do not rescan." | Same readers. |

## Process

| # | Lesson | Home | Proposed wording | Why there |
|---|---|---|---|---|
| 47 | **What referees find** | REFEREE.md, phase 1 | "Errors turned up in scope, in readings of computations and in solver inputs, not in refereed proofs: check those first. For a reduction (cases, charts, strata), demand a case table with the direction of each implication, and test it on the known real jets: four reductions dropped cases." | Referees decide what to check. |
| 48 | **Briefs; texts for outside readers** | Q5 [b4e9106f] notes for the global hypotheses; the rest nowhere or drop | "Lanes briefed to decide a global question by search ended undecided. Those with a named target delivered, using global hypotheses that germs lack (compact regular flux surfaces, single-valuedness around the axis). A Q5 brief names its deliverable and the global hypotheses the lane may use." | The deliverable, sourced premises and the premise check are already in BRIEF_REPO and REFEREE. The outside-reader lesson had one instance, and the guide changes only when the user asks. |

## R13 (`rounds/R13/LESSONS.md`)

| # | Lesson | Home | Proposed wording | Why there |
|---|---|---|---|---|
| 49 | **Memory-capped agents** | nowhere | — | HOWTO "Independent lane" and `independent_lane.sh` set `OOMPolicy=continue`. |
| 50 | **Codex messages** | nowhere | — | HOWTO "Watching lanes" says both parts. |
| 51 | **Editing running scripts** | HOWTO, Watcher | "Never edit a running shell script in place (bash reads it while it runs): write a copy and `mv` it over." | The other half (stop the old watcher first) is already there. |
| 52 | **Heredocs and Python one-liners** | HOWTO, Committing | "Quote heredoc delimiters (`<<'EOF'`) when the text has backticks. Never write `open(p,'w').write(f(open(p).read()))`: it empties the file before reading it." | These are the orchestrator's own edits. |
| 53 | **Fresh agents on clean statements** | `rules/ORCH.md`, "A lane's life" step 1 (typical setups); one-line outcomes under "Used by" in `statements/AX.dictionary.md` and `AX0.dictionary.md` | "Where a clean statement exists, consider an independent agent on it. astra-AX settled the generic (ii-a) at stage 15 in 71 min and 4 GB with its own formulation, where the swarm's stage-10 plane runs took 6-37 h and 111-185 GB. On (AX0), the same format mostly rediscovered known results." | The orchestrator and the user choose lane setups; the dictionaries are read by whoever reuses a statement. |
| 54 | **Rank certificates over a parameter field** | merged into row 18 | — | |
| 55 | **Dirty cluster checkout** | REFEREE.md, "Checking a cluster result" | "A start line marked `+dirty` (jobs from 25 Nov 15:44 to 28 Nov 22:48) does not show which code ran. Rerun the job from a clean worktree when it fits the workstation (AXREPRO: 7 min, 2 GB), or have the job hash-check every file it runs." | Prevention is already in HOWTO Cluster step 2; this is for checking results from those days. |
| 56 | **Upper rank bounds from the scheme at infinity** | merged into row 18; the detail goes into the evidence note of M119's result at the graph merge | — | The 1402-minor sentence is left out (see Contradictions, item 2). |
| 57 | **Checking a statement with a direct engine** | `statements/AX.dictionary.md`, "How it was checked against the code"; the comparison rule is in row 25 | "M119's referee wrote `swarm/M119/review/direct_engine.py` from the statement's definitions alone: stage 9 or 10 at a rational point takes about 1 s, and an exact unit certificate about 7 s. Weights (4, 3, 2, 2, 1) on (a40, a41, a42, a30, a31) make Singular's stage-9 std mod p take 1 s in wp, against more than 8 min in dp. The stage-9 point count 536 (535 on h0 = s0) cross-checks any (AX)(i) engine against CORE10 [13abce5a]." | The dictionary's "Open" item asks for exactly this check, and brief writers and referees read it. |
| 58 | **`swarm/sw run` starts in the repository root** | Fix `swarm/sw` (a `--cwd` option, or a line in its usage); otherwise COMMON, Running code | "`swarm/sw run` runs in the repository root: a script with relative paths needs `swarm/M119/review/incopy.py <dir> <command>`." | Better fixed in the tool; a wrapper inside a review directory is hard to find. |
| 59 | **Cause of the dirty checkout** | LANE.md, Cluster step 1 | "The command writes only under `../out/<ID>/`, never into tracked files." | Lanes write the commands; HOWTO step 2 already has the check. |
| 60 | **One memory cap for all agents** | HOWTO, Agents; COMMON, Running code | HOWTO: "All agents' runs share one cap, `swarm.slice` (the RAM less 6 GB, now 9 GB). Give each concurrent agent a memory share in its prompt, with the shares summing to at most 9 GB." COMMON: "All agents' runs together are capped at 9 GB: stay within the share your prompt gives. `SW_MEM_GB` takes whole numbers." | The orchestrator assigns shares, and agents read COMMON. Better still, `swarm/sw` should refuse `3.5` instead of silently skipping its memory check. |

## What each home would gain

- **`qslib/README.md`** (orchestrator or a qslib lane), about 15-18 lines:
  - a new section "Formulating a system for msolve", about 8 lines (rows 10, 11, 12, 14);
  - about 4 sentences in the msolve pitfalls and "Reading the answer" (rows 1, 2, 4, 15);
  - one sentence in Policy (row 7);
  - three caveat cells in the engine table (rows 28, 29);
  - words in place of about 10 K references.
- **`swarm/ORCH/HOWTO.md`** (orchestrator): about 5 lines (rows 2, 51, 52, 60).
- **`msolve_ckpt.sbatch` header:** 3-4 comment lines (row 5). Its K90 references, and those in `ckpt_one.sh`, become
  words.
- **`rules/COMMON.md`** (the user): about 8 lines.
  - Pitfalls: 4 short bullets or clauses (rows 7, 30, 31, 32).
  - Running code: 3 clauses (rows 6, 60, and 58 unless the tool is fixed).
  - "Where things are" and "Lessons" need rewording, since both route lessons to `knowledge/LESSONS.md`.
- **`rules/CLUSTER.md`** (the user): 1 line (row 5), plus its first paragraph and five K references.
- **`rules/LANE.md`** (the user): about 4 lines under Cluster (rows 9, 59).
- **`rules/REFEREE.md`** (the user): about 7 lines: 2 bullets in phase 1 (rows 25, 47) and 1 under cluster results
  (row 55). Line 4 names LESSONS.md.
- **`rules/ORCH.md`** (the user): 2 lines (row 53). "A round's life" names LESSONS.md.
- **Graph fact notes** (written by the graph merge at the close), about 30 lines over 9 facts:
  - [f55883cb]: a Method note of 6-8 lines (rows 18-20);
  - Q5 [b4e9106f]: about 8 lines (rows 32, 33, 36-38, 48);
  - [71997388]: about 5 lines (rows 17, 41);
  - [796115d9]: about 4 lines plus its `files` entry (rows 34, 45, 46);
  - one line each on [f785685f] (row 24, plus the pointer from row 18), [1ca0e753] (row 27), [4b61b244] (row 44);
  - words in place of K numbers on [5120c321] and [6610a882].
- **`statements/AX.dictionary.md`:** 4-5 lines (rows 57, 53). **`AX0.dictionary.md`:** 1 line (row 53).

## Contradictions and conflicts

1. **Rank certificates vs "three parameters: no method over Q".** The scopes differ: generic statements versus every
   point. Row 18 keeps the generic sense and row 20 the every-point sense.
2. **The R13 entry on upper bounds at infinity vs STRATEGY.** The entry says "with a 1402-minor at one point it gives
   an explicit containing hypersurface". STRATEGY Sec. 0 and 3 say not to expand minors, whose degree here goes up to
   39,259. The hypersurface is explicit only in principle, so that sentence is left out of row 18.
3. **The one-prime lift (row 24) and censuses used to locate exceptional parameters (row 30).** STRATEGY Sec. 3
   dropped both as routes for (AX). As advice for (AX) they are stale; they are kept only as reasons, and the census
   point as a general pitfall.
4. **Structure first vs LANE.md** ("Requests of tens or hundreds of GB are cheap; never spend effort fitting one into
   the workstation"). Both are true, but LANE.md alone invites resubmitting with more memory. Row 9 adds the
   counterweight.
5. **One memory cap vs COMMON's Running code** ("about 15 GB … shared by all agents … check `free -g`"). `free` shows
   more than a run may take; the real limit is the 9 GB slice (row 60).
6. **Seen in passing, not a lesson:** ORCH.md gives the orchestrator cores 16-19, but STRATEGY Sec. 4 found that
   `swarm/sw run ORCH` gives only 16-17.
7. **References that break when K numbers and `knowledge/LESSONS.md` go:**
   - Fact [796115d9] has `files = ["knowledge/LESSONS.md (K13)"]`. `swarm/sw facts check` verifies that files exist,
     so deleting LESSONS.md makes the check fail.
   - 79 graph files contain K tokens, and not all are lessons: "Theorem K2" and K0, K1, K3 are mathematics. Fact
     [176699ef] is titled "Even core EC9 and K45 for Pi (M70)" after a lesson number. A blind sweep would damage these.
   - K numbers also appear in `rules/CLUSTER.md`, `qslib/README.md`, qslib docstrings and tests, the checkpoint
     driver, `ckpt_one.sh` and `swarm/ORCH/test_watch_open_round.sh`.
   - Some pointers already dangle: the tool facts [cf2727dc], [8940ea6a], [e6534b44] and [da8923c5] point to
     "`knowledge/INDEX.md` (tool pitfalls)", and [ea4faafd] and [344bb284] point to `knowledge/attempts.md`.
   - Files that name `knowledge/LESSONS.md`: COMMON (twice), REFEREE line 4, ORCH, CLUSTER line 5,
     `rules/close/LESSONS_REWRITE.md`, `INDEX.md`, `rounds/template/LESSONS.md`.
   - Suggestion: don't sweep. Add one line to `knowledge/graph/README.md`: "K<n> in older texts: a lesson of the old
     knowledge base, `git show 1c3e235:knowledge/INDEX.md`". Replace only the references in files that are being
     edited anyway.

## The agent's view

The split works. About a quarter of the lessons are already said where the decision is made, and the graph already
carries method notes ([73f54d5f]: "No plane is decided at stage 10 …"; [f55883cb]: "No answer: …"). M120's brief
and notes cite no lesson at all; they cite facts, M57's theorem and STRATEGY. Decisions are already being made from
the proposed homes.

Four things are at risk:
- **Cross-question formulation lessons** (rows 9-11, 14, 17) belong to no single question. The README section and
  [71997388] hold them, but a pressure or Q5 lane will not open [71997388].
- **Why a route was dropped** lives in STRATEGY.md, which freezes with the round. Copy one clause into the fact each
  time (as in row 24).
- **How new lessons reach their homes.** The graph merge reads only Verdicts, Relation to the graph and Open
  questions. Keep `rounds/R<n>/LESSONS.md` as the inbox during the round. At the close, replace LESSONS_REWRITE with
  a placement step:
  - tool lessons go into the README, HOWTO or driver headers;
  - method lessons go into fact notes, written by the merge agent, which edits the graph anyway (REFEREE's "Tools
    and techniques" section is a natural source);
  - rule wording is drafted for the user to approve.
- **Lessons homed in the rules** (14 here) wait on the user. Batching them once per round would keep them from
  stalling.

No lesson needs a file of its own, and the agent would not keep `knowledge/LESSONS.md`.
