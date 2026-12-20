STATUS 11:48 | now: finished; final sync | since last: final transcript rows_check.txt (205 exact checks pass, 19 min with --deep=3: Lemma G by brute force on rows 1-3; E1b Step 4 determinant added); row 4 not reached in 45 min | next: none (see result.md, next steps)

# M288 notes

Start 09:56 EST, deadline 13:56 EST (2026-12-20). Brief: [BRIEF.md](BRIEF.md). Result: [result.md](result.md).

## What was done

All results: exact, internally checked (my program; agreement with the referee's rows.py). Not
refereed. Nothing compiled in Lean.

| Result | File |
|---|---|
| Setting H1–H8 with sources in B4.5; bracket on all of R; what is not assumed | [rows_identities.md §1](rows_identities.md#1-the-setting) |
| Rows with forcing in abstract coefficients (A1–A5: Pe, Xe, Ps, (6), Pr, Pw), step lists, `linear_combination` certificates | [§2](rows_identities.md#2-layer-a-the-rows-with-forcing) |
| R.1–R.5 exactly: M_1, M_0, M_-1, M_-2, M_-3; m_W^(j); C_5..C_0; pivots; Lemma G; row orders | [§3](rows_identities.md#3-weights-r1r5-exactly) |
| R.6: L = TC_5 + C_5 M_0 + C_4 M_1, (F1), (F2), c_s, c_w, slow factor, E1b Steps 2–3 | [§4](rows_identities.md#4-r6-and-the-slow-factor-structurally) |
| Concrete values, K1–K8, sources (15), (16) | [§5](rows_identities.md#5-layer-k-the-concrete-coefficients) |
| (4) from the strain equations, chart and frame | [§6](rows_identities.md#6-layer-f-4-from-the-strain-equations) |
| (5), transverse D-degrees, E2b Step 3, j_1 = 7 | [§7](rows_identities.md#7-the-remaining-algebraic-inputs) |
| Dictionary to E1b and to 34's Lean | [§8](rows_identities.md#8-dictionary) |
| Program, 205 checks | [rows_check.py](rows_check.py), [rows_check.txt](rows_check.txt) |
| Lean draft, generated, uncompiled | [lean/FlatRows.lean](lean/FlatRows.lean) |

Run: `SW_TIMEOUT=2400 swarm/sw run M288 swarm/M288/rows_check.py --deep=3 --lean swarm/M288/lean/FlatRows.lean`
(19 min; `--deep` alone = rows 1–2, about 1 min; without `--deep` 10–20 s). `--deep=N` forms rows
2..N in full (Lemma G by brute force). Row 3 has 24,142 terms and takes 13–17 min; `--deep=4` did
not reach row 4 in 45 min (stopped by the limit, log deleted). Do not repeat without a faster
engine.

## How the program is built (for whoever continues)

* `class Alg`: a free differential setting. Rules for T, X, P on atoms; every other derivative is a
  new atom named by the operator word. P acts by rule on mode atoms and as T on the others.
* LAYER A: abstract names, hand formulas of §2 compared with the bracket computation; weights;
  R.6. LAYER K: `spec()` specializes abstract atoms to the concrete setting of rows.py. LAYER F:
  the strain equations by two routes. LAYER C: runs rows.py by `runpy` and compares its objects.
  LAYER L: certificates with `ci` an independent symbol; the Lean generator.
* `zero(ex, what)` exits with status 3 on a failed identity.

## Dead ends and corrections on the way

* Lean: `swarm/sw lean-pressure M288 lake env lean ...` → "failed to run command 'lake'". No
  toolchain reachable from the sandbox. Not worked around.
* In the chart route I first summed $v^k\partial_kG_0$ over all three coordinates with
  $\partial_\phi=D$. Wrong for the rotation-invariant metric; sum over $(m,\psi)$ only.
* rows.py's `Pw` keeps the source terms that come from `Xe` and `Xd` but drops those of `Ps`.
  Compare homogeneous parts; the kept source equals $A(a^s_eS_x+a^s_d\varphi_4+a^s_y\varphi_3)$.
* With $c^{-1}$ a separate symbol, (F1), (F2), $L_d$, $L_u$, $c_s$, null need a multiple of
  $cc^{-1}=1$; `ring` alone does not close them.
* I had written sizes for the `ring` problems of `Pw` and `constraint` from memory; the measured
  ones differ (constraint: goal 280 monomials, products 530, 102 atoms). The file has the measured
  ones.

## Next steps (not done)

1. Compile and time `lean/FlatRows.lean`; split `constraint` as 34 does if slow.
2. Choose the Lean route: generalize 34's `Rows` with forcing (needs a `Scale` instance for B4.5)
   or the unscaled `FlatRows` structures.
3. Lean instance of `Data` at the values of §5 (K1–K8).
4. Lemma G for general $i$ in Lean (or `stable` in 34's style).
