# K4 statement sheet: the surface nodes on (N)'s route, in the Lean objects

M176, 9 Dec 2026. Objects: frozen `QS.Defs.TStarChart` (`ChartRing`, `coord`), `TStarSystem` (`D k`, `row k j`
for $R_0..R_3$, `J k`), `TStarPrimes` (`IsDStable`, `Moving`, `ConstMod`, `trdegMod`); running K2 (M174, worktree
`~/Code/mhd_wt/M174`) `QS.Defs.Places` (`FunctionField I`, `toFF`, `toExt`, `IsInduced`, `xMean`, `ell`, `sigma`,
`spin`, `ResidueIndep`, `IsPlace`, `HasShift`, `IsExactShift`, `IsTransversal`, `IsDRegular`, `IsGraded`, `ResField`,
`resMap`, `LiesOver`) and K2's `CurvePoleCells`, `CurveNoPoleII`, `PlaceCurve`, `TConstCurv`. Signatures below are
Lean-like sketches in those names, not compiled. Throughout: `val f := ν (toExt I F' f)` for `f : ChartRing`;
`t := coord .t`, `x := xMean k`, `l := ell k`, `z := spin k`; $\beta=-\delta/2$.

"Common context" (CC) of a place statement:
`k : Constants ℂ`, `I : Ideal ChartRing`, `I.IsPrime`, `J k ≤ I`, `IsDStable k I`, `Moving k I`; a field `F'` with
`[Algebra ℂ F'] [Algebra (FunctionField I) F'] [IsScalarTower ℂ (FunctionField I) F'] [Module.Finite (FunctionField I) F']`,
`δ : Derivation ℂ F' F'` with `IsInduced k I δ`; `ν : AddValuation F' (WithTop ℤ)` with `IsPlace ν`. "Over the
generic point of the $(t,x)$-projection" (GTX): `trdegMod I = 2`, `0 < val t` and `ResidueIndep ν ![toExt I F' x]`
(this is equivalent to $\nu|_{\mathbb C(t,x)}=\nu(t)\cdot\nu_0$, $\nu_0$ the $t$-adic valuation: for $P=t^mQ$ with
$Q(0,x)\ne0$, $\nu(Q)=0$ because its residue $Q(0,X)\ne0$).

## 1. [0d12eb98] 5(b3): off the route (the brief writer's reading, checked)

- X78 `logarithmic_unbounded.md` l. 39-68 ("The sub-square-root interval", $0<w<1$) has three parts: l. 41-47
  (leading equations and $L=2X$ through the Taylor flow of `bounded_speed_divisor.md`, clause F), l. 49 (constant
  $X$: the speed-two Taylor proof) and l. 51-68 (varying $X$: integration in $q$, the embedding of a countably
  generated field in $\mathbb C$, analytic continuation to $q=0$, a regular singular point). Only l. 51-68 is
  5(b3); l. 41-49 are F-dependent too.
- For (N), [1acb4528] and [0d12eb98] enter only through [0e11e0c0] (i), at the generic prime over $t=0$ of the
  $(t,x)$-projection, where the residue $X$ of $x$ is transcendental (M153 REVIEW l. 65-69, accepted in outline; the
  note on [1acb4528] in the graph). There the sub-square-root interval at moving centre is [e7997b82] (M154
  `subwall.md`, ACCEPTED exact, all $h_F$, any dimension; its hypothesis "$X\notin\mathbb C$" holds). So all of
  l. 39-68 is off the route, the constant-centre parts (5(a) `bounded_speed_divisor.md`, l. 49, C8
  `stationary_wall.md`) too.
- X83 `wall.md` l. 5 takes from 5(b) only "$Z=Tz$ a unit, $x,\ell$ bounded" and excludes constant centre by C8; at
  moving centre the first comes from X78 l. 7-37 with [a5f03b8f] ($w\le0$) and [e7997b82] ($0<w<1$), and C8 is void.
- **What (N) uses of [0d12eb98]:** X78 `logarithmic_unbounded.md` l. 7-37 (ACCEPTED in X78 REVIEW addendum
  2026-12-04 (second)): at a $D$-regular place over $t=0$, $x$ is bounded (l. 9: the top monomial $-T^{-6}x^6/4$ of
  $C_3$, every $h_F$) and $tz$ is bounded (level two), so $w\le2$; and $1<w\le2$ is impossible when $X\notin\mathbb C$
  (l. 30-35: the $P_3$ face forces $X$ algebraic over $\mathbb C$; l. 37: $w=2$ at every $h$). All constants with
  $\delta\ne0$; no Taylor flow, no logs. Statement 2.4 below.

## 2. The route and the nodes

(P3) at $\delta h_F\ne0$: a moving $D$-stable prime $I\supseteq J$ has `trdegMod I ≠ 2`. Tree (each leaf a node below):

```
trdeg 2
├─ t constant on S ─────────────────────────────── TConstCurv [90f798f4] (K2; exists)
├─ x algebraic over C(t) (entry A) ─────────────── 2.7 NoSurfaceAlgCentre [0e11e0c0](ii),(iii)
│    ├─ s = c+d transcendental over C(t,x) ──────── 2.7 hand lemma
│    ├─ x ± βt constant (f = ±1) ───────────────── 2.8 OneSlopeSurface [5dc10038]
│    └─ prime over s = ∞: constant ratio, conic (1) by M164's four-row elimination, first transverse layer
└─ t, x independent: place ν over the generic point of {t=0} of the (t,x)-projection (exists: Chevalley)
     ├─ exact shift = min(ν ℓ, ν Dx) ─────────────── 2.1 PlaceShiftTX (Lemma T, M176)
     ├─ R: D-regular ──────────────────────────────── 2.4-2.6: x, tz bounded; w ≤ 1 [0d12eb98]_N
     │    ├─ w ≤ 0 (c, d bounded) ─────────────────── 2.5 [a5f03b8f]
     │    ├─ 0 < w < 1 ────────────────────────────── 2.5 [e7997b82]
     │    └─ w = 1 ────────────────────────────────── 2.6 [1acb4528]_N (X83, varying centre)
     ├─ II: transversal, ν ℓ < 0 ─────────────────── 2.3 NoTransversalTX = [b400eeac]_N (M176 Theorem B_N)
     │                                                  via 2.2 PlaceLeaf + germ statements G1, G2 (K2)
     └─ Lo: ν Dx ≤ ν ℓ, ν Dx < 0 ─────────────────── 2.9 [0e11e0c0](i) weighted residue (X84 l. 9-53)
```

### 2.1 `PlaceShiftTX` (M176 Lemma T; new)
- **Statement.** CC, GTX. Then `IsExactShift ν δ s` for `s = min (val l) (val (D k x))` (finite), and
  `val l < val (D k x) → IsTransversal ν δ (val l)`; `val (D k x) ≤ val l →` the residue derivation is nonzero at `X`.
- **Hypotheses/guards:** none on the constants; `Moving` gives finiteness. Rows: none.
- **Inputs:** M152 Lemma 0 (a), (b) and existence of a shift (ACCEPTED; K2's `PlaceGraded`, `PlaceShift`);
  derivations vanish on algebraic extensions (char 0).
- **Hand steps:** none beyond the proof in `b400eeac_place.md` §2 (about 25 lines).

### 2.2 `PlaceLeaf` (M176 Lemma L; new; general, no chart)
- **Statement.** For a field `F'` over ℂ, `δ : Derivation ℂ F' F'`, `ν` a valuation with `IsTransversal ν δ s` and
  `p` with `ν p = 1`: there are `Ψ : F' →+* LaurentSeries (ResField ν)` and `V` with `Ψ (algebraMap ℂ F' c) = C c`,
  `Ψ p = single 1 1`, `(Ψ f).orderTop = ν f`, constant coefficient of `Ψ g` = `resMap ν g` for `g` in the valuation ring,
  and `Ψ (δ f) = V * derivative (Ψ f)`, `V = Ψ (δ p)`.
- **Inputs:** the Leibniz rule. **Remark for K2:** `PlaceCurve` is the case `ResField ν ≅ ℂ` (a curve place is
  transversal, M146 Fact 1): the same construction proves it without completions (dense image: $\Psi(z)=\tau$).

### 2.3 `NoTransversalTX` = [b400eeac] in the form (N) uses (M176 Theorem B_N)
- **Statement.** `k.dl ≠ 0`, CC, GTX, `val l < 0`, `val l < val (D k x)` → `False`.
- **Rows:** $R_1$ and the field (identity 2X² = h_F), plus whatever K2's cell (ii) uses.
- **Inputs:** 2.1, 2.2, and on the germ $\psi=\Psi\circ$`toExt` over `AlgebraicClosure (ResField ν)`:
  - **G1 `GermCellII`** (K2, germ form of `CurvePoleCells` case (ii); M137 family B ACCEPTED, M158 fan): `IsAlgClosed K`,
    germ `ψ` (def below), `0 ≤ ord ψ x`, `ord ψ l < 0` → `2 • ord ψ l + ord ψ t = 0 ∧ 0 < ord ψ (t*l^2+1) ∧ 0 ≤ ord ψ z`.
  - **G2 `GermTypeIIFirst`** (M176 Lemma A + Lemma I; Lemma I exact in two row forms: chart form, and jet form at
    true jets, `scripts/type_ii_jetform.txt`): `IsAlgClosed K`, germ `ψ`, `0 ≤ ord ψ x`, `0 ≤ ord ψ (c - d)`,
    `ord ψ l < 0`, `2 • ord ψ l + ord ψ t = 0`, `0 < ord ψ (t*l^2+1)` → `2 * (coeff 0 (ψ x))^2 = algebraMap ℂ K k.hF`.
    Alternatively the germ form of K2's `CurveNoPoleII` (conclusion `False`, M152 `curve_ii_full.json`), stronger and
    heavier; for (N) G2 suffices.
  - Germ: `IsGerm k ψ V :⇔ ψ : ChartRing →ₐ[ℂ] LaurentSeries K`, `∀ f ∈ J k, ψ f = 0`,
    `∀ f, ψ (D k f) = V * derivative (ψ f)`, `V ≠ 0`, `0 < (ψ t).orderTop`.
- **Hand steps:** the transfer of G1 from curves to germs (`b400eeac_place.md` §4); Lemma A's formal arclength
  (§5, one exact computation); the order bookkeeping $\operatorname{ord}\psi=\nu$.
- **General form** (Theorem B, not needed for (N)): CC, `0 < val t`, `¬ ConstMod I t` → `¬ ∃ s, IsTransversal ν δ s`;
  needs the germ forms of all of `CurvePoleCells`, `CurveNoPoleI/II/III`.

### 2.4 `RegularSlope` = [0d12eb98] in the part (N) uses (X78 l. 7-37)
- **Statement.** `k.dl ≠ 0`, CC, `0 < val t`, `IsDRegular ν δ` → `0 ≤ val x ∧ 0 ≤ val (t * z)`; and if moreover
  `ResidueIndep ν ![toExt I F' x]` then `0 ≤ val t + 2 • val z` (spin order $w\le1$).
- **Rows:** $C_3$ (= $D(u)-D_u$, an identity in `ChartRing`), $W_{11}$ (= $D(\eta)-D_\eta$, identity), $W_{30},W_{31}$
  (combinations of $R_1,R_2$, X88's normalization), level two (`D_a`). Four rows suffice.
- **Inputs:** clause R (congruences at a $D$-regular place); X78's faces `logarithmic_faces.txt` (ACCEPTED).
- **Hand steps:** the face/layer bookkeeping of l. 13-18 (layers $(i,j)$), the elimination l. 20-37.

### 2.5 [a5f03b8f] and [e7997b82] (the $D$-regular block below the wall)
- **[a5f03b8f] `RegularBoundedCentre`.** `k.dl ≠ 0`, CC, `0 < val t`, `IsDRegular ν δ`, `0 ≤ val (coord .c)`,
  `0 ≤ val (coord .d)` → `∃ c : ℂ, 0 < val (x - algebraMap ℂ ChartRing c)`. All $h_F$, all ramification and residue
  dimensions. Rows: $C_3$ leading form, X75's mixed cubic = lowest $t$-coefficient of $R_2-R_1/t$ at the true jets
  (M152 REVIEW verdict 5), trace form, $W_{30}$ through $t^3$ (X78 `regular_center.md`). For (N) used with GTX (the
  conclusion contradicts `ResidueIndep`).
- **[e7997b82] `RegularSubwall`.** `k.dl ≠ 0`, CC, `0 < val t`, `IsDRegular ν δ`, `ResidueIndep ν ![toExt I F' x]`,
  `val z < 0`, `0 < val (t * z^2)` → `False`. All $h_F$, any dimension. Rows (M154 REVIEW verdict 1): $C_3=8E_1$
  (field), $E_2$ ($D_\eta$, field), $H_{30}=\tfrac43R_0$, $H_{40}=16R_3$, the $R_1$ face and $R_1-tR_2$ (the $W_{31}$
  analogue); faces are read on the cover $T=\sqrt t$ (clause E, hand step). Four rows suffice. **Add to `plan.md` K4** (missing there: the graph links it to
  [0d12eb98] by a note only).

### 2.6 [1acb4528] at moving centre (X83 `wall.md`, varying-centre part)
- **Statement `RegularWallMoving`.** `k.dl * k.hF ≠ 0`, CC, `0 < val t`, `IsDRegular ν δ`,
  `ResidueIndep ν ![toExt I F' x]`, `val t + 2 • val z = 0` → `False`.
- **Rows:** the thirteen polarized faces $C_3,W_{11},W_{30},W_{31},H_{30..33},H_{40..44}$
  (`swarm/X83/brief/vwall_faces.py`): $H_{40..44}$ are $R_3..R_7$ (NPN dictionary), so **M163 Theorem A (C2) is
  needed**; $H_{30..33}$ are level-4 conditions (field and $R_0$; dictionary hand step).
- **Inputs:** 2.4 (x, ℓ bounded; $w=1$ means $Z$ a unit), cover by $T=\sqrt t$ (clause E). C8 and constant centre:
  not needed (residue transcendental). The graph statement of [1acb4528] (all centres) is more than (N) uses.

### 2.7 `NoSurfaceAlgCentre` = [0e11e0c0] (ii), (iii) (entry A)
- **Statement.** `k.dl * k.hF ≠ 0` (the argument holds at all $h_F$, graph note), `I.IsPrime`, `J k ≤ I`,
  `IsDStable k I`, `Moving k I`, `trdegMod I = 2`, `¬ ConstMod I t`,
  `∃ P : MvPolynomial (Fin 2) ℂ, P ≠ 0 ∧ MvPolynomial.aeval ![t, x] P ∈ I` → `False`.
- **Hand lemma (A0).** Then $s=c+d$ is transcendental over $L=\mathbb C(t,x)$: otherwise $t,a,c,d$ lie in the
  algebraic closure $F_0$ of $\mathbb C(t)$ in $F$ ($y=c-d$ from the slope relation), $F_0$ is $D$-stable as
  $Dt\in F_0$ ($D\beta=-g^D(\beta)/g'(\beta)$), so $u=Dc/c-\sigma$, $v$, $\eta=Du+u^2-A\in F_0$ and `trdegMod I ≤ 1`.
  (X84 REVIEW l. 83-86; M154 §2.2.) No (P1) input.
- **Inputs:** 2.8 for $x\pm\beta t$ constant; at a prime over $s=\infty$ with $L$ in its residue field (Chevalley):
  the speed bound and leading field from $C_3,W_{11}$; constant ratio ($W_{31}$, $H_{30}$: $r=\pm i$); varying ratio:
  M164 `G_proof.md` (rows $H_{30},W_{30},W_{31},H_{41}$; $H_{41}$ is one of $R_4..R_7$: Theorem A needed), the
  integration $t=CT_0$, $x=k+\beta C(j-2/j)$; first transverse layer (X84 `position_transverse.py`, determinants at
  $j=1$). Certificates exact (`G_cert.py`, `position_constant.txt`, `position_transverse.txt`).
- **Hand steps:** the prime over $s=\infty$ (a place of $F$ with residue field containing $L$; normalization), the
  integration of the residue field (§"Varying ratio", last paragraph), the transverse chart.

### 2.8 `OneSlopeSurface` = [5dc10038] in the form (P3) uses
- **Statement.** `k.dl ≠ 0`, `I.IsPrime`, `J k ≤ I`, `IsDStable k I`,
  `ConstMod I (coord .a) ∨ ConstMod I (coord .a + algebraMap ℂ ChartRing k.dl * t)` → `trdegMod I ≤ 1`.
  ($a=x+\beta t$ and $b=a+\delta t=x-\beta t$ are the two metric slopes.)
- **Rows:** level two ($Da$), $C_3$, $W_{11}$, $H_{03}$ (= $R_0/6$): only $R_0$ and the field.
- **Inputs:** X73 `one_slope.md`, first half (ACCEPTED): $c\in\mathbb C(t)$ by level two, $\operatorname{Res}_n(F,G)\ne0$ makes
  $\ell$ algebraic over $\mathbb C(k)$. Its second half (one place over $k=\infty$ of a curve) is not needed for (P3).
- **Hand step:** the source is stated for solutions; the transfer to a $D$-stable prime is that every step is an
  identity in `FunctionField I` (the coordinates are rational in $k,\ell,n$ over $\mathbb C$ when $a$ is constant).
- **Needed:** yes (entry A's branch $f=\pm1$). Only this weak form.

### 2.9 Entry Lo of [0e11e0c0] (i) (X84 `slope_projection.md` l. 9-53)
- **Statement `NoLogPoleTX`.** `k.dl ≠ 0`, CC, GTX, `val (D k x) < 0`, `val (D k x) ≤ val l` → `False`. All $h_F$.
- **Rows:** $C_3$, $H_{30}$, $W_{30}$, $H_{40}$, the trace difference $W_{11}+4yC_3$; certificate
  `spin_certificate.py` (exact). By 2.1 the place is tangent with $\bar\partial X=\operatorname{lc}(Dx)$, $E=wD$ regular.
- **Hand steps:** the layer argument ($I,K$ minimization), the weighted rescaling for $\lambda>2$.

### 2.10 The top node
`NoSurface` (P3): `k.dl * k.hF ≠ 0`, `I.IsPrime`, `J k ≤ I`, `IsDStable k I`, `Moving k I` → `trdegMod I ≠ 2`.
Proof: `TConstCurv`; else entry A (2.7) or, with `t, x` independent, a place GTX (Chevalley; `F' = FunctionField I`
suffices), 2.1 splits into R (2.4-2.6), II (2.3), Lo (2.9).

## 3. Corrections to `plan.md` K4 and `nodes.md`

- **K4's list** should read: `NoSurface` (P3) from [0e11e0c0] split into entry A (2.7, with M164's G and the hand
  lemma A0), Lemma T (2.1), entry Lo (2.9), entry II = [b400eeac] in place form (2.2, 2.3, with K2's germ statements
  G1, G2), and the $D$-regular block at moving centre: [0d12eb98] l. 7-37 only (2.4), [a5f03b8f] (2.5),
  **[e7997b82] (2.5, missing in `plan.md`)**, [1acb4528] at moving centre only (2.6); [5dc10038] in the weak form 2.8.
- **Out:** clause F of the place lemma (K2's `PlaceTaylor`: its only users are off the route);
  [0d12eb98] 5(a), 5(b3) and the rest of l. 39-68, C8 (`stationary_wall.md`), `wall_exceptional.md`;
  [1acb4528]'s constant-centre branch; smooth proper models, saturated foliations, holomorphic leaves, the
  countably-generated-field embedding, analytic continuation, Fuchs theory (S4's "+23-66k lines" for models and Fuchs
  theory drop out).
- **[d5aef20e] (Φ-form): not needed.** Every source on the route uses rows (raw rows that are field identities or
  rows of `J k`); none uses the profile map Φ. The objects "S with Φ constant" of X84 are replaced by `J k ≤ I`. M163
  Theorem A (C2, `EightRowsAreFour`) is needed for 2.6 ($H_{40..44}$) and 2.7 ($H_{41}$).
- **[5dc10038]: needed**, weak form 2.8 only.
- M164 `part2.md` (entry A over $t=0$, in the notes of [0e11e0c0]; it uses [b400eeac] for its transverse pole) is
  not on the route; if it is ever used, its transverse pole is again Theorem B (general form).
- **`nodes.md`** (table lines): l. 68 ([b400eeac]): "restate (S4 §4.6)" → "restated (M176 `b400eeac_place.md`): Lemma T,
  PlaceLeaf, germ statements G1, G2"; 69 ([0d12eb98]): "Fuchs theory (5(b3))" → "l. 7-37 only; 5(b3) off the route
  ([e7997b82])" (l. 69); add a row for [e7997b82] (S, internal, M154 `subwall.md`, K4); l. 67 ([1acb4528]): "moving centre only
  (X83's varying-centre wall)"; l. 71 ([5dc10038]): "weak form (trdeg ≤ 1 when a slope is constant)"; l. 48 ([d5aef20e]):
  "not needed by the surfaces".
- **For K2** (M174, running; status line flagged at 18:08): the germ forms G1 (and G2, or the germ form of
  `CurveNoPoleII`), and `PlaceLeaf` as the common construction behind `PlaceCurve`.

## 4. Cautions

- **M152 REVIEW open question 3 (chart-form against true-jet rows).** In the Lean objects the two coincide: in
  `ChartRing` with `D k`, $s_2=A-\eta=Dv+v^2$ and $r_2=Du+u^2$ identically, so statements with `J k` are true-jet
  statements. The hazard is in proofs that evaluate rows on a series ansatz in which some field equation is only a
  residual (M152's canonical charts): at $D$-regular places (2.4-2.6) such evaluations must keep the residual
  coefficients as equations or use the field exactly, as the sources' engines (raw rows with Bishop jet operators;
  M154's referee engine) do. For 2.3 the identity uses $Dv-D_v$ at $p^0$ as an equation, which is sound on a germ.
- **Dictionary raw Frenet rows ↔ chart rows** (X78, X83, X84, M164, M137 compute with raw rows $C_3,W_{11},W_{30},
  W_{31},H_{3v},H_{4v}$): $C_3$, $W_{11}$ are the field identities of `ChartRing`; $W_{12}/i=R_1$, $W_{21}/i=R_2$,
  $H_{04..40}=R_3..R_7$, $R_0=6H_{03}$ (NPN dictionary, `statements/invariant_curves_surfaces.dictionary.md`); the
  normalizations by powers of $K$ at $K=1$ and the polarized combinations $W_{30},W_{31}$ need one stated lemma
  (shared with K2).
- The existence of a place of `FunctionField I` over the generic point of the $(t,x)$-projection (Chevalley's
  extension theorem for a finite extension of $\mathbb C(t,x)$) and of a prime over $s=\infty$ in 2.7 are library
  steps; Mathlib's support should be checked (`Valuation`, `ValuationSubring`, extension to integral extensions).
