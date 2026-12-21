# X328 proof review · 26C

**ACCEPTED at `88dc186b72318cb3b5f725d5aae982e2480ed980`.**
`QS.ThirdSpeedExclusion.proof` proves the frozen statement outright. No
new or inherited `sorry`, open lemma, mathematical GAP or change to a
frozen file. I recommend sharing `Conic.p5Rows` and taking the Jacobian
patch at a coordinated rebuild. Neither is needed for acceptance.

## What was checked

Lean: QS.ThirdSpeedExclusion.proof, commit 09e82f37ca4450252229b9e854b665c5793cf878, check passed

This is the targeted pressure check. The entire `lean-pressure` Git tree
is identical at that commit and the reviewed tip (`0edadf612699`).
I checked the committed drivers and the three successful job logs under
`rounds/R25/cluster_out/X328_{jets,proof,jac}` on `swarm` at `cad7f56`.

- **33932242** at `ba5dd32` built `ConicColumns` and `ThirdSpeedLowerJets`.
  The three kernel checks use only `propext`. The jets and their conic
  imports are unchanged in the proof archive. The jobs log records a
  donor log path correction to the staged jets driver. I could verify
  the Lean inputs, but did not have that exact staged script locally.
- **33932243** at `09e82f3` reused those builds and built `ConicSlots`,
  `ThirdSpeedExclusionChain`, `ThirdSpeedPivots` and `ThirdSpeedExclusion`.
  The logged axiom lists for `Row.zero`, `third_excluded` and the root
  contain exactly `propext`, `Classical.choice`, `Quot.sound`.
  `rawS_check` uses only `propext`. This is the unconditional build with
  M330 at `668cc93`.
- My cached `SW_MEM_GB=4 swarm/sw lean-pressure X328 lake build QS.Lib.ConicSlots QS.Statements.ThirdSpeedExclusion QS.Proofs.ThirdSpeedExclusionChain`
  passed. I used the cluster evidence for the large reductions. In
  scratch I also checked the application with X330's shared rows and
  revised M330 from `cad7f56`, retaining `checks2` and taking exactly
  `checks3` and `checks4` as explicit premises. All 15 pivot and residual
  checks plus `checks2` used only `propext`. The conic lemmas, shared
  `p5Rows`, arithmetic theorem and conditional root used the standard
  three. This rehearsal introduced no selection hypothesis.
- Both generators reproduced the registered bytes in a temporary
  directory (418,101 and 98,889 bytes). I checked the hashes of D1/D2,
  26C and both new tables. The 49-module project import closure including
  the root is disjoint from the 101 modules marked for retirement.

## From the hypotheses to the six rows

The [wrapper](../../lean-pressure/QS/Proofs/ThirdSpeedExclusion.lean)
discards activity. Its internal `excluded` takes the arc, nonemptiness,
preconnectedness and $j_2=0$. The arc is exactly regularity, D1 and D2
at the stated speed. `RegularOn` includes transport, with no selection
rule. In particular there is no `CompatibleOn`, `MovesOn`, condition on
the quartic amplitudes or use of $U^2+V^2>0$. The zero wave is covered.
Only the six terminal identities of P5 enter. The Riccati conjunct is unused.

- [Orbit](../../lean-pressure/QS/Lib/ConicOrbit.lean) gets
  $\xi=K-A,\ \eta=-kDk/\omega$ with spin $2\omega$. Constant $K$
  would force both coordinates to vanish, contradicting $A^2-1>0$.
  The continuous connected image is therefore infinite, even across
  turns. Squaring $p(K)+\eta q(K)=0$ gives the polynomial identity
  $p^2=(2AX-X^2-1)q^2$. Evaluation on negative reals forces both
  polynomials to vanish. No division by $Dk$ occurs.
- `source_ok` includes both phases of $(U+iV)(\xi+i\eta)^2$ in the
  radial source before reconstruction. `input_ok`, `two_ok` through
  `four_ok` and `rep_terminal` connect the tables to the actual shape
  and terminal. The representation permits a failed table, but
  `finalCheck` rejects failure and a zero denominator.
- [columnCheck](../../lean-pressure/QS/Lib/ConicColumns.lean) checks
  the digit recoding, degree at most one in $\eta$, and the carry
  bound for the conic multiple. Substituting $K=k^2,\ \eta=kz$ with
  $z=-Dk/\omega$ kills the factor $k^2+k^{-2}+z^2-2A$.
  `q_zero` uses $(m-1)n\ne0$. Multiplication by the integer scale
  and $K^{10}$ preserves zero. `Row.zero` extracts slot $(e+10,b)$
  for $K^e\eta^b$. Each `consequence` uses `checkSum_sound`, vanishing
  of the specified inputs and a nonzero integer multiplier. The only
  reciprocal guards in this elimination are for $A$ and $\omega$.

## Independent check of the free coefficient

X313's `Third` inherits $B_{03}=0$ from `swarm/X312/curl.py:38`.
Also, [X158's original forced source](../X158/conic.py) sets **both**
$j_2,j_4$ to zero. I reran X158's Cartesian recurrence over FLINT
rationals with its `Sources` constructor first retaining both shear
symbols, then setting only $j_2=0$. I decoded the six committed
polynomials independently of `conic_lower.py`. After removing the stated
scales, $K^e\eta^b$ contributes $(-1/\omega)^b$ to X158's
$k^{2e+b}(Dk)^b$ slot. All **80 slots, 2,405 terms** agreed before
specialization. No $j_4$ survived. Setting $j_2=0$ reproduced the
second run exactly.

With $B_{03}$ still symbolic, the full 16 pivots give
$B_{21}=B_{03},\ 2B_{13}=2B_{31}=B_{03},\ U=0,\ V=4\omega^3/243$.
I restarted from the unreduced rows and omitted the five solves.
Here is why this works for the 15 selected coefficients at $j_2=0$.

- $U,B_{13},B_{31}$ never occur. All dependence on $B_{03},B_{21}$
  vanishes at $B_{11}=0$, forced by the $\eta$ coefficient of $Q_2$.
- $B_{40}$ does occur. The solve for $\mathrm{pp}_2$ is independent
  of it and the solve for $B_{22}$ has slope 4 in $B_{40}$.
  Both selected $Q_4$ slots depend on these two strength coefficients
  only via $B_{22}-4B_{40}$. Thus no $B_{40}$ solve is required.

Both solves gave the following **exact integer polynomials** after
multiplying the indicated unscaled coefficients by the listed factors.
The four definitions are byte-identical between M330 in the proof and
the revised conversion on `swarm`.

| Input | Slot, with $b=0$ | Factor | Terms |
|---|---|---:|---:|
| `rawQ2` | $Q_2[-1]$ | 243 | 6 |
| `rawQ` | $Q_3[-1]$ | 3,645 | 20 |
| `rawR` | $Q_4[-1]$ | 7,873,200 | 35 |
| `rawS` | $Q_4[0]$ | 492,075 | 29 |

Lean uses those very definitions in the four sums. `below 5` and
`eval_below` transfer them to M330's point
$(A,A^{-1},\omega,\omega^{-1},I_2)$. The chain uses $A>1$ and
$\omega\ne0$ and ends at the nonvanishing $A^7(A^2-1)^2$.
The full Python solve is corroboration only.

## Simplifications for integration

**Share the row proof.** X329 at `c802791` and X330 at `ca20421`
have identical `ConicSlots`. Use X330's two-line private abbreviation
for `P5Rows d J A w U V pQ2 pQ3 pC32 pQ4 pC42 pC43` and
`have r := p5Rows h hp checks2 checks3 checks4`. This replaces the
private structure and its proof at lines 25–53. The separate
`Arc.selected` lemma is irrelevant here. If the common interface takes
a fourth shape witness for 23H, supply `four_ok h` for 26C. Keep X329's
full-speed `tau` fix, which leaves the third-speed list unchanged.

**Seven pivots suffice.** Keep the seven P4 solves as written. Write
$C_i=C_{42}[i,0]$, $T=C_{43}[0,1]$, with the unshifted, unscaled
$K,\eta$ conventions above. Eliminating the four quartic pivots
linearly gives the following identities modulo the P4 solves, $j_2=0$
and the two reciprocal relations.

$$
\begin{aligned}
\mathrm{rawR}/7873200 &=
 Q_4[-1]-4A\omega C_2-2\omega T-\tfrac43\omega C_1,\\
\mathrm{rawS}/492075 &=
 Q_4[0]+(20A^2+\tfrac{16}3)\omega C_2+18A\omega T
 -4\omega C_0+4A\omega C_1.
\end{aligned}
$$

I derived the weights from X158, then used X330's `Pivots.column` and
`Pivots.combine` with these weights times the respective factors.
This skips the explicit solves for $V,B_{04},\mathrm{pp}_2,B_{22}$
while retaining the same rows. A single lemma can prove that all four
inputs vanish, eliminating `Lower` and the handoff to `upper`.
The generated pivot module was about 57 KB versus 99 KB.

A six-pivot version solves for $B_{30}$ from
$Q_3[0]-\tfrac83\omega C_{32}[0,0]$ after the first five solves.
Its $B_{30}$ coefficient is $-160A\omega^2/9$ and $I_4$ drops out.
This gave about 54 KB. I favor seven for the existing single-slot
`solve` interface and the direct correspondence with X158 through P4.
Both scratch variants passed Lean with the same two explicit premises
as above. The new `rawR_check`, `rawS_check` and the six-pivot variant's
`solveB30_check` used only `propext`. These are optional changes to
the small elimination stage. Neither reduces the expensive jet check.

## Jacobian cutoff and timing

**Adopt [jac.patch](cluster/jac.patch) at a coordinated rebuild.**
Only degree $m-1$ of the Jacobian enters `bfO`. For
$1\le m\le n$, $k=\max(1,m-1)$ satisfies $1\le k\le n$.
This preserves `InsOk.mono` even at $m=1$. `rep_jac` still receives
the shape through $k+1$ for the derivatives. I applied the exact patch
to a scratch copy and checked `rep_bf` and `rep_row` with the standard
three axioms. Recomputing with the reduced cutoff in Python left every
row, quotient and scale unchanged.

The [driver](cluster/jac.sh) at `5d8a6ff` changes the recurrence in
scratch and rechecks the same six columns from `ba5dd32`. Compare the
two single-threaded **profile replays**, each with two allocated cores
and 192 GiB reserved.

| Job | Node | Type checking s | Wall s | CPU user + system s | Peak KiB |
|---|---|---:|---:|---:|---:|
| 33932242 original | 1295 | ≈1,110 | 1,123.71 | 1,078.78 + 32.72 | 99,915,468 |
| 33935235 patched | 1298 | 623 | 713.07 | 615.52 + 14.67 | 61,743,892 |

This is about 44% less type checking, 37% less wall time and 38% less
command peak memory. Different nodes and import costs limit precision.
The original 1,406.92 s Lake build and the batch peaks include other
work. The benchmark establishes a local gain on these columns. It does
not measure package build time.

**Remaining work.** No proof obligation remains for 26C at this revision.
ORCH owns the combined build and audit with revised M330 and shared
libraries. I confirmed 2,138 modules in the reverse import closure of
`PressureInputShape` including itself at this tip. Recheck affected
callers if adopting the cutoff. Regenerate and recheck the pivots if
taking the shorter identities. No package audit or comparator was run here.
