# M189 result · the analytic shortcut for Question 1

Lane's own work throughout: every grade below is **CLAIM, internally checked**, pending the referee.

## Most important

1. **The shortcut is correct.** For a real-analytic field in the setting of
   [9bf982ee](../../knowledge/graph/9bf982ee.md), a circular axis gives one rotation of the field **and of every
   supplied torus**. Complete proof in [proof.md](proof.md) §§1–4, about five pages, replacing X162 links 12–13
   (46 pages). Its only outside inputs are the action lemma [5a3f3149](../../knowledge/graph/5a3f3149.md) and the
   resonant-interval lemma [b018fce0](../../knowledge/graph/b018fce0.md). It does not use X154, X155, M180,
   [22ddbfcd](../../knowledge/graph/22ddbfcd.md) or [6102a54e](../../knowledge/graph/6102a54e.md), and it does not
   use Question 1 circularly.
2. **The first test undercounted what analyticity gives for circularity.** If one field line of the filling is not
   closed, the angular defect vanishes identically and the whole transport analysis (X162 links 7–11, overview
   group 4, nearly all of its 82 pages) is not needed. The analytic theorem is then about 126 pages against 246. If every
   line closes, group 4 stays and the count is about 205. ([proof.md §5.2](proof.md), §5.7.)
3. **The level-six test with zero remainder (group 3) is untouched.** I found no way around it. That part of the
   first test's assessment stands, as a statement about jet identities on an arc, not about all methods.

## Results

| Result | Evidence | File |
|---|---|---|
| **Referee verdict on the first test.** §3(c) correct after three repairs (wording of the resonant step; M180 item 6 replaceable; one missing line for $\ell\cap U=\emptyset$). §3(a) holds for local jet identities only; closure at P5 is open; nothing follows about all methods. The P5 script reproduces but checks two ODE identities of a formula taken from X151, no P5 row. | internally checked | [first_test.md](first_test.md) |
| **Theorem A.** Analytic $B$, circular axis ⇒ $[R,B]=0$ on $U$, $K=\pm R$ on $U$, every $S_s$ a torus of revolution, $(M,N)=\pm(1,0)$, defect zero, $\lambda$ a flux function at constant pressure. All ranks, flat labels, resonance on any set, closed lines, constant pressure. | CLAIM, complete proof | [proof.md §§1–4](proof.md) |
| **Theorem B.** Without a circle hypothesis: $M\iota=N$ on an interval ⇔ $B\cdot\nabla|B|^2\equiv0$ ⇔ $M\iota=N$ everywhere ⇔ $d|B|^2\wedge d(B\cdot\nabla|B|^2)\equiv0$; then the field is azimuthal and everything follows from b018fce0 applied to the whole filling. | CLAIM, complete proof | [proof.md §2](proof.md) |
| **Lemma F.** Smooth $B$, circular axis ⇒ $K-R$ and the defect are flat on the axis. Same content as X154 item 1, re-derived from the Lie derivative of the metric, with a new ending: three explicit coefficients (F5) instead of a flow-sweeping argument. | CLAIM, complete proof; identities **exact** | [proof.md §3](proof.md), [checks/check_formal.py](checks/check_formal.py), [output](checks/check_formal.txt) |
| **Corollary E.** A filling near the axis inside a larger connected analytic domain: the rotation commutes with $B$ on the whole domain and *every* compact exactly quasisymmetric torus anywhere in it, of any helicity, is a torus of revolution. | CLAIM, from Corollaries C and D | [proof.md §0](proof.md) |
| **Corollary D.** In a real-analytic field with $[R,B]=0$ and $dF\wedge dG\not\equiv0$, every compact exactly quasisymmetric torus is a torus of revolution; no filling and no density hypothesis. With dense lines its generator is $\pm R$. | CLAIM, complete proof | [proof.md §§0, 4](proof.md) |
| **§5.2.** Defect $h\not\equiv0$ ⇒ every line of $U$ closed with one rational transform. Hence: one non-closed line ⇒ $h\equiv0$ ⇒ only the last row of the X162 step-3 table occurs. In ranks zero and one, $h\equiv0$ always. | CLAIM, complete proof (uses M180 Lemma 3.2) | [proof.md §5.2](proof.md) |
| **§5.3.** $\operatorname{Hess}\Psi(\mathbf b,\mathbf b)\ne0$ on the axis ⇔ $dF\wedge dG\ne0$ on the axis; then $K=\pm(T/2\pi)\nabla F\times\nabla G$, $A$, $\Psi$, $h$ are real analytic near the axis. Covers every definite case. No flat remainder. | CLAIM, complete proof | [proof.md §5.3](proof.md) |
| **§5.4.** A flat primitive forces the azimuthal field. So flat-primitive branches concern only that field. | CLAIM, proof with one standard fact quoted (jets of return maps) | [proof.md §5.4](proof.md) |
| **§5.5.** The primitive is not flat along any curve through the axis, outside the azimuthal case (analytic return map, Łojasiewicz, period bound). So at rank one the remaining one-variable minimum has finite order: the flat residual minimum of X157 is empty for analytic fields. This removes a case, not pages: X157's slice argument is insensitive to the order. | CLAIM, complete proof; X157's set-up read in constant.md §§1–2 and its referee's summary only | [proof.md §5.5](proof.md) |

Exact checks, all exit 0 at 1 GB on cores 8–11, commands in the file headers:

- [check_formal.py](checks/check_formal.py), a few seconds: 23 identities (the rows of the Lie derivative, the
  cross-derivative identity, (F4) for $m\le8$, (F5) for $2\le m\le8$).
- [check_generic.py](checks/check_generic.py), 5 s: 12 identities ((F4) for $m\le6$ with generic higher-order
  terms in every series).
- [check_system.py](checks/check_system.py), 72 s: the whole induction step as one linear system without any hand
  reduction, exact over $\mathbb Q(i)$, $m=2,\dots,5$, at 8 parameter cases (random and special loci) times 4
  modes; Steps 1–3 for $m=1$. A check at sample parameters: it supports the proof, which covers all values.

## What this says about the structure of the problem

- **Proved here (CLAIM):** for analytic fields the last step is soft. Formal rotation at the axis plus the identity
  theorem gives the field symmetry; two analytic invariants $F=|B|^2$ and $G=B\cdot\nabla F$ then pin every
  quasisymmetric torus. The field conclusion and the torus conclusion are separate steps with separate inputs.
- **Proved here (CLAIM):** the condition that X154 needed for its unique-continuation estimate,
  $\operatorname{Hess}\Psi(\mathbf b,\mathbf b)\ne0$, is exactly independence of $F$ and $G$ on the axis.
- **Heuristic:** analyticity acts on the *case list* of the circularity proof, not on its core. It removes the
  resonant bands, flat primitives, flat remainders, and the mixed situation "rational plateau near the axis,
  irrational tori elsewhere". The core, constancy of curvature, torsion and tilt from the ten level-six rows with
  zero remainder, is a statement about finitely many Taylor coefficients and is the same for both classes.
- **Heuristic:** a nonzero defect on a field with all lines closed is consistent with everything except flatness
  of the metric (M180 REVIEW, "Rational band"). So any shorter exclusion of group 4 must use the Euclidean metric
  beyond $g(B,\cdot)$ and the volume.

## What failed, with scope

- **A conceptual replacement of the level-six algebra.** Not found. Tried: (i) treating $K$ as a solution of the
  overdetermined linear system $[K,B]=0$, $\mathcal L_KB^\flat=0$, $\operatorname{div}K=0$ and looking for a
  prolongation argument; it reduces to transport of the two trace-free transverse strain components along field
  lines and leads back to the near-axis rows. (ii) Using the analytic action near a definite axis; it makes the
  data convergent but the obstruction is formal. (iii) Checking whether the smooth proof contains a
  smooth-to-analytic reduction that would drop out: the algebraicity lemma
  [158f9204](../../knowledge/graph/158f9204.md) already works on analytic germs and its extension to smooth arcs
  is short, so nothing is saved. Scope: about an hour of thought, no computation. What might still work: an
  intrinsic argument on the tori (each has the commuting frame $B,K$; $K$ is an intrinsic Killing field of a torus
  iff $K|\nabla\Psi|=0$) combined with Gauss–Codazzi; I did not try it.
- **Excluding the all-lines-closed case softly.** Not found; see the last heuristic above.

## Unfinished runs and cluster requests

- No cluster request. No run is pending.
- Two runs of an earlier, slower form of check_generic.py were stopped by time limits (one with no output, one
  after passing $m\le4$), and one run of an earlier form of check_system.py was stopped at 540 s after passing
  $m\le3$. They are not results. The committed scripts are the faster forms and all finished with PASS.

## Not pursued, and next steps

1. **Referee first:** Lemma F and Theorem A, then §5.2. One to two hours for a referee.
2. **If accepted:** add Theorem A as the analytic form of the overview's §5 and note §5.2 in its §4. The overview
   and graph were not changed by this lane.
3. **Rewrite X156/X157 for analytic fields with $h\equiv0$** to measure the real saving in group 2. Half a day.
4. **Corollary D when $B\cdot K=0$ on the torus or $dF\wedge dG\equiv0$.** The first needs the normal density to be
   rotation invariant; the second is M180's rank-one situation. An hour or two.
5. **Round 24 use.** Corollary D and Theorem B(iv) are statements about single tori and about the pair $(F,G)$ in
   analytic fields; they may help the finitely-many-tori questions directly (which analytic fields have
   $dF\wedge dG\equiv0$?).

## Proposed statements for the graph, if the referee accepts

Not entered anywhere; the graph and the overview are unchanged.

> **Analytic angular fillings: circle to rotation.** In the filling of 9bf982ee with $B$ real analytic, a circular
> axis implies that the rotation $R$ about its normal line satisfies $[R,B]=0$ on $U$ and equals $\pm$ the
> quasisymmetry generator on $U$; every given torus is a torus of revolution and $(M,N)=\pm(1,0)$. All ranks, flat
> labels, resonance, closed lines, constant pressure. Depends on 5a3f3149 and b018fce0 only.
>
> **Analytic angular fillings: the resonant branch.** In the same filling, $M\iota=N$ on an interval iff
> $B\cdot\nabla|B|^2\equiv0$ iff $d|B|^2\wedge d(B\cdot\nabla|B|^2)\equiv0$; then $B=c\nabla\phi$ and the axis is
> a circle, with no near-axis input.
>
> **Analytic angular fillings: the defect.** In the same filling, a nonzero angular defect forces every field line
> of $U$ to close with one rational transform. If one line is not closed, the defect and the transported remainder
> vanish identically and circularity follows from X162 links 2–6.
>
> **Quasisymmetric tori of an analytic axisymmetric field.** If $[R,B]=0$ on a connected domain and
> $d|B|^2\wedge d(B\cdot\nabla|B|^2)\not\equiv0$, every compact exactly quasisymmetric torus in the domain is a torus
> of revolution.

## Source map

| Topic | Where |
|---|---|
| First test and its recommendation | [BRIEF_NOTES.md](BRIEF_NOTES.md), verdict in [first_test.md](first_test.md) |
| Action, axis, defect identities | [5a3f3149](../../knowledge/graph/5a3f3149.md), [X162 proof step 1](../X162/proof.md), [a2d18233](../../knowledge/graph/a2d18233.md); restated with proofs in proof.md §1 |
| Resonant interval | [b018fce0](../../knowledge/graph/b018fce0.md), [S6 §res](../../rounds/R22/strategy/strategy.tex#L648) |
| Formal rotation | [X154 circle.md](../X154/circle.md), [X154 REVIEW §1](../X154/REVIEW.md#L59); proof.md §3 |
| What the analytic step replaces | [X154 REVIEW items 2–7](../X154/REVIEW.md#L515), [X155](../X155/REVIEW.md), Q5 §§5c–d |
| Rank at most one in M180 (not used) | [M180 proof §4](../M180/proof.md#L206) |
| Continuation of closed lines | [M180 Lemma 3.2](../M180/proof.md#L163) |
| Circularity | [X162 proof steps 2–4](../X162/proof.md), [X162 REVIEW links 2–11](../X162/REVIEW.md#L17), overview §§3–4 |
| P5 arcs and closure | [3a5e47e5](../../knowledge/graph/3a5e47e5.md), [b99627ae](../../knowledge/graph/b99627ae.md), [b2332274](../../knowledge/graph/b2332274.md) |
