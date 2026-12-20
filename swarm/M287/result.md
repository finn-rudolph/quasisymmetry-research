# M287 · result

**Task.** Write Proposition A of M181 at nonzero pairing as the four `Visible` tests of
`Uniform.tests` in 34's Lean proof, as a step list; audit 34's high-mode files for $A(t_0)\ne0$;
estimate the cost. First (INBOX, 10:12): test the two ideas of M280's referee.

**Most important.** The step list exists ([proof.md](proof.md)) and Proposition A in 34's form is
much cheaper than M280 estimated: 34's `obs` is already the right slow coefficient, the slow factor
reuses 34's `Row.advance`/`Row.wronskian` verbatim after a rescaling, the first factor is a
ring-level lemma that already holds for every $A$, and 33 of the 63 high-mode files never see the
join. Nothing was built in Lean: the toolchain is not reachable from this lane.

## Results

| # | result | evidence | file |
|---|---|---|---|
| 1 | `obs = -J² I Δ det[q₀;q₁;q₂;q₃]` for every $A$; 34's slow system is M181 (20) | exact (computer algebra on random truncated series, 2–3 seeds), internally checked | [obs_identify.py](obs_identify.py) C1, C5 |
| 2 | At an isodynamic join of order $j$ with $A(t_0)\ne0$: $X^i\,\texttt{obs}\vert_S=0$ for $i<2j$ and $X^{2j}\texttt{obs}\vert_S=\binom{2j}{j}I^7J^6\Delta^7\,(3(DG)^2-2G\,D^2G-(2D\pi+\pi^2)G^2)$. This is M181 (A1). So 34's `obs` is the right coefficient; no replacement is needed | exact for $j=1,2$ on series in two variables with $[X,T]\ne0$ (with a negative control), and for one formal order parameter with $A_0=3/2$ and $A_0=0$; internally checked | [obs_order_j.py](obs_order_j.py), obs_identify.py C2 |
| 3 | Flux order and leading coefficient in the jet domain: ideals $Z_n$, maps $Y_n=p\circ X^n$, lemmas O0–O3 | proved on paper (short inductions), internally checked; consistent with the exact check 2 | [proof.md §2.2](proof.md) |
| 4 | Multiplying the row entries $s,w$ by $W=b^2$ turns the order-$j$ layer into 34's `Row.advance E (i/W) (E F)`, $E=W\,D$; the bracket is $-2u^2W^{-4}$ times the Schwarzian of $F$ in $\tau=\int b^{-2}dI$ | exact (sympy), internally checked | obs_identify.py C3, C4, C8, C9 |
| 5 | Step list for the four tests: setting `IsoJoin`; paths and traces P1–P10; facts V1–V7; geometry G1–G6 (Lemma 1, the tower, Lemma 2 by extrema); `Layer₀`; N1–N4 | CLAIM (M181's accepted proof rewritten against the Lean objects; statements of 34 read in the source, not built) | [proof.md §1–2](proof.md) |
| 6 | Audit: 33 of 63 `ZeroJoinHigh*` files (4,148 of 7,208 lines) do not import `ZeroJoinHighJoin` and mention none of the setting; `Uniform`, `Inputs`, `Sample`, `Rows`, `Reduction` and the source equations hold for every $A$; list of all readers of zero pairing and of strength variation | mechanical (import graph, search) plus reading; not a build | [audit.txt](audit.txt), [proof.md §3](proof.md) |
| 7 | Cost: 800–1,300 new Lean lines for order one, 250–400 more for all finite orders, 250–400 for the assembly; total about 1,300–2,100 against M280's 3,000–6,000 | heuristic (estimate per lemma from the sizes of 34's analogues) | [proof.md §4](proof.md) |
| 8 | Inbox test: neither the two-point elimination of $h$ nor zeros of $J$ as bad arcs gives a cheaper route | heuristic (leading-order analysis; two exact identities C7, C8) | [inbox_test.md](inbox_test.md) |

## Three things the next lanes need

1. **B4.4c lacks a hypothesis for the Lean route.** 34's `Join.path` gets the orbit of the action in
   the chart of the join from `HasAngularLeaves` at $t_0$ (`ZeroJoinHighPath.lean:98`); an
   isodynamic leaf has no primitive representation, so `IsRegularAngularAction.orbit` gives nothing
   there. B4.4c should take `IsFamilyTranslation` (its field `orbit t₀`), as `FrontierSetting` does.
2. **$a(t_0)\ne0$ is a lemma at nonzero pairing** (M181 §1), needed wherever 34 uses
   `speed_ne_zero`; its proof must not go through `turns` (circular), see proof.md A2.
3. **The order hypothesis must be transferred** from `HasFluxStrengthJet` (family time) to
   $X$-derivatives of $|B|^2$ along the reference normal (proof.md A3). Stated, not proved here.

## What this says about the structure (heuristic)

* At nonzero pairing the slow obstruction is the Schwarzian of one function $F_j$ of the meridian
  in the clock $\tau=\int b^{-2}dI$; at zero pairing the clock is $I$. The whole second factor is
  "a periodic function of a monotone clock is not Möbius unless constant" plus Lemma 2. The $\pi_0$
  term of M181 is the change of clock.
* The order $j$ enters only through the ideals $Z_j$ and one induction (analyticity of the flux
  jets along the join). Order one and order $j$ have the same proof.
* 34's second layer (shift by a constant, then order one) is special to joins where the strength
  varies; at an isodynamic join $F_*$ vanishes on the join and one layer suffices. So the
  isodynamic case is simpler than 34 in the slow factor, and simpler in the fast factor as well
  (no `depair`, no quartic).

## What failed, and scope

* **Lean check: not done.** `swarm/sw lean-pressure M287 …` exits 127 in this sandbox (`lake` not
  found). Scope: no statement of the step list is build-checked; reused statements were read in the
  source; cited line numbers of the High files were verified by search. The scratch file
  `lean-pressure/scratch/M287.lean` (copy in this directory) is ready for a lane with Lean. I could
  not delete it (the call was denied), so it is still there, untracked.
* **Two-point elimination** ([inbox_test.md §1](inbox_test.md)): fails as sketched because
  $r_h=A\,Xh$ is not small when $h$ is not. Shown: at leading order the corrected relation has three
  unknowns and its Wronskian is Proposition A's bracket. Might still work as a three-point version
  inside E1, for $j\ge2$ only; it would not save the geometry.
* **Bad arcs at zeros of $J$** ([inbox_test.md §2](inbox_test.md)): a scaling count, not a proof of
  impossibility. Shown: E1b's two tools leave the range $\Lambda^{-2/3}\ll d\ll\Lambda^{-1/2}$
  uncovered at a simple zero. A turning-point analysis of the fast block might close it.
* A3 (order transfer) and the proofs of G1, G2, G4 at the level of the frame lemmas were not
  expanded to Lean-ready detail.

## Unfinished runs, cluster

None. No cluster request.

## Not pursued; what I would do next

* Build check of the scratch file and of `Layer₀` + O0–O3 (ring-level, self-contained): half a day
  for a Lean lane; it would turn results 3–4 into proved statements.
* A3 written out (one page of mathematics, 150–300 Lean lines).
* The same step list for B4.4b (zero pairing, isodynamic, order one by M181 Lemma 3): most of §2
  applies with $A_0=0$ ($W$ is still $b^2$; `Path`, `Trace` as in 34); check C2 already covers
  $A_0=0$. One or two hours of mathematics.
* An independent referee for proof.md §2.3 (G4–G6) and §2.6; these carry the new arguments
  (extremum form of Lemma 2, the tower with explicit functions, the rescaled layer).
