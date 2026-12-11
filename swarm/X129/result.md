# X129 logarithmic pole result

| Statement | Kernel result at `db2f735` |
| --- | --- |
| `QS.logPole_normalized_rows` | **Proved** with its original hypotheses and conclusion. |
| `QS.NoLogPoleTX` | **Proved.** Its proof depends only on `propext`, `Classical.choice` and `Quot.sound`. |

The full project check passed, verified 200 frozen hashes, found zero forbidden constructs and audited 14,797 declarations. The assigned statement has no remaining admissions. The X127 referee accepted the mathematical source and its arithmetic. The new Lean proof has an internal kernel check. [Audit excerpt](check.txt) · [Frozen theorem proof](../../lean/QS/Proofs/NoLogPoleTX.lean)

## Proof and departure from the source

Write $V=12ν$, $T=V(t)$ and $W=V(w)$. Induct on an integer threshold $n≥0$. At level $n$ the orders of $a,b,h,z$ are at least $n,n,2n,3n$, and $W>4n$. Integrality and the positive order of $w$ give level zero.

The three frozen rows give $V(Q)>4n$ and $V(Q_1),V(Q_3)>2n$ for X127's quadratic faces. Eliminating between them gives $V(b)>n$, then $V(a)>n$ and $V(h)>2n$. The field comparisons for $Ea$ and $Eb$ and two derivatives of $Q$ give $V(z)>3n$ and $V(Ez)>4n$. Suppose $W≤2T+4n$. Then $t^4Ez$ has order greater than $2T+W$. The last polynomial check shows its difference from $(5/2)d_\ell t^2w$ also has order greater than $2T+W$. This contradicts the exact order $2T+W$ of that term, since $d_\ell$ is a nonzero constant. Hence $W>2T+4n$. [Quadratic and derivative argument](../../lean/QS/Proofs/LogPoleOrder.lean) · [Valuation comparisons](../../lean/QS/Proofs/LogPoleComparison.lean)

Each finite jet order is a multiple of twelve, and $T≥12$. The strict improvements therefore give level $n+1$. Induction forces $W>4n$ for every natural number $n$, contradicting the finite order of the nonzero element $w$. This replaces X127's separate positivity step for $w/t^2$ and weighted minimum with one induction. The same calculation applies at zero and positive thresholds. [Induction](../../lean/QS/Proofs/LogPoleInduction.lean) · [Assembly](../../lean/QS/Proofs/LogPoleExclusion.lean)

## Exact computation

The checker works in the quotient of the valuation ring by the ideal of elements above the target order. It discards a monomial only after its vanishing in that quotient has been justified. With two extra powers of $t$ cleared, any word carrying $t^2w$ as an explicit factor already vanishes at the row cutoff. Lean checks both denominator bounds and the retained words of every source block. It then substitutes the original chart letters and verifies the face polynomial in the quotient. The scaled field computation differentiates the full numerator of η before taking the cutoff. [Row checks](../../lean/QS/Proofs/LogPoleRowChecks.lean) · [Field checks](../../lean/QS/Proofs/LogPoleFieldChecks.lean)

The initial single-pass check of R3 exceeded the 3 GB share. Blocks of six frozen input chunks fit the same cap. The generator pins the frozen source hash. Regenerate with `swarm/sw run X129 lean/gen/log_pole_words.py`. The output SHA-256 is `cf29afa43d31ee9154478bd4e84fce0d9a7dce04f4f769b71914489c3fed78a4`. All emitted coefficients and codes fit below $2^{64}$ in absolute value. [Generator](../../lean/gen/log_pole_words.py) · [Literal lint](lint.txt)

## Scope and follow-up

I found no mathematical GAP and propose no change to a frozen statement. The local exclusion uses only triviality on complex constants from `IsPlace`, and only rows 0, 1 and 3 from row vanishing. A possible follow-up is to reuse `Truncate.zero_spec` and `ValuationCutoff.of_quotients` for another sparse chart comparison.

The sync wrapper reported a read-only Git index. Explicit Git commits recorded the proof and evidence on branch X129.
