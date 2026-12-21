# X330 proof review · 23H at ca20421ba18ce4b37734eb3b69927df4565c7284

**ACCEPTED for 23H from 19π.** [The implication](../../lean-pressure/QS/Proofs/HalfSpeedTest.lean#L141)
proves `QS.HalfSpeedTest_of : QS.ConicFifthSlots → QS.HalfSpeedTest`
with only `propext`, `Classical.choice` and `Quot.sound`. No new open lemma,
mathematical GAP, change to a frozen statement or new trust mechanism.

**Open on this revision.** The [wrapper](../../lean-pressure/QS/Proofs/HalfSpeedTest.lean#L152)
has one inherited dependency on `sorryAx`, the [19π stub](../../lean-pressure/QS/Proofs/ConicFifthSlots.lean#L9).
During review X333's separate job 33932252 passed at `3c65b53` with the
standard three axioms for `QS.ConicFifthSlots.proof` (log at
`7006ec2:rounds/R25/cluster_out/X333_proof/proof_33932252.txt`).
Its statement, D1–D4 and generated values match here. ORCH still needs to build
and check the wrapper on the combined revision before merge.

## From the actual rows to the four inputs

- I checked the five register hashes for [23H](../../lean-pressure/QS/Statements/HalfSpeedTest.lean),
  [19π](../../lean-pressure/QS/Statements/ConicFifthSlots.lean),
  [D1–D2](../../lean-pressure/QS/Defs/PressureConic.lean),
  [D3–D4](../../lean-pressure/QS/Defs/PressureFifthSlots.lean) and
  [the values](../../lean-pressure/QS/Defs/ConicFifthValues.lean).
  19π is applied at type 2 to the same arc, profiles and phases.
  Regularity and conic spin give infinitely many $K=k^2$ on the connected
  interval. Subtracting two expansions and using conic independence
  identifies both polynomials in each row. Thus [fifth_unique](../../lean-pressure/QS/Lib/ConicFifth.lean#L131)
  covers **every** supplied triple, including at a turn. In the shifted
  $C_{52}$ polynomial the tested coefficients have indices 12 and 14.
- [p5Rows](../../lean-pressure/QS/Lib/ConicSlots.lean#L81) uses the six
  P5 columns, including both phases of the $(3,1)$ mode. With $n=2ω$,
  $Q_m=(m-1)n C_{m0}$ and $η=-kDk/ω=-b$, the stored rows
  $(Q_2,Q_3,C_{32},Q_4,C_{42},C_{43})$ have factors
  $(3,12,48,60,120,90)K^{10}$. I checked these against the terminal
  multipliers and shifts in [checks2–4](../../lean-pressure/QS/Data/HalfSpeedLowerJets.lean).
  Division by the conic equation is checked by adding its multiple back.
  `Row.zero` extracts $[e,f]=[K^e η^f]$ at stored digits $(10+e,f)$.
  Below, a single index means $f=0$.
- I decoded the Lean lists independently in SymPy, selected the slots,
  solved successively over the rationals with symbolic variables and
  back-substituted. I matched every stored solve up to its clearing
  integer, then the twelve values and $q,c$ in [X324's type 2 calculation](../X324/chain_values.txt).
  I used the pivot order in [the generator](../../lean-pressure/gen/half_speed_pivots.py).

  | Variables | Slopes after earlier solves |
  |---|---|
  | $B_{11}, B_{02}, j_2, B_{12}$ | $8ω^2,-8ω^2,-1/2,-48ω^2$ |
  | $B_{20},\mathrm{pp},B_{30},I_4$ | $16ω^2/3,-2/3,16ω^2,-1$ |
  | $B_{04}, B_{22}, B_{40},\mathrm{pp2}$ | $-16ω/5,-12ω/5,-48ω^2,-6/5$ |

  The two odd slots reverse sign from [X324](../X324/chain_check.txt#L24).
  Only $ωω^{-1}=1$ is used in this elimination. $B_{13},B_{31},U$ do
  not occur in the selected slots or the numerator. Every occurrence
  of $B_{03}$ or $B_{21}$ there has a factor $B_{11}$, zero by the first
  pivot. In particular the numerator's only such term is
  $9936ω^3 B_{11}B_{21}$. Thus $B_{21},B_{13},B_{31},U,V,B_{03}$ all
  stayed free in the elimination. Compatibility still supplies $B_{03}=0$ to 19π.

Write $q=Q_4[-1]$, $c=C_{42}[0]$, $N=\mathrm{value}(\mathrm{coeffB})=60B$
at the fifth point. I checked the 22 coordinates of [fifthIndex](../../lean-pressure/QS/Lib/ConicFifth.lean#L27)
against both layouts, including $(V,U)\mapsto(8,7)$ and strength index
$20+6i+j$. The bound and injectivity in `eval_fifthPoly` protect the
digit move. Here are the leading terms of the [checked sums](../../lean-pressure/QS/Data/HalfSpeedPivots.lean#L451)
after undoing the row scales. Each difference reduced to zero exactly.

| Leading difference modulo pivots | Terms in M330's input |
|---|---:|
| $12\,\mathrm{rawQ}-12 Q_3[0]$ | 25 |
| $12\,\mathrm{rawM}-360ωc+240Aq$ | 55 |
| $12\,\mathrm{rawP}-60j_2q-96ω(j_2V)$ | 87 |
| $\mathrm{Breg}-24N$ | 6 |

The $V$ slopes of $q,c$ are $-8ω/5,-16A/15$ and $j_2$ is independent
of $V$. This gives exactly $10(3ωc-2Aq)$ and $5j_2 q|_{V=0}$.
[Arc.selected](../../lean-pressure/QS/Lib/ConicSlots.lean#L50) gives
$j_2V=0$ on both branches. In the absent branch the two mode equations
give $V(ξ^2+η^2)=0$ and $ξ^2+η^2=A^2-1>0$. The other branch gives
$j_2=0$. Also $24N=1440B$, with $B$ as in [NL1a §4](../X324/NL1a.md#4-consumers).
All four inputs use only the first five coordinates, where `base` and `pt1`
agree. The [application](../../lean-pressure/QS/Proofs/HalfSpeedTest.lean#L117)
supplies $A>1$, $ω\ne0$, then B, Q, M, P at one point to
[half_B_excluded](../../lean-pressure/QS/Proofs/HalfSpeedTestChain.lean).
No cancellation of $I_2$, a wave amplitude or shear is needed.

## Replays and proof evidence

- [Pivots.column and combine](../../lean-pressure/gen/conic_pivots.py#L85)
  account for the stored scale $D$ by pairing $D$ times the slot with
  the weight divided by $D$. The generator subtracts each weighted input
  from the target, divides by earlier equations and guards, checks for a
  zero remainder and clears denominators together. The
  one-source path uses the same operation. The existing kernel checks
  cover the actual products including carries. [consequence](../../lean-pressure/QS/Lib/ConicSlots.lean#L162)
  requires every listed zero and a nonzero leading integer.
  In a scratch output directory I replayed both X330 generators, X328's
  third-speed generator and X329's full-speed pivot generator with this
  library via `swarm/sw run X330`. Byte comparisons all passed.

  | Data | Compared with | SHA-256 prefix |
  |---|---|---|
  | HalfSpeedLowerJets | ca20421 | `2030bec3308a41b2` |
  | HalfSpeedPivots | ca20421 | `26802c4b0ebce23f` |
  | ThirdSpeedPivots | 462bfb9 | `dc343268faf7e899` |
  | FullSpeedPivots | c802791 | `90bee88df975ec6c` |

- I checked the [drivers](cluster/README.md) against the logs at
  `dee2d0a:rounds/R25/cluster_out/`. Jets 33932246 at `5f15a65` and
  proof 33932247 at `3fb3df7` both exited 0. The jets and recurrence inputs
  match here. The proof revision and reviewed tip have the identical
  `lean-pressure` tree `c2baabf7`. The three column checks and
  `Breg_check` use only `propext`. The implication and wrapper axiom
  lists agree with the verdict above.
- Local cached build on cores 14–15 with the 4 GiB cap passed.

  ```sh
  LEAN_NUM_THREADS=1 SW_MEM_GB=4 swarm/sw lean-pressure X330 lake build \
    QS.Lib.ConicFifth QS.Lib.PressureInputEqv QS.Proofs.HalfSpeedTestChain \
    QS.Proofs.ConicFifthSlots
  ```

  I printed axioms for `Arc.selected`, `p5Rows`, `Row.zero`, `consequence`,
  `Orbit.fifth_unique`, `eval_fifthPoly`, `four_ok`, `repT_eqv` and `half_B_excluded`
  (standard three), and the inherited stub. A local scratch replay retained
  Q₂ and all sixteen pivot and input checks (each only `propext`), with
  exactly `checks3`, `checks4` and 19π as premises for 23H. This passed
  also with M330 `b5c18c8`, whose four input definitions are byte-identical.
  I used the cluster evidence for the large reductions. No package audit
  or comparator in this lane.

## Simplification found in review

**Seven explicit solves suffice.** Keep the first seven through $B_{30}$
and use the other five slots directly. Set $r=C_{43}[0,1]$,
$s=C_{42}[1]$, $t=Q_4[1]$, $u=Q_4[0]$. Modulo the seven pivots and
the reciprocal relation I obtained

$$
\begin{aligned}
\mathrm{rawQ}&=Q_3[0]-4ωC_{32}[0],\\
\mathrm{rawM}&=10(3ωc-2Aq)-30Aωr+40Aωs-5u,\\
\mathrm{rawP}&=5j_2(q-6ωr-4ωs)+8ω(j_2V),\\
\mathrm{Breg}&=24N+480ω(t+3ωr+2ωs).
\end{aligned}
$$

Here $q,c,N$ are evaluated **before** the five omitted solves. The first
line cancels $I_4$. I obtained the remaining weights by matching the four
quartic coefficients against the rows $r,s,t,u$ (determinant $55296ω^4/125$).
Use the displayed weights directly in `column` and `combine`, keeping
the existing numerator and shear inputs. No matrix routine is needed
in the generator. All the same P5 rows are required.

I tested the changed generator and application in scratch. The pivot file
went from 16 to 11 checks and 1,928 to 946 literal coefficient pairs.
All eleven checks used only `propext`. The application had the same
premises and standard axioms as the local replay. Paired cached
`lake lean` runs used the same six rows, Q₂ check, imports, premises and
one Lean thread. Times include loading and printing axioms.

| Order | Wall s | User s | System s | Peak KiB |
|---|---:|---:|---:|---:|
| Current | 10.65 | 12.57 | 1.87 | 1,716,500 |
| Seven | 9.72 | 10.75 | 2.14 | 1,727,052 |
| Seven | 10.08 | 11.69 | 2.12 | 1,714,484 |
| Current | 10.94 | 12.78 | 2.09 | 1,723,608 |

I favor the seven solves for the shorter explanation and smaller tables.
The timing difference is small. This is an optional follow-up to the
accepted proof.

## Shared code and fourth shape

**Reuse X333's half shape in the joint build.** It is already required by
19π and retains the free correction and both phases before $B_{03}=0$.
Generalize [p5Rows](../../lean-pressure/QS/Lib/ConicSlots.lean#L81) just
before `hc4` with

```lean
{Y : TTab} (hY : RepT (vars d A w U V) J B (Pressure.shape d 4) Y)
```

Use $Y$ for all three fourth columns and `hY.mono` in the fourth
`rep_terminal`. Pass `repT_eqv (env h).guards (four_ok h) HalfShape.check`
at half speed. This transports the representation without requiring
literal equality. Import the shape in the generated jets, keeping the
library free of specific data imports. My conditional Lean test with
X333's actual table, the seven solves and this interface passed, including
against the updated M330 chain. Its extra premise is exactly the shape
check, and `checks4` uses the table.

I compared the two single-worker profiles in 33932246 and 33935684.
[shared.sh](cluster/shared.sh) checks both hashes and replaces only the
three occurrences of the fourth shape, including its literal table in
the profile. The six target rows, quotients and inputs agree.

| Columns | Type checking s | Wall s | User s | System s | Peak KiB |
|---|---:|---:|---:|---:|---:|
| Direct | 841 | 880.73 | 812.57 | 31.16 | 82,247,676 |
| Reuse | 247 | 338.08 | 260.19 | 7.11 | 21,844,336 |

This saves about 576 CPU seconds and 73% of the column peak on different
nodes. Job 33932251 separately checked the shape at `de4a00a` with
`propext` alone (707 s module, 738.50 s command, 73,103,240 KiB).
That cost remains and becomes a prerequisite of the columns. Whole-build
wall time is unmeasured. Regenerate jets and update the register and
calculation guide before checking any adopted changes on the combined tree.

- X329 and X330 already share identical `ConicSlots`, `ConicFifth`, `conic_lower.py`
  and `conic_pivots.py`. Keep X329's `tau` fix (half and third lists
  unchanged), X333's public `mono_remap` for FifthRecode and the extended
  generator here. After M330's split `ConicFifth` can narrow its
  `CertStep` import to `CertLayout`. A common `eval_below` specialization for the first
  five coordinates of `unitPoint` would cover 26C, 23H and 23F's rawF.
  Full speed can use `four_ok h` until separately measured with its shape.
  Its L combination has profile-dependent weights and the rawF adjustment.
  I would keep X329's explicit solves there.
- X328 can replace its private `Rows` and `rows` with `P5Rows` and
  `p5Rows h hp checks2 checks3 (four_ok h) checks4`. I tested this in
  scratch with the same direct elimination idea on 26C at `462bfb9`.
  Retain its seven cubic-or-lower solves and $j_2=0$. With $v=C_{42}[2]$
  and letters as above now at third speed, use
  $\mathrm{rawR}=7873200(q-4Aωv-2ωr-4ωs/3)$ and
  $\mathrm{rawS}=492075(u+4ω(15A^2+4)v/3+18Aωr-4ωc+4Aωs)$.
  These reduce 1,164 literal pairs to 651. After a cached build of
  `QS.Proofs.ThirdSpeedExclusionChain` and `QS.Statements.ThirdSpeedExclusion`,
  both checks passed with only `propext` and the application with the
  standard axioms given its two large column checks. This is a separate
  organizational suggestion. Neither experiment changes the reviewed sources.

Graph evidence for the targeted build

`Lean: QS.HalfSpeedTest_of, commit 3fb3df743aaa34aeab40c74276cbb524cd4dc738, check passed`
