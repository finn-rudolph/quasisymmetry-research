# M176 result: the surfaces' two non-algebraic steps in place form, and the K4 statement sheet

9 Dec 2026, 17:58-18:30. Files: `b400eeac_place.md` (problem 1), `K4_sheet.md` (problems 2-3), `scripts/`.

## 0. Most important first

1. **[b400eeac] restated without models, foliations or analysis, with a complete proof in the form (N) uses**
   (`b400eeac_place.md`, Theorem B_N): *at a place $\nu$ of a finite extension of $\mathbb C(S)$ extending the generic
   $t$-adic valuation of $\mathbb C(t,x)$, either $\nu(\ell)\ge0$ or $\nu(Dx)\le\nu(\ell)$* (entry II of M154's table does
   not occur), at all constants with $\delta\ne0$ ($h_F$ arbitrary). Proof in four steps:
   - **Lemma T** (new, ~25 lines, from M152 Lemma 0 only): there the exact shift of $D$ is $\min(\nu(\ell),\nu(Dx))$,
     and the place is transversal iff $\nu(\ell)<\nu(Dx)$. This is X84 l. 7's "scale by the logarithmic loss ...
     saturation transverse ... the same computation works downstairs", made exact, with no model.
   - **Lemma L, the formal leaf** (new, elementary): at a transversal place, $v=D/Dz$ is regular with $vz=1$, and
     $\Psi(f)=\sum_j\operatorname{res}(v^jf)\tau^j/j!$ is an order-preserving differential embedding
     $(F',D)\to(\kappa((\tau)),V\,d/d\tau)$ whose constant terms are the residues. Its coefficient field is the
     residue field: no point of the divisor is chosen, and $V\ne0$ automatically (this disposes of the X75
     referee's "precision for the formal version"). It is the leaf through the *generic* point of the divisor.
   - On this germ over $\bar\kappa$: cell (ii) of the curve classification (M137 family B, ACCEPTED; M158's fan;
     transfer to germs over an algebraically closed $K\supseteq\mathbb C$ argued in §4, CLAIM) and **Lemma A**, the
     arclength normal form redone in the seven chart variables (new: Kovalevskaya matrix of the chart field at the
     type-(ii) balance has characteristic polynomial $(\lambda+1)(\lambda-1)^3(\lambda-2)(\lambda-3)(\lambda-4)$, free of
     all constants; two engines of this lane), which puts the germ in M152's canonical chart.
   - **Lemma I** (exact): $[p^{-4}]R_1=-60v_1$ and, at $v_1=0$, a rational combination of first coefficients of $R_1$
     and the field residuals equals $2x_0^2-h_F$. Confirmed here in a second row form and engine (jet form at true
     jets: $\tfrac{41}{24}C[0]-\tfrac1{12}R_1[-3]-5(Da-D_a)[0]+\tfrac{41}{12}E[-1]$). With $x_0=X$ transcendental:
     contradiction.
   The general form (Theorem B: no place over $t=0$ of any finite extension of $\mathbb C(S)$, any dimension, is
   transversal) is the same argument with the germ forms of all curve leaves; it is [b400eeac] for all divisorial
   valuations (dictionary in `b400eeac_place.md` §1).
2. **[0d12eb98] 5(b3) is off (N)'s route** (the brief writer's reading, checked; `K4_sheet.md` §1). In fact all of
   X78 `logarithmic_unbounded.md` l. 39-68 is: at moving centre [e7997b82] covers $0<w<1$. (N) uses l. 7-37 only
   ($x$, $tz$ bounded; $1<w\le2$ excluded at transcendental $X$), at all constants with $\delta\ne0$.
3. **K4 statement sheet** (`K4_sheet.md` §2): ten statements in the frozen and K2 Lean objects with hypotheses,
   rows, inputs and hand steps; corrected node list (§3): **add [e7997b82]**; [1acb4528] at moving centre only;
   [0d12eb98] l. 7-37 only; **[d5aef20e] (Φ-form) not needed**; **[5dc10038] needed** in a weak form
   (a constant metric slope forces `trdegMod I ≤ 1`); M163 Theorem A needed for [1acb4528] ($H_{40..44}$) and
   M164's G ($H_{41}$).
4. **For K2** (status line 18:08): the restatement needs the type-(ii) curve statements in **germ form** (a
   $\mathbb C$-algebra map `ChartRing → LaurentSeries K`, $K$ algebraically closed, killing `J k`, with
   $\psi\circ D=V\,d/d\tau\circ\psi$): cell (ii) of `CurvePoleCells` (G1) and the first-coefficient statement (G2), or
   the germ form of `CurveNoPoleII`. `PlaceCurve` is the special case $\kappa=\mathbb C$ of the formal leaf (Lemma L),
   which proves it without completions.

No restatement failed.

## 1. Results and evidence

| Result | File | Evidence |
|---|---|---|
| Lemma T (exact shift over the generic point of the $(t,x)$-projection) | `b400eeac_place.md` §2 | proved (complete written proof), internally checked; inputs ACCEPTED (M152 REVIEW verdict 3) |
| Lemma L (formal leaf) and Corollary L′ (the germ) | §3 | proved, internally checked |
| Cell (ii) for germs | §4 | ACCEPTED for curves (M137 verdict 1); transfer to germs: CLAIM (reading: all decisions exact over $\mathbb Q$, no float or analytic step in M137's or M158's code, checked by grep) |
| Lemma A (chart arclength normal form) | §5; `scripts/chart_kovalevskaya.py` → `.txt` (sha256 96581830…7934), `scripts/kovalevskaya_fraction.py` → `.txt` (665d75e6…79b1) | proved, with an exact computation in two engines of this lane (internally checked) |
| Lemma I (first coefficients, $2x_0^2=h_F$) | §6; `brief/type_ii_check.py` rerun (`scripts/type_ii_check_rerun.txt`, 8e15abf5…bd15d); `scripts/type_ii_jetform.py` → `type_ii_jetform.txt` (5e2afcbe…b6), `_N6.txt` (cbc1bfe1…503c) | exact; ACCEPTED in Frenet form (X75 `alt2.md` l. 27-31); chart form and jet form internally checked (two engines, two row forms) |
| Theorem B_N | §6 | composition; proved modulo the cell (ii) transfer (CLAIM until refereed) |
| Theorem B (general) | §7 | composition with germ forms of the curve leaves; same transfer; CLAIM |
| [0d12eb98] reading | `K4_sheet.md` §1 | reading of ACCEPTED sources (X78 REVIEW addendum 2026-12-04 (second), M153 REVIEW l. 65-69, M154 REVIEW verdict 1) |
| K4 sheet and corrected node list | `K4_sheet.md` §2-3 | statements, not proofs; Lean-like sketches, not compiled |

Rows used by the new parts: $R_1$ and the field only (Lemma I), the field only (Lemma A), none (Lemmas T, L).
Place-lemma clauses K4 then needs: Lemma 0, E, S, G, R and the new formal leaf L. **Clause F (Taylor flow) is not
needed** on (N)'s route any more: its three users (5(a), 5(b)'s sub-square-root interval, C8) are all off the route
(M152 `lemma.md` §6, §8: [a5f03b8f] and [1acb4528] use E, G, R only). So K2's `PlaceTaylor` statement need not be
proved for (N).

## 2. What this says about the structure (graded: heuristic unless stated)

- Entry II is the transversal case of a trichotomy that is intrinsic at the generic $(t,x)$-prime (Lemma T, proved):
  $D$-regular, transversal, tangent with pole. The transversal case is "a curve germ in disguise": the formal leaf
  through the generic point of the divisor is a differential embedding into Laurent series over the residue field,
  so every curve-place statement that is proved by exact algebra over $\mathbb Q$ holds on it. The residue field
  only adds transcendental constants, and the first-coefficient identity $2x_0^2=h_F$ turns transcendence into a
  contradiction. This is why entry II needs four coefficients, not the type-(ii) exclusion.
- The analytic content of X75's proof (holomorphic disc, general point, convergence) was never used; what is used is
  Taylor expansion along the saturated field, which is algebra.
- The type-(ii) normal form (M152 REVIEW open question 1) is now one leaf-independent lemma in the chart (Lemma A);
  only the cell (ii) classification remains as a curve input. Its chart Kovalevskaya spectrum $-1,1,1,1,2,3,4$ has
  the three resonances at 1 that are the free data $x_0,w_0,v_1$ of M152's chart.

## 3. What failed, or is not done, with scope

- Nothing failed. Not done: an independent derivation of cell (ii) for germs (M152 REVIEW open question 1: from
  "$x$ bounded, $\ell$ unbounded" alone in the canonical chart); I rely on M137/M158 with the transfer reading.
- Lemma A and the jet-form Lemma I are this lane's own computations (two engines each, both reading the frozen row
  files): internally checked, not independent.
- The Lean-like signatures in the sheet are not compiled; names follow M174's `Places.lean` as of 18:05 (M174 is
  still running and may rename).

## 4. Unfinished runs; cluster requests

None. All computations finished (each under 2 s).

## 5. Next steps (with time and resources)

1. **Referee** `b400eeac_place.md` (Opus, 1-2 h, < 1 GB): Lemma T and L line by line; the transfer of cell (ii)
   to germs against M137 `engine.py`/`cells.py` or M158 `fan/`; rerun the four scripts; a third engine for the
   Kovalevskaya matrix (Singular, from `load.sing`).
2. **K2 follow-up** (Codex, 1-2 h): the germ definition `IsGerm`, `PlaceLeaf`, G1 and G2 (or germ `CurveNoPoleII`) as
   statements next to the curve ones; derive `PlaceCurve` from `PlaceLeaf`.
3. **K4 statements** (Codex, 4-6 h) from `K4_sheet.md` §2: 2.1-2.10.
4. Optional (Opus, 3 h): M152 REVIEW open question 1 for germs (cell (ii) from $x$ bounded, $\ell$ unbounded in the
   canonical chart, with symbolic $\nu(t)$, $\nu(V)$), which would remove the last curve input of Theorem B_N.
5. Graph (merge): [b400eeac] gets a place-form evidence entry (Theorem B_N, Theorem B; CLAIM until refereed);
   [0e11e0c0] (i)'s entry II cites Lemma T and Theorem B_N; [e7997b82] gets an edge into [0e11e0c0]'s closure (R
   block at moving centre) so that `closure.py` includes it.
