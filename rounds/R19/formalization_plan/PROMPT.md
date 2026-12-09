# Survey S5: the statements of (N)'s proof and the order of their formalization

The user (9 Dec): a survey agent that looks at all the nodes in the graph in the closure of (N) in C^∞ form and
partitions them in two groups: (a) statements that are physically or mathematically interesting and should get a
careful writing and review; (b) statements that only get a light writer and review. Then it lists a plan in which
order the formalization is carried out. The shared definitions are a central task.

## What exists

- **Frozen in Lean** (`lean/STATEMENTS.md`, all 15 rows frozen): (N) in its C^∞ one-point form, `QS.N`, with its
  definitions `QS/Defs/{Space,Curves,Pairs}.lean` and English text `lean/statements/N.md`; (T*_4), the four-row core,
  `QS.TStar4`, with `QS/Defs/TStar{Chart,Terms,System}.lean`, the data `QS/Data/TStar4.lean` and English text
  `lean/statements/TStar4.md`. Frozen files are never edited; new definitions go into new files.
- **The process** the lanes follow: `rules/lean/` (statement lane, careful and light referees), `lean/README.md`
  (layout, conventions, modules, data from generators).
- **Earlier maps, to update, not to redo:** S4's strategy (`rounds/R19/strategy/strategy.tex`: the order of
  formalization, the hardest parts, what not to formalize, M153's line estimates); the R17 proof map
  (`rounds/R17/N_proof_map/`: `walk.txt`, `walk_graph.py`, `proof_map.tex`; written before M156's composition);
  the English statement layer of the whole proof (`statements/N_proof_nodes.md`); M153's scoping
  (`swarm/M153/scoping.tex`; l. 642-644 on native_decide is outdated, see M167).
- **The proof of (N) in its one-point form:** `swarm/M156/composition.tex` (§0 Corollary 2, Theorem 1, the cited
  results in §1).
- **The certificate pilot:** `swarm/M167/result.md` and `REVIEW.md` (the kernel checks polynomial identities by
  reflection; the soundness gap: no range check on packed monomial codes; a partial soundness proof in
  `swarm/M167/pilot/sound_merge.lean`). X91's frozen data uses another encoding (`QS/Data/TStar4.lean`, base-24
  factor lists).
- **The graph:** `knowledge/graph/` (`swarm/sw facts show <id>`, `render --index`; schema in
  `knowledge/graph/README.md`). It has no node for the C^∞ one-point form yet; 2f15dd88 is (N) for C^2 fields with
  ellipticity along the whole axis, aaa52484 "(T) at h_F ≠ 0 gives (N)".

## What to produce, in `rounds/R19/formalization_plan/`

1. **`new_node.md`: the proposed graph node** for (N) in the C^∞ one-point form (= the frozen `QS.N`): title,
   statement, `uses`, evidence (M156's Corollary 2: a C^∞ pair is a C^6 pair), in the graph's schema. The
   orchestrator adds it.
2. **`nodes.md`: the closure.** Every node in the closure of that node on today's graph (through the `uses` of the
   facts and their evidence), one entry each: id, title; kind (a statement; a certificate, i.e. data plus a checked
   computation; a classical or Mathlib fact; a definition only); the proposed group, (a) careful or (b) light, with a
   one-line reason (interesting beyond the proof of (N), physically or mathematically, means careful); the writer
   (careful statements that matter beyond (N): Fable; the rest: Codex); its exact source (file, section, graph id;
   where `statements/N_proof_nodes.md` states it); whether it should be formalized now, later or not at all (S4's
   advice: the inside of (T), the surfaces as written). Say how you computed the closure, so that it can be rerun.
3. **`definitions.md`: the definition layer (central).** Every definition the statements of `nodes.md` need, beyond
   the frozen ones: grouped into definition files, each file assigned to exactly one lane, the dependencies between
   the files, and for each what Mathlib has and lacks. Statement lanes running side by side must never write the
   same definition twice; say which definitions must exist before which statement lanes start.
4. **`certificates.md`: the certificate inventory**, as the requirements of one data format and its checker: the
   kinds (polynomial identities, cofactors, minors, determinants, resultants, eliminants, ...), their sizes, rings
   and coefficient domains, their generators in the repository, and where each is used. Note what X91's frozen
   format and M167's pilot format each cover. Do not design the format; list what it must carry.
5. **`plan.md`: the order.** Lanes, each sized for one Lean lane (4 cores, 3-5 GB; at most three run at once on the
   workstation), with its scope, writer, review tier, inputs and dependencies, in two parts:
   - **today (9 Dec):** statement writing only, and small proofs such as witnesses; careful statements that matter
     beyond (N) by Fable; the data format and the checker's soundness statement as one careful statement lane;
   - **from tomorrow:** the bulk, mostly Codex lanes (proofs, certificates, the checker's proof first, since every
     certificate rests on it), in parallel tracks where the dependencies allow.
   Put the shared definitions first. Name what stays an explicit hypothesis for now (Weyl's lemma, the hierarchy
   bridge, ...) and where (T*_4) enters.

Keep each file short and exact; tables where they help. The user and the orchestrator read them to launch lanes.

## Setup

Opus xhigh. Cores 4-7 (`swarm/sw run S5 ...` for any script; nothing heavy is needed), memory 2 GB. Read and write
only in the main checkout `~/Code/mhd`; write only into `rounds/R19/formalization_plan/` (scratch files in
`scratch/S5/`); do not commit, do not edit `knowledge/graph/` or `lean/`. Time limit 2 h from the start in your prompt;
take every clock time from `date`. Return a short message: the size of the closure, the two groups' sizes, the
definition files, the first lanes of today's plan.
