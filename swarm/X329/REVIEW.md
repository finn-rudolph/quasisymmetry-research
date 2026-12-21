# X329 proof review · 23F at 632c24168f65f731fa145dd8b03b8e6ef42ffa2f

**ACCEPTED for the implication from 19π.** [FullSpeedTest.lean](../../lean-pressure/QS/Proofs/FullSpeedTest.lean#L175)
proves `QS.FullSpeedTest_of : QS.ConicFifthSlots → QS.FullSpeedTest` with
only `propext`, `Classical.choice` and `Quot.sound`. No new open lemma,
mathematical GAP, trust mechanism or frozen statement change.

**Open at this revision.** The wrapper at line 186 applies that implication
to [`QS.ConicFifthSlots.proof`](../../lean-pressure/QS/Proofs/ConicFifthSlots.lean#L9).
This inherited 19π theorem is the sole source of `sorryAx` in the wrapper.
X333 owns it. ORCH should recheck the wrapper with 19π in the combined
revision before merge. I ran no package audit or comparator.

### Proof and certificate checks

- I compared [23F](../../lean-pressure/QS/Statements/FullSpeedTest.lean),
  [19π](../../lean-pressure/QS/Statements/ConicFifthSlots.lean), D1–D4 and the
  generated values with their register hashes and [NL1a §4](../X324/NL1a.md#4-consumers).
  The call at type 1 supplies precisely the same data, hypotheses, interval
  and phases. Subtracting representations gives a polynomial relation in
  $K,η$ on an infinite image. Conic independence identifies both polynomials
  in each of the three rows, so the result covers **every** supplied triple,
  even across turns. The positive odd $C_{53}$ sign in D3 uses $η=-b$.
- [`p5Rows`](../../lean-pressure/QS/Lib/ConicSlots.lean#L81) uses the six
  actual terminal columns of P5. The Q columns use $Q_m=(m-1)n C_{m0}$
  and transversality. I checked the order, shift and scales against
  `columnCheck` and `Row.zero`. For $Q_2,Q_3,C_{32},Q_4,C_{42},C_{43}$
  the stored rows are $K^{10}$ times the row times $3,12,24,60,60,180$,
  respectively. Slot $(e,b)$ selects $K^{e-10}η^b$ before the shift.
  The product of the conic equation with its quotient vanishes by
  `eval_face`. Each integer combination
  uses `checkSum_sound` via `consequence`, including carry checks and a
  nonzero leading integer. Only $A,ω$ need reciprocal guards here.
- I decoded the stored Lean lists independently in SymPy, selected those
  slots, solved their linear equations over the rationals with symbolic
  $A,ω,I_2,V$, and back-substituted. All fourteen values, $F,D$ and
  the four differences match [X324's type 1 values](../X324/chain_values.txt#L4)
  exactly. Odd slopes change sign from X324's $b$ convention. Compatibility
  supplies $B_{03}=0$. The early equations give $B_{11}=0$,
  $3ω B_{21}=U$, $U=0$ and $4(j_2+V)=ω(1-2AI_2^2)$.
  In the absent branch `Arc.selected` uses the pair (2,2) at full speed
  or (3,1) at half speed and $ξ^2+η^2=A^2-1>0$ to get $V=0$.
  Otherwise $j_2=0$. The two values of $V$ may coincide.
- **The two dropped solves are sound.** None of the seven used degree-four
  slots contains $B_{13}$ or $B_{31}$. In the actual normalized 19π
  values their entire contributions are
  $Aω^2B_{11}(-32B_{13}+48B_{31})$ in $H$ and
  $Aω^2B_{11}(104B_{13}/3+2B_{31})$ in $L$.
  So $B_{11}=0$ alone removes those terms. The $U,B_{21}$ equations
  are still useful for other terms. Both omitted strengths stayed free
  in my calculation.
- [`fifthIndex`](../../lean-pressure/QS/Lib/ConicFifth.lean#L27) sends
  the 22 coordinates in [`FifthValues.point`](../../lean-pressure/QS/Defs/ConicFifthValues.lean#L20)
  to `0,1,2,3,4,8,7,13,16,17,14,32,27,22,38,33,28,44,39,34,29,24`.
  This agrees with `base`, including $V,U$ in that order and
  $B_{ij}$ at $20+6i+j$. The bound excludes discarded high digits,
  injectivity prevents carries, and multiplication by one sorts the moved
  terms without changing evaluation. `arith_eval` matches the first six
  coordinates to `pt1`. The unmodified `rawF` uses only the first five.
- From the two pole slots I obtained
  $ω^2\,\mathrm{rawF}=2Q_4[-1]-A Q_4[-2]=6ω^2 F$, including $I_2=0$.
  In [the final three checks](../../lean-pressure/QS/Data/FullSpeedPivots.lean#L1373)
  put $S=\mathrm{slot}(pC42,10,0)=60 C_{42}[0]$,
  $N_H=270H$, $N_L=540L$. After the pivots the leading pairs are
  $8\,\mathrm{rawD}-4S$, $30\,\mathrm{Hreg}-N_H$ and
  $6\,\mathrm{L83}-4N_L$. I verified that adding `_m1 × rawF` to
  each gives zero, with the respective 5-, 7- and 18-term multipliers.
  This gives exactly $(30C_{42}[0],9H,360L)$ modulo $F$ before
  choosing $V$. [The chain](../../lean-pressure/QS/Proofs/FullSpeedTestChain.lean)
  excludes $I_2=0$ via `rawF_I0`, uses `H_rel` to prove `rawJ = 0`, then
  uses `L_rel` to pass from `L83` to `Lreg`. The fourth pole is retained
  until the needed zero is available.

### Shared chart and integration

Keep the [`tau` change](../../lean-pressure/QS/Lib/ConicChart.lean#L72).
The numerator over $d=s.\mathrm{den}$ is
$-dω k^{-2}+dI_2+(d-s.\mathrm{num})Aω$.
I checked the following by Lean definitional equality against the old
definition at `1ae6287`, also used by X330 `ee9733b` and X328 `9069157`.

| Speed | Denominator | Coefficients of $ω k^{-2}, I_2, Aω$ | Change |
|---|---:|---|---|
| full | 1 | −1, 1, 0 | omitted exactly the zero pair |
| half | 1 | −1, 1, −1 | identical list |
| third | 3 | −3, 3, −1 | identical list |

As a control I substituted the old table throughout `input`, `two`
and the degree-two terminal. The kernel evaluated the old full-speed
`columnCheck` to false and the new one to true. At half and third speed
`two` is definitionally unchanged. `rep_tau` proves the representation
for all speeds. X333 `ab597c7` already has this chart. Keep its public
`mono_remap` for `QS/Proofs/FifthRecode.lean` line 123 at that revision.

### Evidence checked

- I checked the drivers at `1751c77` and `572441c` against the revisions,
  targets and successful exits recorded in
  `475d1c1:rounds/R25/cluster_out/X329_jets/jets_33932244.txt` and
  `0572191:rounds/R25/cluster_out/X329_proof/proof_33932245.txt`.
  The jets at `80b662a` and their chart, recurrence and column sources
  match this revision. The proof at `572441c` has the same `QS/` and
  `gen/` trees as the reviewed tip. The logs show only `propext` for
  `checks2–4` and `inputH_check`, `inputL_check`, and the expected axiom
  lists for the implication and wrapper. I used the cluster evidence
  for the large jets (23,571,692 KiB peak for the build).
- Local cached build passed on cores 8–9 with a 4 GiB cap.

  ```sh
  LEAN_NUM_THREADS=1 SW_MEM_GB=4 swarm/sw lean-pressure X329 lake build QS.Lib.ConicChart QS.Lib.ConicFifth QS.Proofs.FullSpeedTestChain QS.Proofs.ConicFifthSlots
  ```

  Local `#print axioms` gave just the standard three for `rep_tau`,
  `Arc.selected`, `p5Rows`, `Row.zero`, `consequence`, `eval_fifthPoly`,
  `Orbit.fifth_unique` and `regular_tests_excluded`. The inherited 19π
  stub adds `sorryAx`. With the literal jet lists in scratch I also
  rechecked all 19 pivot and consequence proofs, each with `propext` only.
- Both [registered generators](../../lean-pressure/CALCULATIONS.md#23f-full-speed-with-a-quadratic-wave)
  reproduced their files byte for byte in a disposable copy. Omitting
  the zero in Python's `conic_lower.inputs` too gives identical outputs.
  The shared `conic_pivots.py` reproduces X328's and X330's pivot files
  at the revisions above. Substituting M330's conversion and pole files
  from `507efb1` also gives identical full-speed pivots.

### Simplification options

I would keep the present proof. The one easy consolidation is to use
`P5Rows` and `p5Rows h hp checks2 checks3 checks4` in X328 in place of its
private `Rows` and `rows`. X330 already does this. The identical four
late slot choices in the full and half generators can also be shared.
After M330's split, `ConicFifth` only needs `CertLayout` from `CertStep`.

I tested a smaller certificate in scratch. After the ten early solves,
use the four rows in `LATE` directly. Their coefficient matrix in
$(B_{04},B_{22},B_{40},\mathrm{pp2})$ has determinant $3456ω^4/125$.
Carry four unit vectors through elimination on these rows and each
target difference. Feed the resulting four weights to `Pivots.column`
and the residual quotient by `rawF` to `combine`. This replaces four
explicit solves by direct slot inputs in `late`, cutting 19 checks to
15 and 2,014 literal pairs to 1,522. Folding all fourteen solves into
five checks grew the data to 2,148 pairs. All three sets of checks
passed with only `propext`.

For comparison I used one scratch module per version, the same six
literal rows, the three column checks as explicit hypotheses and the
proof through `FullSpeedTest_of`. Both versions passed with standard
axioms using one Lean thread and cached `lake lean`. Timings include
imports. In order, wall/user/system seconds and peak KiB were

| Version | Wall | User | System | Peak KiB |
|---|---:|---:|---:|---:|
| current | 7.22 | 8.62 | 1.22 | 1,777,552 |
| direct | 7.58 | 8.42 | 1.43 | 1,847,532 |
| direct | 7.67 | 8.50 | 1.45 | 1,840,652 |
| current | 7.67 | 8.88 | 1.49 | 1,768,316 |

The smaller table gives no clear runtime gain and adds a second
elimination routine. It leaves the 300 s cluster jet computation untouched.

Graph evidence for the targeted build

`Lean: QS.FullSpeedTest_of, commit 572441ccb912b8aa1e5139d4c76efc21376a8592, check passed`
