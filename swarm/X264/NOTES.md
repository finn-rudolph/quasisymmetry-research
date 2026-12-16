STATUS 17:07 | now: DONE, both clauses of 23 proved | since last: axiom checks, projections to 22/26/29 and rejection controls passed | next: ORCH integration

See [result.md](result.md) and [the axiom list](checked.txt). No remaining
obligations. For 26(a) and 29(a) use `QS.QuarticExample.helical`. For 22(a)
use `QS.QuarticExample.fullSpeed`. [The audit](audit.lean) contains each
projection verbatim. Keep the matching cache for `QuarticExampleRows` and
the main JOBS register. No local or cluster run is outstanding.

17:04 resumed on 1dc7c1a. ORCH returned the two checks with propext only.
The installed cache was accepted without rebuilding the six-row calculation.

16:04 ORCH took over monitoring. All local runs ended. See
[the handoff](result_1.md#on-resumption) for restart and final checks.
The sync wrapper runs with a temporary copy of the clean Git index in
`lean-pressure/scratch/sync.index` after named Git commits, since the
worktree index is read-only to the wrapper in this sandbox.

**X264/rows submitted as 33308412**. Original request in the pressure cache at
`8061b6d7f137797c96a182e6467f0152a123a5bf`, 2 cores 64 GiB 2 h.
In lean-pressure/ run `lake build QS.Proofs.QuarticExampleRows`.
The all-six-row direct substitution is one declaration `QS.QuarticExample.rows`.
Then run `lake lean scratch/X264.lean` on
```lean
module
import QS.Proofs.QuarticExampleRows
#print axioms QS.QuarticExample.rows
#print axioms QS.QuarticExample.inverse
```
At 4 GB, exit 137 after 61 s in the rows module. No result or splitting. The
library and generated input file built locally. The six pre-obstruction rows
come from `QS.Proofs.QuarticRigidityFullLower` which still exists under X254.
Added one draft register row, `QS/Data/QuarticExample.lean`, 6205 bytes.
This is the input only. `gen/quartic_example.py` changes the X164 root to
a degree-seven polynomial in n⁴ and gives every profile in powers of -n.
The remainder check uses `Cert` with integer pseudo-division.

ORCH, writers for 26 and 29 can already import `QS.Proofs.QuarticExampleHelix`,
`obtain ⟨d,h,hc,hp,h6,hg,hn,hi,hpp,hj,he⟩ := QS.QuarticExample.helical`.
The regularity, compatibility, particular through 4, P6, g, n, I₂, pp,
nonzero product and geometry are in that order. Both first projections
and 23's checked via scratch/HelixAudit.lean at 8b205fd. Three standard axioms.
The helix uses one kernel evaluation from the rational inputs, no stored tables.

Working on the pressure project only. The assigned worktree branch is X264
(base de5c5a2). `swarm/sw sync X264` cannot stage the index (read-only
sandbox, escalation request failed), so commit the lane files and Lean changes
by named paths with approved Git access, then run the sync wrapper.
No mathematical gap so far. The existing Quartic.ConicInput bundles P5 as an
assumption, so use its row checks with weaker hypotheses for sufficiency.

15:27. Acknowledged 15:23 submission 33308412. At 8a85068 the entire source
for 23's two witness clauses is in place. All uses after the job's single
six-row test pass locally with the check as an explicit hypothesis, including
the projection of `QS.QuarticExample.fullSpeed` to 22(a). The lower bridge,
root signs, P5 preservation and conditional witness each report only the
standard axioms. The lower bridge reuses the full-speed P5 checks under
weaker assumptions so it makes no use of P5 in deriving the six formulas.
When the artifacts arrive I will finish the affected builds and [audit](audit.lean).

15:35. At 3345f3b [replay](replay.py) checks every coefficient in K, η
by ordinary univariate division, with [results](replay.txt). The controls
in the audit reject the wrong inverse, zero scale and exponent overflow.
For 22(b) import `QS.Proofs.QuarticExampleGeometry` for `conic_Gc` and
`QS.Proofs.QuarticExampleLower` for `Lower.Given`, `input_ok`, both pivot
lemmas and the four row readers. Common conic code can be shortened if
X254's row lemmas eventually take those weaker hypotheses. Added the
independent witness paragraph under the 23 heading in CALCULATIONS.md.
