# X93 result

The branch checker and all six statements are ready for light review on branch `X93`.
The kernel accepts the M148 Proposition 2 identity and both M155 unit leaves of the
$W_0=0$ factor split. Five witness propositions are proved. The general soundness
theorem has the requested proof placeholder. The full project check passed on Lean
commit `9848526`. [Completed checks](check.txt)

## Statements

The specifications were committed first in `dc467bb` and, for the second real witness,
`0295ca1`. The corresponding proof files have the same basenames under
`lean/QS/Proofs/`. Each witness uses `decide +kernel`. The rational-point proof also
simplifies membership in the two singleton lists. [English specification and sources](../../lean/statements/CertBranchSound.md)

| Lean statement | Source and outcome |
|---|---|
| [QS.CertBranchSound](../../lean/QS/Statements/CertBranchSound.lean) | M152/1, Steps, and S5 kinds 5–6. For every characteristic-zero field and assignment, accepting the tree implies the original target vanishes wherever the input equations vanish and the input hypotheses are nonzero. A certificate requesting contradiction excludes all such assignments. Draft, unproved. |
| [QS.CertBranch_witness_identity](../../lean/QS/Statements/CertBranch_witness_identity.lean) | M152, `static_M148_prop2.json`, final identity. Accepts $64t^2T_5-384T_3=-8m^5t^3cd(c+d)$ and rejects changing the packed $T_3$ cofactor from $-1$ to $-2$. Proved. |
| [QS.CertBranch_witness_unit](../../lean/QS/Statements/CertBranch_witness_unit.lean) | M155, `alt3_finite.json`, the factor split in the $W_0=0$ child. Accepts both unit identities, each with 82 source cofactor terms on nine generators. Both use the inverse relations for $\delta$ and $X_0$. Proved. |
| [QS.CertBranch_witness_steps](../../lean/QS/Statements/CertBranch_witness_steps.lean) | M152/1, Steps. Six small positive trees cover every supported operation, including a pivot that changes a hypothesis and a dilation with weight two. Proved. |
| [QS.CertBranch_witness_controls](../../lean/QS/Statements/CertBranch_witness_controls.lean) | M152/1, Steps and Negative controls. Rejects an inexact division, a missing child, a missing factor with its child, a sibling-only hypothesis, wrong inverse weight, inhomogeneous target, circular definition, escaped inverse, intermediate carry and zero closing scale. In the sibling control the cofactor coordinate is in scope on both sides. Only the nonzero child owns the hypothesis. Proved. |
| [QS.CertBranch_witness_point](../../lean/QS/Statements/CertBranch_witness_point.lean) | Nonvacuity for division by a nonzero hypothesis. The accepted certificate derives $x-1=0$ from $x^2-x=0$ and $x\ne0$. The assignment $x=1$ over $\mathbb Q$ satisfies every input and the target. Proved. |

## Representation and decisions that affect use

- **Public claim and private symbols.** One header chooses contradiction or a target in the original coordinates. A unit leaf can discharge either goal. Every identity leaf proves the current form of that same target. This choice matters if a JSON tree states unrelated identities at different leaves. Its individual subtrees can be certified against their own targets. Each input nonzero gets the next fresh inverse slot. Fresh inverses and defined variables extend the assignment. The caller supplies only the original equations and nonzero conditions. [Checker and public inputs](../../lean/QS/Defs/CertBranch.lean)
- **Characteristic.** Positive integer scales clear rational cofactors, quotients and factor constants. The coefficient of a unit product may be any nonzero integer. These constants must survive in the field. For example, the valid closing $2\cdot 1=1\cdot 2$ excludes a point of the equation $2=0$ in characteristic zero. Its conclusion fails in characteristic two.
- **Scope and junk values.** The input guard checks strictly increasing codes, nonzero coefficients, and codes below $256^n$ in $n$ available variables. A missing generator or factor child fails the check. Each intermediate packed multiplication, including a power or an inverse relation, checks carries. In pivot and specialization, $k$ is an actual digit, so $k\,256^j\le m$ before removing it from the code. The maximum degree $d$ bounds $k$ before forming $d-k$. Numeric division and inversion in the field occur only in the interpretation, with nonzero divisors. Reduction itself checks $s f=q h+r$, which also makes sense for $h=0$. Omitted trailing weights are zero by convention. [Polynomial operations](../../lean/QS/Defs/CertBranchPoly.lean)
- **Freshness changes the guarantee.** The M152 Python `define` guard checks earlier equations and hypotheses for the new variable, but omits the right hand side. Checking the expression at the old arity ensures every permitted definition extends each old point. Lean includes that check. The 14 stored `define` steps across the M152/M155 certificate JSONs have no self-reference in their expressions. [Source implementation](../../swarm/M152/check.py) · [Definition control](../../lean/QS/Data/CertBranchControls.lean)
- **Pivot and indexing.** The checker uses the whole unit slope $D$ in $D^d f(x=b/D)$. M152 uses the monomial part of its slope, so a generator can absorb the remaining numerical factor into the polynomial scale. A transformed nonzero of positive degree gets a new inverse. The old inverse may already occur in an equation or cofactor, and its assigned value must stay available. The optional Python `strip_units` becomes explicit checked divisions. Equations are indexed in list order, and `keep` puts its selected equations in the specified order.
- **Normalization changes the point.** A terminal target may be written in normalized coordinates. Its vanishing there only pulls back to the original point with a valid transformation of the target. Lean checks the homogeneity of the current target and of the inverse relations, and specializes the target together with the assumptions. For example, the M148 Proposition 3 target after $a=1$ is a polynomial on that slice. Use its weighted homogeneous lift to claim vanishing at the pre-normalization point, or start the closing certificate on the slice. Dilation with rational weights accepts integer weights after clearing their denominators. [M152 Proposition 3 example](../../swarm/M152/cert/static_M148_prop3_side1_w1.json) · [M155 discussion of dilation](../../swarm/M155/FORMAT_M155.md)

## Handoff to the proof lane

The elementary steps are expected to preserve the equations and the meanings of all
active inverses by their checked polynomial identities. The frozen `checkSum_sound`
and `eval_mulP` already interpret the packed arithmetic. Factor coverage needs the
nonzero scalar, positive powers, product identity and the recursion matching every
factor to a child. The delicate induction invariant tracks agreement on old coordinates
when adding new inverses, including those introduced by a pivot. Normalization also
requires a change of point. A general field need not contain the root needed for
rescaling. Working over its algebraic closure and transporting homogeneous vanishing
back along the field embedding accounts for the field quantifier. [M169 sum lemmas](../../lean/QS/Lib/CertSum.lean)

## Reproduction and boundaries

Both real inputs were pinned by SHA-256. The generator runs the source checkers,
takes the computed input polynomials at the named nodes, clears rational denominators
and moves active inverse symbols to the allocated slots. For M155 the parent has the
split equation and six other equations needed by the leaves. All seven are premises of
that Lean certificate. The kernel checks the identities on those inputs directly.
The transcript gives the commands for regeneration and the full project check.
Both generators were run twice with byte-identical output. The checks here are internal.
[Real-data generator](../../lean/gen/cert_branch.py) · [Controls generator](../../lean/gen/cert_branch_controls.py) · [Transcript](check.txt)

Chart construction, agreement of these inputs with the chart, and the general proof
remain separate obligations. No requested branch step is missing. The combined dilation
split, resultant/gcd recomputation, weighted leading forms and Laurent/congruence charts
were outside this lane. An idea for later is to generate full branch prefixes after the
corresponding chart and elimination checkers are available. No runs remain active.
