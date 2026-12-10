# X98 · K2 formal germs and K4 surfaces

**Done.** One definition (`IsGerm`), fifteen statements and two witnesses, all in the worktree `~/Code/mhd_wt/X98`
(branch X98). `lean/check.sh` passes (19:44, 32 s, `PASS`). Both witnesses are **proved**; every other `X.proof`
is `sorry`, as the brief asks. Memory: everything fitted in the 4 GB cap (resource record at the end).

The target is the chart statement (P3). At fixed complex constants with $\delta h_F\ne0$, a moving $D$-stable prime
containing the four-row differential ideal $J$ has transcendence degree different from two (`QS.NoSurface`). It is
one input to the frozen `QS.TCore`, which also excludes higher dimensions. The other statements are the leaves of the
K4 sheet's tree ([K4 sheet](../M176/K4_sheet.md) §2, with the [referee's corrections](../M176/REVIEW.md) §2) and the
composition `QS.NoSurfaceOfLeaves`.

**Careful tier** (the user, 9 Dec): `IsGerm` and `PlaceLeaf`. Their English text, with the witnesses, is one file,
[`lean/statements/PlaceLeaf.md`](../../lean/statements/PlaceLeaf.md) (the brief allows one file for both). Everything
else is light.

## 1. The statements

All names have prefix `QS.`. Files are relative to `lean/`; each statement `X` has `QS/Statements/X.lean` and
`QS/Proofs/X.lean` (`theorem X.proof : X := sorry`). The last column says why each is expected to be true and what
its proof lane must supply.

| Lean name | File | Source | Why expected, and what the proof lane must supply |
|---|---|---|---|
| `TStar.IsGerm` (definition, careful) | `QS/Defs/IsGerm.lean` | M176 [place form](../M176/b400eeac_place.md) §4 "Definition (germ)", M174 [germ notes](../M174/result.md) §9 | Definition. A complex algebra map into formal Laurent series kills all of $J$, intertwines $D$ on every chart function with $V\,d/d\tau$, has $V\ne0$ and sends $t$ to positive order. To build one from a place: compose the chart map, the formal leaf and the coefficient extension (see `NoTransversalTX`). |
| `PlaceLeaf` (careful) | `QS/Statements/PlaceLeaf.lean` | M176 place form §3 Lemma L, sheet §2.2, REVIEW §2 item 2 | ACCEPTED (REVIEW §1 item 2). Normalize $v=D/Dp$, which maps the valuation ring into itself by transversality; take the Taylor map $g\mapsto\sum_j\operatorname{res}(v^jg)/j!\,\tau^j$ on the valuation ring and extend to fractions. Needs the iterated Leibniz rule, $v^j(p^nu)\in\frac{n!}{(n-j)!}p^{n-j}u+p^{n-j+1}O$, and the extension from the valuation ring to $F$. |
| `GermCellII` (G1) | `QS/Statements/GermCellII.lean` | M176 place form §4, sheet §2.3 G1, [58f63063] | The M137 family-B faces and M158's fan leave $2\operatorname{ord}\ell+\operatorname{ord}t=0$, $t\ell^2\to-1$ and bounded spin. The **transfer to germs over an arbitrary algebraically closed $K$ is accepted in outline only** (REVIEW §1 item 5). Supply REVIEW §1 item 5's four missing points: the uniformizer with $\psi(k)=\tau^{-N}$, the symmetric Frenet section, the dilation, and the dictionary from the six section rows to the field identities and $R_0..R_3$. |
| `GermTypeIIFirst` (G2) | `QS/Statements/GermTypeIIFirst.lean` | M176 place form §§5–6 Lemmas A and I, sheet §2.3 G2, REVIEW §1 items 3–4 | Lemmas A and I are ACCEPTED (exact). Lemma A gives an arclength parameter and integral powers from the chart Kovalevskaya spectrum; in that chart the leading $R_1$ coefficient kills $v_1$ and the next coefficient identity gives $2X^2=h_F$. Supply the normal form, the exact identities, and that the constant term of $\psi(x)$ survives both parameter changes. |
| `PlaceShiftTX` | `QS/Statements/PlaceShiftTX.lean` | M176 §2 Lemma T, sheet §2.1 | ACCEPTED (REVIEW §1 item 1). The residue field is algebraic over $\mathbb C(X)$; a shift below both candidate values would kill both the residue derivation and the multiplier, contrary to exactness. Use frozen `PlaceShift`, `PlaceGraded`, that derivations vanish on algebraic extensions (char 0), and `Moving` to rule out both values infinite. |
| `NoTransversalTX` | `QS/Statements/NoTransversalTX.lean` | M176 §6 Theorem B_N, sheet §2.3 [b400eeac] | Accepted in outline (REVIEW §1 item 6, through G1). Lemma T gives transversality; compose `PlaceLeaf` with `toExt` and map coefficients into `AlgebraicClosure (ResField ν)`; G1 bounds $c-d$; G2 gives $2X^2=h_F$, contradicting `ResidueIndep` of $x$. Track orders and residues under both maps. |
| `RegularSlope` | `QS/Statements/RegularSlope.lean` | Sheet §2.4 [0d12eb98], [X78](../X78/logarithmic_unbounded.md) lines 7–37 | ACCEPTED (X78 REVIEW addendum, per sheet §1). The top $C_3$ monomial bounds $x$, level two bounds $tz$; the face eliminations above the square-root wall force algebraic $X$. Supply the regular-place congruences, the layer bookkeeping and the normalized face identities, including the endpoint $w=2$. |
| `RegularBoundedCentre` | `QS/Statements/RegularBoundedCentre.lean` | Sheet §2.5 [a5f03b8f], [X78](../X78/regular_center.md) | The leading field, X75's mixed cubic and the trace form reduce a varying centre to the transverse recursion through degree three. Verify the raw-to-chart dictionary at true jets and the congruences in $t^jO$. |
| `RegularSubwall` | `QS/Statements/RegularSubwall.lean` | Sheet §2.5 [e7997b82], [M154](../M154/subwall.md), REVIEW §2 item 1 | ACCEPTED exact (sheet §1). Parity bounds on the square-root cover give the even linear system and the first spin constraints. Supply the cover, face precision, the stratum ideal from $R_3..R_7$ (frozen `EightRowsAreFour` for $R_4..R_7$) and the elimination. The factor 16 between the $H_{40}$ and $R_3$ faces holds on this stratum only. |
| `RegularWallMoving` | `QS/Statements/RegularWallMoving.lean` | Sheet §2.6 [1acb4528], [X83](../X83/wall.md), varying-centre part | Polarized faces and a resultant split in the wall amplitude leave residual strata; at the surviving exceptional amplitude the transverse minor is a unit at transcendental $X$. Supply the square-root cover, the polarized row dictionary ($H_{40..44}=R_3..R_7$: `EightRowsAreFour`), the exceptional cases and the exact minor. |
| `NoSurfaceAlgCentre` | `QS/Statements/NoSurfaceAlgCentre.lean` | Sheet §2.7 [0e11e0c0] (ii),(iii), [X84](../X84/algebraic_centre.md), [M164](../M164/G_proof.md) | Supply hand lemma A0 ($c+d$ transcendental over $\mathbb C(t,x)$), a place over $c+d=\infty$, `OneSlopeSurface` at slope $\pm1$, the constant ratios $\pm i$, M164's four-row conic (with $H_{41}$ via `EightRowsAreFour`), the integration of the residue relation, and the transverse determinants. |
| `OneSlopeSurface` | `QS/Statements/OneSlopeSurface.lean` | Sheet §2.8 [5dc10038], [X73](../X73/one_slope.md), first half | ACCEPTED (first half, sheet §2.8). Constant $a$ puts $c$ in $\mathbb C(t)$ by level two; the nonzero resultant in curvature and logarithmic derivative bounds the transcendence degree. Transfer each step from solutions to identities in `FunctionField I`; swap to the other slope. |
| `NoLogPoleTX` | `QS/Statements/NoLogPoleTX.lean` | Sheet §2.9 [0e11e0c0] (i), [X84](../X84/slope_projection.md) lines 9–53 | By Lemma T the place is tangent with $\bar\partial X=\operatorname{lc}(Dx)$; the weighted residue equations exclude the pole, including the large-loss rescaling. Supply the minimizing layers, the row dictionary and X84's exact spin certificate. |
| `NoSurface` | `QS/Statements/NoSurface.lean` | Sheet §2.10, [0e11e0c0], (P3) of [N proof nodes](../../statements/N_proof_nodes.md) §5 | From `NoSurfaceOfLeaves` and its nine inputs. |
| `NoSurfaceOfLeaves` | `QS/Statements/NoSurfaceOfLeaves.lean` | Sheet §2.10 tree; precedent frozen `QS.TCurveOfLeaves` | The case split, which I checked: $t$ constant (`TConstCurv`); $x$ algebraic over $\mathbb C(t)$ (`NoSurfaceAlgCentre`); else a place of `FunctionField I` over the generic point of $\{t=0\}$ of the $(t,x)$-projection (Chevalley: the proof lane must construct it, with `IsPlace`); `PlaceShiftTX` gives $s=\min(\nu\ell,\nu Dx)$. If $s\ge0$: `HasShift` gives `IsDRegular`; `RegularSlope`; $\nu z\ge0$ with $\nu\ell\ge0$ bounds $c,d$ ($Dt=t(2(c+d-a)-\delta t)$ gives $c+d=a+(\delta t-\ell)/2$, and $z=2(c-d)+\delta t/2$), excluded by `RegularBoundedCentre`; $0<-2\nu z<\nu t$ by `RegularSubwall`; $\nu t+2\nu z=0$ by `RegularWallMoving`. If $s<0$: $\nu\ell<\nu Dx$ by `NoTransversalTX`, else `NoLogPoleTX`. |

Witnesses (careful tier):

| Lean name | File | Witness of | Status |
|---|---|---|---|
| `PlaceLeaf_witness` | `QS/Statements/PlaceLeaf_witness.lean`, proof `QS/Proofs/PlaceLeaf_witness.lean` (lemmas in `QS/Lib/LaurentDerivative.lean`) | `PlaceLeaf`'s hypotheses: on $\mathbb C((\tau))$ with $d/d\tau$, the order valuation is trivial on $\mathbb C^\times$, $\nu(\tau)=1$, and it is transversal at shift $s=-1$. | **proved** |
| `IsGerm_witness` | `QS/Statements/IsGerm_witness.lean`, proof `QS/Proofs/IsGerm_witness.lean`, data `QS/Data/GermOrbit.lean` (generator `gen/germ_orbit.py`) | `IsGerm` and every hypothesis of G2: at all fourteen constants zero, the scaling orbit $(t,c,d,a,u,v,\eta)=(-\tau^2/4,\tfrac1{2\tau},\tfrac1{2\tau},0,-\tfrac1\tau,-\tfrac1\tau,0)$ with $V=1$ is a complex germ with $x=c-d=0$, $\operatorname{ord}\ell=-1$, $2\operatorname{ord}\ell+\operatorname{ord}t=0$, $t\ell^2+1=0$ (M174 REVIEW §3, M176 REVIEW's positive control). | **proved** |

How `IsGerm_witness` is proved: every letter maps to a monomial $q\tau^e$. For each frozen 96-term block of each
row, the kernel checks that every term of nonzero value has the row's $\tau$-degree and that the rational block sums
equal the generated `blockSums`, which sum to 0. The field components are checked the same way to be
$e\,q\,\tau^{e-1}$, which gives $\psi\circ D=d/d\tau\circ\psi$ on the whole chart ring; so $\ker\psi$ is
$D$-stable and `J_le_iff_rows` (`QS/Proofs/TStarPrimes.lean`) gives $J\subseteq\ker\psi$. The data are only the
expected block sums and degrees: the proof recomputes each, so a wrong data file fails the build. The generator
reproduces the committed file (sha256 `12fd9126…166c4`, rerun 19:43).

G1 (light) has no witness: the zero-constant orbit violates its guard, and REVIEW §2 item 3 shows the guard cannot be
dropped from a germ exclusion.

## 2. Ambiguities and the readings chosen

**(C)** marks a reading that changes what the theorem says compared with the source.

1. **(C) Guard of `GermCellII` and `NoTransversalTX`: `k.dl * k.hF ≠ 0`,** as the brief decided (REVIEW §2 item 3,
   first option; the frozen `CurvePoleCells` has the same guard). The sources (M176 §4 cell (ii) for germs, Theorem
   B_N) need only $\delta\ne0$. Both Lean statements are therefore weaker than the sources; enough for (N), whose top
   node has the same guard.
2. **(C, harmless) `PlaceLeaf` states no uniqueness.** Lemma L says Ψ "extends uniquely" from its map on the
   valuation ring. The Lean states existence of Ψ with the listed properties. The properties determine Ψ anyway (the
   coefficients of $\Psi(g)$ are $\operatorname{res}(v^jg)/j!$ in characteristic 0), and no user needs uniqueness.
3. **`PlaceLeaf`'s hypotheses.** Only $\nu$ trivial on $\mathbb C^\times$ (REVIEW §2 item 2) besides transversality
   and $\nu(p)=1$; no `IsPlace`, no divisoriality, any field $F$ over $\mathbb C$ (in `Type`). This is the sheet's
   statement with the referee's missing hypothesis added. `ResField ν` has no `ℂ`-algebra instance, so "Ψ(c) = C c"
   is stated as: the image of each complex scalar is the constant series of the residue of that scalar (as an element
   of the valuation ring). $V=\Psi(Dp)$ is substituted, and its order $s+1$ is stated.
4. **`IsGerm`: $V\in K((\tau))^\times$ is `V ≠ 0`** (the same in a field). $K$ is any field with an algebra map from
   $\mathbb C$; algebraic closedness enters only G1 and G2. There is no dimension, convergence, density or
   chart-place condition: germs from surfaces and from curves both qualify (M174 §9: a germ is not a place).
5. **G1 is cell (ii) only, with the three consequences the surface proof uses.** The $x\to0$ branch relation
   $X=2h_FL$ of the full curve cell (M174 REVIEW edit 1, REVIEW §2 item 4) is not part of it. The full germ form of
   `CurvePoleCells` is not stated (the brief: "cell (ii) at least").
6. **G2 has no guard** (REVIEW §2 item 3: it holds on the zero-constant orbit) and assumes bounded $c-d$, as Lemma A
   does; G1 supplies it from bounded spin and positive order of $t$.
7. **`PlaceShiftTX`'s tangent alternative.** "The residue derivation is nonzero at $X$" is stated as: for every
   $p$ with $\nu(p)=1$ there are a valuation-ring lift $g$ of $x$ and graded data $(\bar\partial,\varphi)$ at the
   exact shift with $\bar\partial(\operatorname{res}g)\ne0$. `IsGraded` determines $\bar\partial$ on residues, so
   "there are" and "for the" agree. The shift is stated finite by an integer $s$ equal to the minimum (either value
   alone may be $+\infty$).
8. **GTX** (the sheet's "generic point of the $(t,x)$-projection"): `trdegMod I = 2`, `0 < val t`,
   `ResidueIndep ν ![x]`. Its polynomial test forces $\nu(x)=0$ and a residue transcendental over $\mathbb C$.
9. **Entry A** (`NoSurfaceAlgCentre`): a nonzero $P\in\mathbb C[T,X]$ with $P(t,x)\in I$. With $t$ nonconstant
   modulo the prime $I$ this is "$x$ algebraic over $\mathbb C(t)$".
10. **`OneSlopeSurface`** is the sheet's weak form: no `Moving`, no dimension hypothesis, guard $\delta\ne0$ only.
11. **Guards of the light leaves** follow the sheet: the product guard for entry A, the wall and the top node;
    $\delta\ne0$ alone for `RegularSlope`, `RegularBoundedCentre`, `RegularSubwall`, `NoLogPoleTX`,
    `OneSlopeSurface`; none for `PlaceShiftTX` and G2. Places may live on any finite extension `F'` of
    `FunctionField I`, with the induced derivation.
12. **`NoSurfaceOfLeaves`** takes the immediate case statements as inputs, the frozen `TConstCurv` included, as
    `TCurveOfLeaves` does. `PlaceLeaf`, G1, G2 and `OneSlopeSurface` enter through the case proofs, not as inputs.

**Junk values.** `orderTop 0 = ⊤`, so "bounded" (`0 ≤ ord`) and "positive order" keep their meaning when the spin,
the centre, $c-d$ or a row residual vanishes identically; every strict "< 0" forces a finite value; equalities to
integer valuations are finite. `2 •` is repeated addition in $\mathbb Z\cup\{+\infty\}$. $t,c,d$ are units of the
chart ring, so their images are nonzero. The derivative in `IsGerm` is `LaurentSeries.derivative K`, coefficientwise,
with $K$ constant. No division, root or subtraction in ℕ occurs in the statements.

**Fit with the users.** I checked that `NoTransversalTX` can be proved from `PlaceShiftTX`, `PlaceLeaf`, G1 and G2
as stated: `IsPlace` gives triviality on ℂ and a uniformizer; ord∘Ψ = ν turns every `val` hypothesis into an `ord`
hypothesis; the scalar clause of `PlaceLeaf` makes $\Psi\circ$`toExt` a ℂ-algebra map for the ℂ-algebra structure
$c\mapsto\operatorname{res}(c)$ on `ResField ν`; G1's bounded spin gives G2's bounded $c-d$; and `ResidueIndep` of $x$
with $P=2X^2-h_F$ contradicts G2. The proof lane must pass that algebra structure explicitly (G1 and G2 quantify over
`[Algebra ℂ K]`), since the repository forbids local instances. The case split of `NoSurfaceOfLeaves` is checked in
the table above; it needs the generic place (Chevalley), a proof step, not a hypothesis.

## 3. Not stated

- The existence of a place over the generic point of the $(t,x)$-projection and of a place over $c+d=\infty$
  (sheet §4, Chevalley's extension theorem): proof steps of `NoSurfaceOfLeaves` and `NoSurfaceAlgCentre`. Mathlib's
  support (`Valuation`, `ValuationSubring`, extension to finite extensions) is not checked here.
- Theorem B in its general form, the germ forms of all of `CurvePoleCells` and of `CurveNoPoleI/II/III`: not needed
  for (N) (sheet §2.3).
- The dictionary lemma raw Frenet rows ↔ chart rows (sheet §4, "one stated lemma, shared with K2"): not in this
  brief's list; most proof lanes above need it.
- Nothing was left out for lack of a Mathlib library: Laurent series, their derivative, `orderTop`, additive
  valuations, residue fields and `IsAlgClosed` are all there.

## 4. Resource record

- The first run (Codex) tried a whole-row kernel reduction of the orbit (up to 9,424 terms at once); it exceeded the
  4 GB scope (Lean exit 137). The block version now committed builds in 116 s at 1.55 GB peak RSS.
- `lean/check.sh` (all of `QS/`): 32 s, PASS, peak RSS 4.0 GiB as `/usr/bin/time` reports it (the largest single
  process, probably counting memory-mapped `.olean` files). It ran under the 4 GB cap and was not stopped.
