# Publication result · 22 December 2026

**All four stages and the repository-root generator update are complete.**
The public tree is `~/Code/quasisymmetry-lean/`. Git reports 4,751 untracked
files, zero indexed files and no commits. I made no commit, push or change
to Git settings or remotes in either repository. The public `.lake` directory,
its temporary package link and all disposable work trees have been removed.

**The only open author item is `TODO(author): link to the paper` at
`README.md:8`.** The README names Finn Rudolph and includes the sentence
“All proofs and the Lean code were written by AI.” The Apache 2.0 license
is byte-identical to Mathlib's copy.

The orchestrator reported that the independent check passed and queued the
clean build. **The full build and the axiom report for `QS.Rigidity.proof`
remain with the orchestrator.** I verified that the 4,607 Lean files and
four setup files stayed byte-identical throughout the subsequent work in
`gen/`.

## What is in the public tree

- The Lean sources come from `git archive 19cf36c lean-pressure`. The package
  is named `quasisymmetry`. The theorem has nine local statement and definition
  files, 4,318 modules including its proof and 4,332 with the witness.
- The README states the hypotheses and conclusions, identifies the nine files
  to read and gives the build and axiom commands. The paper's Theorem 1 is the
  first two conclusions. The Lean statement also covers variation of strength,
  helicity, the constant-strength case and force-free multipliers. The other
  two paper theorems and its third-order example are outside this formalization.
- `statements/` contains 71 mathematical accounts linked to the Lean sources.
  `PROOF.md` brings together the argument, dependency diagram and guide to the
  large calculations. `gen/README.md` gives one command convention and a single
  index for all 202 data modules.

## Checks and evidence

[Verification output](verification.txt) includes the complete final comparison,
the list of omitted generator files, the inventory digest and the build and
replay results. [Notes](notes.md) record the stages. I ran [verify.sh](verify.sh)
twice here, including once with a fresh export. The results agreed apart from
resource measurements.

| Check | Result |
|---|---|
| [Git source comparison](compare.py) | 4,607 files, 18,939,919 matching lexical tokens, zero differing code lines. The 2,293 changed Lean files differ only in comments or blank lines. All imports resolve. |
| [Independent Lean lexer](LeanTokens.lean) | Both headers parsed for every pair. 15,552,286 matching tokens with Lean 4.36 and a fixed notation table. The two scanners group operators and qualified names differently. |
| Light builds | Built the nine modules, all 193 definition and statement modules, the witness, the assembly and four other light proofs. One Lean thread. The largest sampled build peak was 2,333.9 MiB. |
| Axioms | Only `propext`, `Classical.choice` and `Quot.sound` for `QS.Rigidity_witness.proof`, `QS.Rigidity_of`, and the proofs of `FillingBand`, `InnerVariation`, `InnerFilling` and `ClosedFrenetCircle`. |
| References and presentation | 973 local links including 268 fragments resolved. Both Markdown parsers found all links. KaTeX parsed 246 displays and 3,221 inline formulas. pdfLaTeX checked the displays. The Mermaid parser accepted 21 nodes and 32 arrows, with no cycle. |
| [Publication scan](scan.py) | 4,751 files and 27,894 text fragments. Zero unresolved internal references, personal contact details or flagged Lean proof shortcuts. A case-insensitive search of every public filename and file found zero occurrences of `lean-pressure`. |

## Generators and omissions

I changed input and output paths in three scripts and corrected the command
examples in 18 docstrings. The path exception also allowed me to include
`conic_shapes.py` by giving its optional scratch output a descriptive name.
[The Python comparison](check_generators.py) checks all five path assignments
in the four scripts. The 63 Python files match the archived computations.
Other edits were comments, docstrings, emitted Lean documentation and four
printed diagnostic headings. The multipliers JSON is unchanged.

I ran [the replay](replay.py) in two disposable repositories. With only the
necessary inputs present, all 28 writers reproduced **149 data modules and
24 proof modules byte for byte**. The optional degree-two sample also matched
the original writer. In a complete copy I ran both examples and every command
exactly as printed in the index, checking each destination immediately.
All 173 distinct outputs and the final contents of both directories matched.

I left out the 37 tests, the test-only modules `QS.Lib.AngularDetSecond`,
`QS.Statements.ClosedFrenetCircle_witness` and
`QS.Proofs.ClosedFrenetCircle_witness`, and the internal registers, checks,
interfaces and certificate tools specified in the task. The 34 omitted
`gen/` files include writers dependent on outside calculations, their helpers,
an obsolete replay and measurement tools. The public index identifies the
producers of the **53 data modules supplied as Lean source only**, as well as
`QS.Defs.ConicFifthValues` and auxiliary calculations.

The no-code-change rule preserves 58 standalone uses of the mathematical Lean
identifiers `frozen` and `Frozen`. The unchanged Python import alias `m205`
occurs 16 times in two scripts. Neither appears as project history in public
prose. Dependency revisions remain in the Lake manifest.

## Limits a reader should know

The main practical obstacle is memory. The README quotes an earlier clean
build of these targets from the source README, 4 h 8 min on 32 cores and
833 GiB peak. This was a measurement at `773661f`. The current publication
build needs its own result. Some symbolic derivations cannot be replayed
from the public scripts, although Lean checks the supplied identities and
their use in the proof. A human reader still needs to compare the nine
formal files with the intended mathematics. The prose, diagram and the
identification with the paper are explanatory material outside Lean's checks.
