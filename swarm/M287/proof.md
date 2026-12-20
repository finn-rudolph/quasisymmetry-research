# M287 · Proposition A of M181 at nonzero pairing, as the four tests of companion 34

Step list for a Lean proof lane. Source: [M181 proof](../M181/proof.md) §3 (Proposition A, Lemmas 1, 2),
[M181 REVIEW](../M181/REVIEW.md). Target: the four fields of `Tests`
([ZeroJoinHighLink.lean:66](../../lean-pressure/QS/Proofs/ZeroJoinHighLink.lean#L66)) at every point of
an isodynamic join with $A(t_0)\ne0$ and finite transverse order $j\ge1$.

**Evidence.** The mathematics below is M181's Proposition A (ACCEPTED), rewritten against 34's Lean
objects. The rewriting is mine and **internally checked** only:

* the ring identities that are new (§2.2, §2.6) are **exact** computer algebra:
  [obs_identify.py](obs_identify.py) (C1–C9), [obs_order_j.py](obs_order_j.py), outputs in the `.txt`
  files next to them;
* the frame formulas of G1–G3, the shear of §2.5 and the identities of §5 Z6 are **exact** for an arbitrary axisymmetric
  field $b\,T+(A/\rho^2)R$ in cylindrical coordinates, with 34's conventions for $k,t,n,g,\eta$:
  [lemma1_check.py](lemma1_check.py) (F0–F6, with a negative control);
* every statement of 34 quoted here was read in the source; **nothing was built**: the Lean
  toolchain is not reachable from this lane's sandbox (see [NOTES](NOTES.md)). Names and line
  numbers are those of the working tree of 20 Dec 2026;
* line counts in §4 are estimates.

File names without a path are in `lean-pressure/QS/Proofs/`, with the prefix `ZeroJoinHigh` dropped
(`Layer` = `ZeroJoinHighLayer.lean`).

## 0. Result in one page

1. **34's `obs` is the right coefficient at nonzero pairing.** No change of `Rows.vanish`, `Uniform`,
   `Sample`, `Reduction` or `Link` is needed. Exactly, for every $A$ (C1, C5):
   $$\texttt{obs}=-J^2\,I\,\Delta\,\det[q_0;q_1;q_2;q_3],\qquad q_0=(J,H,0,0),\ q_{i+1}=\texttt{Row.next}\,q_i ,$$
   and 34's slow system is M181 (20). At a join of order $j$ (C2, obs_order_j):
   $$X^{i}\,\texttt{obs}|_S=0\ (i<2j),\qquad
     X^{2j}\texttt{obs}|_S=\binom{2j}{j}\,I^7J^6\Delta^7\Big(3(DG)^2-2G\,D^2G-(2D\pi+\pi^2)G^2\Big),$$
   $D=T/I$, $G=DF$, $F=(X^jH)|_S/J$, $\pi=p_u/I=D\log b^2$. The bracket is M181 (A1), with its
   $\pi_0$ term and the same sign. On $S$, $J=(1+\eta)\beta$, $\Delta=(1+\eta)\beta^2$, $I=1/(b\rho^2)$.
2. **The bracket is 34's Wronskian for another clock.** With $W=b^2$ and $E=W\,D$ (derivative in
   $\tau=\int b^{-2}dI$): bracket $=W^{-4}\big(3(E\tilde G)^2-2\tilde G\,E^2\tilde G\big)$, $\tilde G=EF$
   (C4). Better: multiplying the entries $s,w$ of the layer rows by $W$ turns the recursion into 34's
   `Row.advance E (i/W) (E F)` **verbatim** (C9). So `Row.advance`, `Row.pivot`, `Row.wronskian`
   (`Wronskian`) are reused unchanged, and the only new analytic input is: *a ratio of analytic
   traces cannot have $E$-derivative one* (`Ratio.no_one` with $1/\rho^2$ replaced by $1/(b^2\rho^2)$).
3. **Order $j$ in the jet domain** is three ring lemmas (O1–O3, §2.2) about the ideals
   $Z_n=\{a:\ p(X^ia)=0,\ i<n\}$ of `Point.Q`; `second_product` (`Orders:19`) is their case $n=1$.
4. **The first factor needs almost nothing new.** `Cyclic.formula` and `Cyclic.degenerate`
   (`Cyclic:59,70`) are ring-level for every $A$; on an isodynamic join the shear is
   $2\ell(1+\eta)^2t$, and $t\not\equiv0$ is `Join.turns`. No `depair`, no `force_radial`, no `quartic`.
5. **Two hypotheses of B4.4c are missing for the Lean route** (§1.3): the orbit of the action in the
   chart of the join itself (34's `Join.path` gets it from `HasAngularLeaves` at $t_0$, which is false
   at an isodynamic join), and $a(t_0)\ne0$ (M181 §1, "regularity of the join").
6. **Cost** (§4): about 800–1,300 new Lean lines for order one, 250–400 more for all finite orders
   (one induction, G5), 250–400 for the assembly outside the tests. M280 estimated 3,000–6,000.

## 1. The setting

### 1.1 Structure

In the role of `Meridian.High.Join` (`Join:18`). `f = reference o e Ψ α`, `S = leaf V s t`,
`Λ := f.b^2*(1+f.η)` (the squared strength of `f.star`; on `S` it is `strengthSq B`).

```lean
structure IsoJoin where
  V : Set E3   B : E3 → E3   p s : E3 → ℝ   I : Set ℝ
  Φ : ℝ → E3 → E3   K : E3 → E3   Ψ : E3 → ℝ   A a : ℝ → ℝ
  o e : E3   t c : ℝ   α : ℝ → ℝ   U : Set E3
  band    : IsRegularBand V B p s I
  action  : IsRegularAngularAction V B s I Φ K Ψ A a
  unit    : ‖e‖ = 1
  mem     : t ∈ I
  flat    : MatchesRotationToAllOrders (leaf V s t) K o e
  chart   : ∃ (X₀ : ℝ × ℝ → E3) (M N : ℤ),
              IsJointChart (leaf V s t) B s X₀ ∧ HasAngularOrbit Φ K X₀ M N 1      -- new
  speed   : a t ≠ 0                                                              -- new
  hc      : ∀ x ∈ leaf V s t, Ψ x = c
  pairing : α c ≠ 0                                                              -- replaces ha
  adapted : (reference o e Ψ α).Adapted U V Ψ s A
  inside  : leaf V s t ⊆ U
  jets    : ∀ x ∈ leaf V s t, ∀ i : ℕ,
              iteratedFDeriv ℝ i Ψ x = iteratedFDeriv ℝ i (orbitMean o e Ψ) x ∧
              iteratedFDeriv ℝ i B x = iteratedFDeriv ℝ i (reference o e Ψ α).star x
  j       : ℕ
  pos     : 0 < j
  order   : ∀ i < j, ∃ r : ℝ, ∀ x ∈ leaf V s t, (along f.X)^[i] Λ x = r             -- new
  exact   : ¬ ∃ r : ℝ, ∀ x ∈ leaf V s t, (along f.X)^[j] Λ x = r                    -- new
```

`order 0` says that $S$ is isodynamic. `f.X = ℓ N` has $X\psi=1$, so $X^i\Lambda|_S$ is the $i$-th
flux derivative of the squared strength; the passage from `HasFluxStrengthJet B X t₀ n` is A3 below.

### 1.2 Kept, dropped, replaced

| 34 | here | reason |
|---|---|---|
| `Join` fields `V … U`, `hc`, `adapted`, `inside`, `jets` | kept | |
| `Join.setting.band`, `.action`, `.unit`, `.mem`, `.flat` | kept (as fields) | the High files read `band.equilibrium`, `band.label.compact`, `band.label.pressure`, `unit`, `mem`, `leaf_rotates` (`Join:51–52`, `Trace:37,63`, `Flat:74`, `Force:57,70`, `Pressure:54`, `Curve:126`, `Radial:52`) |
| `Join.setting.leaves : HasAngularLeaves V B s I` | **dropped**; `chart` | read at $t_0$ by `lines_return` (`Path:98`, through `Join.path`, `Path:185`) and by `Join.varying` (`Curve:129`). The first use needs only a joint chart with its orbit; the second is false here |
| `Join.setting.pairing_zero`, `Join.ha : α c = 0` | **replaced** by `pairing : α c ≠ 0` | |
| `ZeroJoinSetting.speed_ne_zero` (`ZeroJoinFacts:25`, from `pairing_zero`) | **replaced** by the field `speed` | proved from the hypotheses of B4.4c in A2 |
| `Join.pair : f.A x = 0` (`Join:61`) | `pair' : f.A x = α c` | same proof without the last line |
| `Join.field : B x = f.b x • f.T x` (`Join:65`) | `field' : B x = f.star x` $=b\,(T+\texttt{pitch}\,R)$ | `jets x hx 0` |
| `Join.strength : ‖B x‖ = f.b x` (`Join:70`) | `strength' : ‖B x‖^2 = Λ x` | |
| `Join.varying`, `Join.varies`, `Join.at_max` (`Curve:128`, `Max:35,48`) | **dropped**; `order`, `exact` | strength variation on the join |
| `Join.reg`, `compact`, `rotates`, `flux` | kept | |

Recommendation: do not copy. Split `Join` into a core `Join₀` (the fields above without `ha`, with
no assumption on `α c`), which `Join` and `IsoJoin` both extend, and re-base the files that never
read `pair`/`field` (§3.2, class "core") on `Join₀`.

### 1.3 What B4.4c must assume or prove before the tests (assembly, not part of the tests)

* **A1 (orbit at $t_0$).** `IsRegularAngularAction.orbit` needs a primitive representation of the
  leaf and `.orientation` a family with a phase (`Defs/AngularAction.lean`); neither exists at an
  isodynamic leaf. So `chart` cannot be derived from `IsRegularAngularAction` and
  `HasIsodynamicJoin.chart` ([B4.4 §2](../M280/proofs/B4.4.md)) alone. It is the field
  `IsFamilyTranslation.orbit t₀` of [M280 split §2](../M280/split.md). **B4.4c should take
  `IsFamilyTranslation V B s I X M N Φ K`** (as `FrontierSetting` does), or the orbit at $t_0$.
* **A2 (regular join).** $a(t_0)\ne0$. M181 §1: if $a(t_0)=0$ then by
  `IsRegularAngularAction.decomposition` $K\parallel B$ on $S$, so $|B|=|A|/\rho$ on $S$ with $K=R$
  there (`flat`); $|B|$ constant and $A(t_0)\ne0$ give $\rho$ constant on $S$. That is impossible
  for a compact regular level surface of $s$: at a point of $S$ where $\langle e,\cdot\rangle$ is
  maximal, $\nabla s\parallel e$; $\rho$ constant on $S$ gives $\nabla\rho\parallel\nabla s$ there
  (Lagrange multipliers, `Mathlib/Analysis/Calculus/LagrangeMultipliers.lean`); but
  $\nabla\rho\perp e$ and $\nabla\rho\ne0$. Do **not** use `turns` here: its proof uses the paths
  P2, which use A2. New, 40–80 lines. It replaces `speed_ne_zero` in
  `ZeroJoinMeridianCollar:58,68,96`, `ZeroJoinMeridianReference:210`, `ZeroJoinShrink:37`,
  `ZeroJoinStrain:131`.
* **A3 (order transfer).** From `HasFluxStrengthJet B X t₀ (n-1) ∧ ¬ HasFluxStrengthJet B X t₀ n`
  to `order`, `exact` with $j=n$. Both say that the transverse Taylor coefficients of $|B|^2$ at $S$
  of order $<j$ are constant on $S$ and the $j$-th is not; they differ by the change of transverse
  parameter (family time $t$ against $\psi$ along $N$), which is triangular with constant diagonal
  because lower coefficients are constant, and by $B$ against `f.star` (`jets`). New, 150–300 lines.
  **Proof (paper, not expanded to Lean detail).** Put $F=|B|^2$ and work in the variables $(t,u)$ of the family,
  $\tilde F(t,u)=F(X_tu)$, so $s=t$. Let $\mathcal O_m$ be the smooth functions vanishing to order
  $m$ at $t=t_0$. By hypothesis $\partial_u\partial_t^i\tilde F\in\mathcal O_{j-i}$ for $i\le j$.
  (i) Let $Y=\partial_t+z(t,u)\cdot\partial_u$ be any field with $Ys=1$. Then
  $Y^i\tilde F-\partial_t^i\tilde F\in\mathcal O_{j-i+1}$ for $i\le j$, by induction:
  $Y^{i+1}\tilde F-\partial_t^{i+1}\tilde F=Y(Y^i\tilde F-\partial_t^i\tilde F)+z\cdot\partial_u\partial_t^i\tilde F$
  and $Y$ lowers the order of vanishing by at most one. So $Y^i\tilde F=\partial_t^i\tilde F$ on $S$
  for $i\le j$. (ii) The reference field has $X\psi=1$ and $\psi$ agrees to all orders on $S$ with
  $\Psi=\hat\Psi(s)$, $\hat\Psi'=a$ (`HasRadialPrimitive`, `jets`), so to all orders on $S$,
  $X=a(s)^{-1}Y$ with $Ys=1$. Since $Y$ maps functions of $s$ to functions of $s$,
  $X^i=a(s)^{-i}Y^i+\sum_{m<i}c_{i,m}(s)\,Y^m$. On $S$: $X^iF$ is constant for $i<j$, and
  $X^jF=a(t_0)^{-j}\,\partial_t^j\tilde F+\text{const}$ is not constant. (iii) $X^i\Lambda=X^iF$ on $S$
  by `jets`. The Lean work is the pull-back of `f.X` to the $(t,u)$ domain, which needs the family to
  be a local diffeomorphism in $(t,u)$.
* **A4.** The inputs of `Uniform` other than `tests` (`meridian_inputs`, `divergence_departure`,
  the slab) are M280's "common first step" and outside Proposition A; §3.3 lists their readers of
  zero pairing.

## 2. The four tests

Throughout: `b : IsoPoint := ⟨join, z, mem⟩` in the role of `Point` (`Point.lean`), `Q = b.Q` its
jet ring (a domain of characteristic zero), `b.T`, `b.X` the derivations with
`comm : X (T a) = T (X a) + ell*k*T a`, `b.data = terms f` in `Q`; `v : b.View K` (`View:32`) the
tangential specialization, `p = v.p`, `v.T`, `v.dot = C·T` ($=T/I'$, `View:71`), `v.num r` the
constants. A `Track x u` (`Track:20`) is an element $x\in K$ represented by a jet of the explicit
function $u$, which is a `Trace` (`Trace:92`: rotation invariant, analytic along magnetic paths on $S$).

### 2.0 Paths and traces (generalization of `Path`, `Trace`, `Curve`)

`Trace`, `Track`, `Ratio` and their lemmas keep their statements. What changes is that a magnetic
path has velocity $B=b\,T+(A_0/\rho^2)R$, $A_0=\alpha(c)\ne0$, not $b\,T$.

| | statement | proof |
|---|---|---|
| P1 | `lines_return'`: as `Path:91` with `(angles : HasAngularLeaves …)` and the use of `act.orbit` replaced by `(hX : IsJointChart (leaf V s t) B s X₀) (horb : HasAngularOrbit Φ K X₀ M N 1)` | the proof from `Path:99` on is unchanged (`chart_field_direction`, `chart_independent` take `hX`, `ha : a t ≠ 0` and `hK`) |
| P2 | `IsoJoin.path` = `Path:181` | P1, `chart`, `speed` |
| P3 | `Path.curve` (`Trace:33`) | unchanged |
| P4 | `Path.scalar'`: for `Inv f U u`, `HasDerivAt (u ∘ γ) (f.b (γ t) * along f.T u (γ t)) t` | `field'`; `along f.R u = 0` for invariant `u` (`R_invariant`, `ZeroJoinMeridianComponents:29`) |
| P5 | `speed_an`: `f.b ∘ γ` analytic | $b^2=\lvert\gamma'\rvert^2-A_0^2/\rho^2$, `rho_an` (`Curve:39`, unchanged), $b>0$ |
| P6 | `T_an`: $T\circ\gamma=b^{-1}(\gamma'-(A_0/\rho^2)R\circ\gamma)$; `N_an` unchanged | `R_an` (`Curve:36`) |
| P7 | `k_an`: $k\circ\gamma=\langle b^{-1}(T\circ\gamma)',N\rangle$ as in `Curve:56` | extra term $\texttt{pitch}\,\langle DT[R],N\rangle=0$ since $DT[R]=e\times T\perp N$ (`equiv_T`) |
| P8 | `eq_tangent'`: `EqOn u v S → EqOn (along f.T u) (along f.T v) S` for smooth `u v` | derivative along a path gives $b(Tu+\texttt{pitch}\,Ru)$; the rotation orbit through the point stays in $S$ (`rotates`) and gives $Ru=Rv$ |
| P9 | `max_point'` (`Curve:88`) for smooth `u` | same two curves |
| G0 | `curved : ¬ EqOn f.k 0 S`, `turns : ¬ EqOn f.t 0 S` | `Curve:97,110` unchanged after P9 |
| P10 | `trace_b`, `trace_rho`, `trace_k`, `trace_t`, `trace_g` (`Curve:71–86`); new `trace_A` (`f.A` is the constant `α c` on `S`), `trace_n` (inside `an_n`, `Constants:29`), `trace_eta`, `trace_beta` for $\beta=k-\eta n$ | closure lemmas of `Trace` |

`Trace.T`, `Trace.order`, `Trace.propagate`, `Join.visible` (`Trace:111–160`), `track_ratio`,
`Ratio.constant` (`Periodic:28,91`) use `Path.scalar` only for traces, so P4 suffices.

### 2.1 Order zero: facts in $K$ on an isodynamic join

Let `Lam := b.speed^2*(1+b.eta)` in `Q` (`Rel Lam Λ`).

| | statement | proof |
|---|---|---|
| V1 | `v.p b.data.A = v.num (α c)`, `≠ 0` | `View.num_of_T` (`View:105`), `Point.TA` (`Physical:87`), `pair'`. Replaces `View.A` (`View:114`) |
| G3 | `2*b.speed^2*b.data.H = b.r*b.T Lam` in `Q` | ring: `H_eq` (`Shear:23`), `Tb`, `Teta`, `gt` (`Physical:77–107`): $T\Lambda=2b^2(g-\eta t)$ |
| V2 | `v.p (b.X^[i] Lam) = v.num rᵢ` for `i < j` | `order`, `View.on_zero` (`Pressure:38`, with P8) |
| V3 | `v.p b.data.H = 0`, hence `v.p b.g = v.p b.eta*v.p b.t` and `v.p b.q = -(1+v.p b.eta)*v.p b.t` | V2 at $i=0$, G3, `rho_ne`, `speed_ne` (`Track:123–125`), `gt` |
| V4 | `v.p b.data.pu = 2*v.p b.g`, so with `W := (v.p b.speed)^2`: `v.p b.data.pu * W = v.T W` | `pu_eq` (`Shear:24`), V3, `View.Tb` (`Slope:45`). Replaces `View.pu = 0` (`Block:47`) |
| V5 | `v.p b.data.J = (1+v.p b.eta)*v.p b.data.β`, `v.p b.data.Δ = (1+v.p b.eta)*(v.p b.data.β)^2` | `Cyclic.J` (`Cyclic:33`, ring, any $A$); `Data.Δ`, `Data.γ` $=A H c$ and V3 |
| V6 | `v.p b.data.β ≠ 0`, `1+v.p b.eta ≠ 0`; hence `J_ne`, `delta_ne`, `i_ne` | `Track.vanish` (`Track:54`) with `trace_beta` and G4; $1+\eta>0$ and `View.vanishing` |

### 2.2 Order $j$ in the jet domain (new, ring-level)

Let $R$ be a commutative ring, $K$ a field, $p:R\to K$ a ring homomorphism, $X,T$ derivations of
$R$, $\kappa\in R$ with $X(Ta)=T(Xa)+\kappa\,Ta$, and $T_K$ a derivation of $K$ with
$T_K(p\,a)=p(Ta)$. (Instance: `Q`, `v.p`, `b.X`, `b.T`, `ell*k`, `v.T`; `View.map`, `Point.comm`.) Define

```lean
def Z : ℕ → Ideal R            -- flux order ≥ n on the join
  | 0   => ⊤
  | n+1 => {a | p a = 0 ∧ X a ∈ Z n}
def Y (n : ℕ) : R →+ K := p ∘ X^[n]      -- the n-th flux coefficient
```

* **O0.** `Z n` is an ideal, `Z (n+1) ≤ Z n`, `a ∈ Z n ↔ ∀ i < n, p (X^[i] a) = 0`. Induction on $n$:
  for $a\in Z_{n+1}$, $X(ca)=Xc\cdot a+c\,Xa\in Z_n$.
* **O1 (`coeff`).** `d ∈ Z n → Y n (a*d) = p a * Y n d`. Induction on $n$:
  $X^{n+1}(ad)=X^n(Xa\cdot d)+X^n(a\,Xd)$; $Xa\cdot d\in Z_{n+1}$ kills the first; the second is the
  hypothesis for $Xd\in Z_n$.
* **O2 (`minor`).** `a ∈ Z m → d ∈ Z n → a*d ∈ Z (m+n) ∧ Y (m+n) (a*d) = (m+n).choose m * Y m a * Y n d`.
  Induction on $m+n$ with Pascal's rule; $m=0$ or $n=0$ is O1. Consequence, for `[CharZero K]`:
  $a,b,c,d\in Z_n$, $ad-bc=0$ $\Rightarrow$ $Y_na\,Y_nd-Y_nb\,Y_nc=0$. Generalizes `second_product`
  (`Orders:19`, $n=1$).
* **O3 (`smooth`, `dy`).** If $T_K(p(X^ia))=0$ for all $i<n$, then $Ta\in Z_n$ and
  $Y_n(Ta)=T_K(Y_na)$. In particular $a\in Z_n\Rightarrow Ta\in Z_n$. Induction on $n$ for all $a$:
  $X^{n+1}(Ta)=X^n(T(Xa))+X^n(\kappa\,Ta)$; $Ta\in Z_{n+1}$ (first part, induction) and O0 kill the
  second term. Generalizes `View.dx` (`Block:71`, $n=1$).

Checked on series in two variables with $[X,T]\ne0$: obs_order_j.py.

**Flux order and leading coefficient.** "$a$ has flux order $\ge n$ on $S$" is $a\in Z_n$; its
leading coefficient is $Y_na\in K$. For the explicit function: if `Rel a u` then `v.p (X^[n] a)` is
represented by `(along f.X)^[n] u` (`Rel.X`), and `Y n a = v.num r` iff that function is the constant
$r$ on $S$, **provided it is a `Trace`** (`Track.equal`, `Track:65`); see G5.

**V7.** `b.data.H ∈ Z j` and `Y j b.data.H = v.p b.r * v.T λ / (2*W)`, where
`λ := v.p (b.X^[j] Lam)`. Proof: V2 gives $T_K(p(X^i\,\texttt{Lam}))=0$ for $i<j$; O3 gives
`b.T Lam ∈ Z j`, $Y_j(T\,\texttt{Lam})=T_K\lambda$; G3 and O0, O1 (`speed` is a unit of `Q`).

### 2.3 Geometry lemmas (new)

| | statement (in `Q` unless said) | proof |
|---|---|---|
| G1 | `b.T b.pressure = 0` | `Point.force` (`Force:61`, any $A$) with `w = T`: $Tp=\langle D\,\texttt{star}[\texttt{star}],T\rangle-\langle D\,\texttt{star}[T],\texttt{star}\rangle$. Expand `star = b(T+pitch R)`; the $T,T$ terms cancel; $\langle D\,\texttt{star}[R],T\rangle=\langle e\times\texttt{star},T\rangle=-At$ and $\langle D\,\texttt{star}[T],R\rangle=T A-At$ ($\langle\texttt{star},R\rangle=A$, `dR_T`), so $Tp=-\tfrac{A}{\rho^2}\,TA=0$. Replaces `pressure_T` (`Pressure:56`) and `prT`+`rp_zero` |
| G2 | **Lemma 1.** `b.X b.pressure = b.speed*(b.ell*b.k*b.speed - b.X b.speed) - b.data.A*b.X b.data.A*b.ri^2`; equivalently `2*b.X b.pressure + b.X Lam = 2*b.ell*b.speed^2*b.data.β` | `Point.force` with `w = X` as in `pressureX` (`Force:95`), keeping the $R$ terms that `split_force` puts into `A*d`: $\langle D\,\texttt{star}[R],X\rangle-\langle D\,\texttt{star}[X],R\rangle=-XA$ (same computation as G1; the two terms $\ell\,b\,\texttt{pitch}\,\rho^2n$ cancel). The second form is ring: `Xr` (`Radial:88`), `beta_eq`, $\eta=A^2/(b^2\rho^2)$. This is $b^2\beta=N\mathcal H$ of M181 |
| G4 | `curved' : ¬ EqOn (f.k - f.η*f.n) 0 S` (as functions) | Let $u(y)=\langle y,B(y)\rangle$, $y_*$ a maximum on $S$. By P9 and the rotation orbit, $Du[B](y_*)=0$. $Du[B]=\lvert B\rvert^2+\langle y,DB[B]\rangle$ and $DB[B]=\nabla(p+\tfrac12\lvert B\rvert^2)$ (`balance`, `inner_fderiv_sub_inner_fderiv` as in `Force:69`). On $S$ the tangential derivatives of $p+\tfrac12\lvert B\rvert^2$ vanish (`band.label.pressure`, `order 0`, P8), and its $N$-derivative is $b^2\beta$ (G2 evaluated at the point, `jets` at order one). So $\beta\equiv0$ gives $0=\lvert B(y_*)\rvert^2>0$. Replaces `curved` in `k_ne`, `J_visible`, `delta_visible` |
| G5 | **Tower.** For every $n$ and each `u ∈ {f.b, f.ρ, f.k, f.n, f.ℓ, f.q, f.t, f.g, f.η, f.A}`: `Trace ((along f.X)^[n] u)`; and `(along f.X)^[n] p` is constant on $S$. Hence `Track (v.p (b.X^[n] a)) ((along f.X)^[n] u)` for the jet `a` of `u`, and the same for `Lam`, `H`, `J` | below. Only orders $n\le j$ are used; for $j=1$ a hand computation as in `an_Xg`, `an_Xk` (`Constants:62,67`) with G2 and T4′ at $m=1$ suffices |
| G6 | **Lemma 2.** With `F := Y j b.data.H / v.p b.data.J`: `∀ r : ℝ, F ≠ v.num r` | below |

**G5, proof.** Say $u\in\mathcal T_n$ if $u$ is smooth on $U$ and for every $m\le n$ there is a
`Trace` $w_m$ with $X^mu=w_m$ on $S$. (`Trace` depends only on the restriction to $S$:
`Trace.congr`, `Trace:116`. So for rotation-invariant $u$ this says that $X^mu$ is a `Trace`. The
real pressure is not rotation invariant on $U$, hence the weaker form.)

* T0. If the jets of $u,u'$ agree in `Q` at every point of $S$, then $u\in\mathcal T_n\iff u'\in\mathcal T_n$
  (`b.X` is well defined on `Q`; evaluate).
* T1. $\mathcal T_n$ is a ring containing the constants (Leibniz, induction on $n$ through
  $u\in\mathcal T_{n+1}\iff u\in\mathcal T_0\wedge Xu\in\mathcal T_n$).
* T2. $u\in\mathcal T_n$, $u\ne0$ on $U$ $\Rightarrow$ $1/u\in\mathcal T_n$ ($X(1/u)=-Xu/u^2$).
* T3. $\ell k\in\mathcal T_{n-1}$, $u\in\mathcal T_n$ $\Rightarrow$ $Tu\in\mathcal T_n$
  ($X(Tu)=T(Xu)+\ell k\,Tu$, induction on $n$; base `Trace.T` and P8).
* T4. `f.A` $\in\mathcal T_n$ for all $n$: `f.A` $=\alpha\circ\psi$ and $X\psi=1$, so
  $X^mA=\alpha^{(m)}\circ\psi$ is constant on $S$. (Or: $T(X^mA)=0$ by `TA`, `T_const` (`Real:96`), and
  paths, P4.)
* T4′. $p\in\mathcal T_n$ for all $n$, with constants $w_m$. In `Q`: $T(X^m\,\texttt{pressure})=0$
  (G1, `T_const`); and `prT` (`Pressure:22`: `T pressure + pitch * ofFun Rpressure = 0`, any $A$)
  with G1 gives `ofFun Rpressure = 0`, because `pitch` $=A\,I'\ne0$ in the domain `Q` at nonzero
  pairing. So on $S$ both $T(X^mp)$ and $X^m(Rp)$ vanish. $R$ commutes with $X$ on functions
  (`f.X` is equivariant: $DX[R]=e\times X=DR[X]$; a new lemma of 15 lines), so $R(X^mp)=0$ on $S$.
  The derivative of $X^mp$ along a path is $b\,(T+\texttt{pitch}\,R)(X^mp)=0$ and along a rotation
  orbit it is $R(X^mp)=0$; by `path` it is constant on $S$.
* Induction $P(n)$: $b,\rho,k,n,\ell\in\mathcal T_n$. $P(0)$ is P10. Step, in this order, using T0–T4
  and $P(n)$ (so $\ell k\in\mathcal T_n$, and $g=Tb/b$, $t=T\rho/\rho$, $q=-g-t\in\mathcal T_n$ by T3):
  $X\rho=\ell n\rho$ (`Xr`); $Xb=\ell kb-(Xp+A\,XA/\rho^2)/b$ (G2);
  $\ell=1/(b\rho)$ (`inv_e`); $X(n\rho)=-\ell q\,t\rho$ (`Xn`, `Radial:79`);
  $Xk=\ell(Tq+k^2+q^2)$ (`Curvature.Xk`). Each right side is in $\mathcal T_n$, so the left function is
  in $\mathcal T_{n+1}$.

The explicit functions matter: `Analytic x` (`Track:88`) only says that *some* trace represents
$x$ at the base point $z$, which does not give a statement on all of $S$. G6 needs the function
$(X^j\Lambda)|_S$ itself: its extrema, and `exact`. (V2 does not need the tower: `on_zero` uses only P8.)

**G6, proof.** Suppose `F = v.num r`. By V7, V5 and G2
($2\,p(X\,\texttt{pressure})+p(X\,\texttt{Lam})=2\,p(\texttt{ell})\,W\,p(\beta)=:\varpi$, `inv_e`):
$$ v.T\,\lambda \;=\; r\,(1+p\,\eta)\,p(\texttt{speed})\;\varpi . \tag{L2}$$
By G1 and `num_of_T`, $p(X\,\texttt{pressure})=\texttt{num}\,P_1$. Both sides of (L2) are tracked
(G5), so (L2) holds as an identity of functions on $S$ (`Track.equal`), with $\lambda$ the function
$X^j\Lambda$ and $T$ = `along f.T`.

* $j\ge2$: $p(X\,\texttt{Lam})=\texttt{num}\,r_1$ (V2), so $\varpi=\texttt{num}\,w_0$. At a maximum
  point of $X^j\Lambda$ on $S$ (compact), P9 gives $0=r\,w_0\,(1+\eta)b$, so $r\,w_0=0$. $w_0=0$
  means $p(\beta)=0$, against V6. So $r=0$.
* $j=1$: $\varpi=\texttt{num}(2P_1)+\lambda$. At a maximum point $x_+$ and a minimum point $x_-$ of
  $X\Lambda$ on $S$: $r\,(2P_1+X\Lambda(x_\pm))=0$. If $r\ne0$ then $\max=\min$, against `exact`.
* $r=0$: $v.T\lambda=0$, so $\lambda=\texttt{num}$ (`num_of_T`), so $X^j\Lambda$ is constant on $S$
  (`Track.equal`), against `exact`. ∎

This is M181 Lemma 2 with $F=T\lambda_j/((1+\eta)\,b\,\varpi)$; the extremum argument replaces the
case distinction of M181 and is uniform in $j$.

### 2.4 Tests `J` and `Δ`

As `Basic:29–47`, with `trace_k`, `curved` replaced:

1. `J_eq' : (terms f).J x = (1+f.η x)*(f.k x - f.η x*f.n x)` on `U` (`ell_mul_b_rho`);
   `delta_eq' : (terms f).Δ x = (1+f.η x)*(f.k x - f.η x*f.n x)^2` on `S` ($H=0$ on $S$: G3 as
   functions, `order 0`, P8).
2. `trace_J`, `trace_delta` by `Trace.congr` from `trace_eta`, `trace_beta`.
3. `J_visible`, `delta_visible` by `Join.visible` (`Trace:155`) and G4 ($1+\eta>0$).

### 2.5 Test `quad` (first factor)

`first' : b.data.quad b.T ≠ 0` in `Q`; then `quad_visible` as `First:57`.

1. `b.cyclic : b.data.Cyclic b.T b.q b.t b.eta` (`Shear:38`), `B_eq` (`Shear:27`), `sqrt_eta`
   (`Shear:49`): hold for every $A$ (proofs read `Te`, `TB`, `Teta`, `ell_mul_b_rho` only).
2. Suppose `quad = 0`. `Cyclic.degenerate` (`Cyclic:70`) with `hΔ`, `hJ` from §2.4
   (`pair.Δ.visible.mpr`, as `Shear:68–69`) and `ri_ne` gives `b.data.shear b.q b.t b.eta = 0`.
3. Apply `v.p`: $p(c)\big((1+p\eta)(p\,q-p\,t)+p\eta\;p\,q\big)=0$. With V3,
   $=-2\,p(c)\,(1+p\eta)^2\,p(t)$.
4. $p(c)=-p(\texttt{ell})\ne0$ (`ell_ne`, `Slope:42`), $1+p\eta\ne0$ (V6), $p(t)\ne0$
   (`Track.vanish` on `v.radial`, `turns`). Contradiction.

Not used: `depair` (`Shear:57`), `force_radial`, `pressureT`, `quartic` (`First:15–52`), `Quartic`.
This is M181's first factor: $\widehat S=-2t(1+\eta)$, nonzero where $t\ne0$; `m` is not needed.

### 2.6 Test `obs` (second factor)

`second' : b.data.obs b.T ≠ 0` in `Q`; then `obs_visible` as `Second:67`.

**Step 1: the layer.** New structure, in the role of `Layer` (`Layer:18`) with `c = 0`:

```lean
structure Layer₀ (R K) [CommRing R] [Field K] where
  g : Block R   J H : R   T : R →+ R   p : R →+* K   D : K →+ K
  Z : Ideal R   Y : R →+ K   F W : K
  prod   : ∀ a b, D (a*b) = D a*b + a*D b
  ker    : ∀ a ∈ Z, p a = 0                       -- new (order ≥ 1)
  smooth : ∀ a ∈ Z, T a ∈ Z
  coeff  : ∀ a b, b ∈ Z → Y (a*b) = p a * Y b
  minor  : ∀ a ∈ Z, ∀ b ∈ Z, ∀ c ∈ Z, ∀ d ∈ Z, a*d-b*c = 0 → Y a*Y d - Y b*Y c = 0
  dp     : ∀ a, p (g.d*T a) = p g.i * D (p a)
  dy     : ∀ a ∈ Z, Y (g.d*T a) = p g.i * D (Y a)
  pa     : p g.a * W = p g.i * D W                -- replaces pa = 0
  pt     : p g.t * W = p g.i * D W                -- replaces pt = 0
  hW     : W ≠ 0
  zH     : H ∈ Z
  yH     : Y H = F * p J
```

`pb`, `pm`, `zw`, `yw`, `zr`, `yr`, `shift`, `L` of `Layer` are gone: `g.b` and `g.m` multiply
`q.w`, `q.r ∈ Z ⊆ ker p` in `Row.next` (`Slow:37`), and nothing is shifted. With

```lean
def Good (l : Row R) := l.w ∈ Z ∧ l.r ∈ Z
def out  (l : Row R) : Row K := ⟨W*p l.s, W*(Y l.w - F*p l.s), p l.u, Y l.r - F*p l.u⟩   -- ⟨s, w, u, r⟩
def E    : K →+ K := W * D ·
```

* `start : Good (initial J H)`, `out_start : out (initial J H) = initial (W*p J) 0` (`zH`, `yH`).
* `Good.step : Good l → Good (l.next T g)`: `smooth`, ideal.
* `Good.advance : Good l → out (l.next T g) = Row.advance E (p g.i / W) (E F) (out l)`.
  From `next`: $p(s')=p(i)\,D(p\,s)+p(a)\,p\,s$ [`ker` on `l.w`], $p(u')=p(i)(D(p\,u)+p\,s)$
  [`ker` on `l.r`], $Y(w')=p(i)\,D(Y w)+p(t)\,Y w$, $Y(r')=p(i)(D(Y r)+Y w)$ [`dy`, `coeff`]; then
  `pa`, `pt`, `prod` and `field_simp`/`ring`. **Exact check C9a.**
* `Good.pivot : Good q → Good l → Good k → p J ≠ 0 → Row.minor J H q l k = 0 → Row.pivot (out q) (out l) (out k) = 0`:
  `left_mem`, `left_eq`, `right_mem`, `right_eq` as `Layer:119–139` with `c = 0`; the factor `W`
  comes out once from each term (C9b).
* `obstruction₀ : p g.i ≠ 0 → p J ≠ 0 → Row.obstruction T g J H = 0 → 3*(E (E F))^2 - 2*E F*E (E (E F)) = 0`
  by `Row.wronskian E _ (p g.i / W) (E F)` (`Wronskian:49`), exactly as `Layer.obstruction`
  (`Layer:151`). (C9c; equivalently C3, C4.)

**Step 2: the instance** `v.layer : Layer₀ b.Q K` for `[CharZero K]`: `g := b.slow`,
`J H := b.data.J, b.data.H`, `T := b.T`, `p := v.p`, `D := v.dot`, `Z := Z j`, `Y := Y j` (§2.2),
`F := Y j H / v.p J`, `W := (v.p b.speed)^2`.

| field | from |
|---|---|
| `prod` | `View.dprod` (`View:77`) |
| `ker` | O0, `pos` |
| `smooth`, `dy` | O3, O1, `View.scale_d` (`Block:64`: $\Delta\,T=I\Delta\,D$, any $A$) |
| `coeff`, `minor` | O1, O2 |
| `dp` | `View.dp` (`Block:68`) |
| `pt` | `slow.t = pu*Δ`, `slow.i = I*Δ` (`System:60`), V4, `View.scale` (`View:85`) |
| `pa` | `slow.a - slow.t = H*(C T*γ*A - V₁*β*A)` (unfold `dd`, `du`, `System:57–62`), V3, then `pt` |
| `hW` | `speed_ne` |
| `zH`, `yH` | V7; `J_ne` (V6) |

**Step 3: from the Wronskian to a constant.** `v.Ratio F` (`Periodic:26`): numerator
`v.p b.r * v.T λ`, denominator `2*W*v.p J`, analytic by G5 (`Ratio.frac`).

* N1 `track_ratio'`: `Periodic:28` with `(ha : v.Track (v.dot x) (fun _ => a))` generalized to
  `(ha : v.Track (v.dot x) w)`; conclusion `HasDerivAt g (f.b (γ t)*(f.Iprime (γ t)*w (γ t))) t`.
  Same proof (`removable`).
* N2 `Ratio.no_pos : v.Ratio x → v.Track (v.dot x) w → (∀ y ∈ S, 0 < w y) → False`: the proof of
  `no_one` (`Periodic:75`) with N1; $g'=b\,I'\,w>0$, strictly monotone, against the return of the
  path (`IsoJoin.path`, $t\ne0$).
* N3 `E_no_one : v.Ratio x → E x ≠ 1`: $E x=1$ means `v.dot x = W⁻¹`, tracked by $1/b^2>0$
  (`inverse_track`, `Constants:20`); N2.
* N4 `wronskian_E : v.Ratio x → 3*(E x)^2 - 2*x*E (E x) = 0 → E x = 0` and
  `affine_E : v.Ratio x → E (E x) = 0 → E x = 0`: the proofs of `Ratio.wronskian`, `Ratio.affine`
  (`Ratio:26,38`) with `v.dot`, `no_one` replaced by `E`, N3 (`E` is a derivation, `E 2 = 0`,
  `Ratio` is closed under `E`: `Ratio.dot`, `Ratio.mul`).
* Chain: `obstruction₀` gives $3(E\tilde G)^2-2\tilde G E^2\tilde G=0$ for $\tilde G=EF$ (a `Ratio`);
  N4 gives $E(EF)=0$, then $EF=0$, so `v.dot F = 0` (`hW`); `Ratio.constant` (`Periodic:91`) gives
  `F = v.num r`; G6 gives `False`.

**Step 4.** `second'` by `realize` on `FractionRing b.arc.Q` as `Second:58–64`; `obs_visible`;
`IsoJoin.tests` as `Geometry:11`.

Mathematically, Step 3 says: the Schwarzian of $F$ in the clock $\tau=\int b^{-2}dI$ vanishes
(C8), so $F$ is a Möbius function of $\tau$; a function that returns along a path on which $\tau$
is strictly increasing is not Möbius unless constant; Lemma 2 excludes constants. M181 writes the
same with the solutions $\gamma=b(c_1+c_2\tau)$ of the linearization.

## 3. Audit of 34 for $A(t_0)\ne0$

### 3.1 The abstract route: nothing reads zero pairing

By the import graph, 33 of the 63 `ZeroJoinHigh*` files (4,148 of 7,208 lines) do not import
`ZeroJoinHighJoin`, and a search finds in them none of `ZeroJoinSetting`, `pairing_zero`,
`HasAngularLeaves`, `IsRegularAngularAction`, `Join` (the word "join" occurs in three docstrings:
`Layer:10`, `Link:64`, `Plane:9`). The per-file table is [audit.txt](audit.txt), produced by
[audit.py](audit.py). The 33 files:

`Bounds Closure Coeff Commute Constraint Core Cyclic Fast Fibre Fraction Frame Layer Lift Link Modes
Parameter Plane Quartic Quotient Reduction Removable Rep Rescale Scale Slow Span System Tail Terms
Transport Uniform Values Wronskian`.

| object | file | what it takes | $A\ne0$ |
|---|---|---|---|
| `Uniform` | `Uniform:24` | `Inputs`, rotation invariance of the slabs, `div`, `compact`, `inside`, `tests` | holds; only `tests` is join geometry |
| `Inputs` | `ZeroJoinMeridianInputs:24` | `f.Regular U` (`ZeroJoinMeridian:63`, "no restriction on zeros of the pairing"), slabs, smoothness, `estimates`, `forcing`, `unknowns`, `jets` | the structure holds; its constructor `meridian_inputs` (`:72`) takes `ZeroJoinSetting` (§3.3) |
| `Sample`, `Tests`, `Sample.vanishing`, `tail` | `Link:66–118`, `Tail:61` | `Tests f z` and `div` | holds |
| `Rows`, `Identities` | `System:76,217` | ring identities of `terms f`; `g.A` enters only through `ta : T A = 0` and `bar : pu = A*bar` | holds: `Pair.ids` (`Frame:52`) proves `Identities` from `f.Regular U` alone |
| `Reduction`, `Rows.vanish`, `Slow`, `Fast` | `Reduction`, `Slow`, `Fast`, `Closure`, `Constraint` | `Rows`, `Data.Detect` | holds; `Row.obstruction` is the right slow coefficient (§0.1) |
| source equations | `Link`, `Lift`, `Plane`, `Frame`, `Terms`, `Values` | `f.Regular U`, `Inputs` | holds |
| `Cyclic.formula`, `degenerate`; `Row.wronskian` | `Cyclic`, `Wronskian` | rings | hold; reused in §2.5, §2.6 |
| `Layer`, `Quartic` | | rings, but `Layer.pa pb pt pm` are zero-pairing facts and `Quartic` serves the route through `depair` | **not used**; `Layer₀` instead |

So the brief's expectation holds: **every join-specific input of `zeroJoin_high_modes` enters
through `Uniform.tests`**, apart from the construction of `Inputs`.

### 3.2 The 30 files that depend on `Join` (3,060 lines)

| class | files | at $A\ne0$ |
|---|---|---|
| core: never read `pair`, `field`, `strength`, `leaves` except through P1–P9 | `Point Real Flat Scalar Physical Radial Curvature Track Periodic Force` and `View` without `A T_A eta Xeta` (`View:114–127`), `Pressure` without `pressure_T pressure_TX pressure_force rp_zero` | statements unchanged; re-base on `Join₀` |
| to generalize | `Join` (§1.2), `Path` (P1, P2), `Trace` (P4, P5), `Curve` (P6–P9; drop `varying`) | §2.0 |
| replaced | `Basic` (§2.4), `First` + `Shear.depair`, `deshear`, `TC` (§2.5), `Block` (`beta J H delta m pu a₀ b₀ t₀ m₀ m₁ relation` → V3–V6), `Orders` (→ Step 2), `Constants` (→ G5, `ratio`), `Second`, `Geometry`, `ZeroJoinHigh` | |
| not used | `Max`, `Slope` (`XJ`, `XH`), `Inflection`, `Straight`, `Ratio.solve` | the second layer of 34 (order one after a shift by a constant) does not occur: here $F_*$ vanishes on the join |

### 3.3 Every reader of zero pairing or of strength variation on the join

Zero pairing:

* `ZeroJoinEstimates:47` (`pairing_zero`, definition); `ZeroJoinFacts:25` (`speed_ne_zero`), used
  in `ZeroJoinMeridianCollar:58,68,96`, `ZeroJoinMeridianReference:210`, `ZeroJoinShrink:37`,
  `ZeroJoinStrain:131`, `Path:185`: all need only $a(t_0)\ne0$ (A2).
* `ZeroJoinMeridianCollar:49` (`pairing_profile`, `α c = 0`), passed through `meridian_collar`
  (`:100`), `meridian_inputs` (`ZeroJoinMeridianInputs:72`) to `Join.ha`; the profile itself exists
  for any value `α c = A t₀`.
* `Join:61` (`pair`) → `Join:65` (`field`), `Join:70` (`strength`) → `Trace:42` (`Path.speed`),
  `Trace:54` (`speed_an`); `Basic:14–27`; `View:114–127`; `Block:29–62`; `Pressure:56–71`;
  `Shear:57` (`depair`); `Slope` (`XJ`, `XH`); `Orders` (through `a₀ b₀ t₀ m₀ m₁`).

Strength variation / angular leaf at $t_0$:

* `Curve:128` (`varying`, from `setting.leaves`) → `Max:35,48` → `Second:20` (`Inflection.impossible`),
  `Second:45` (`View.exclude`).
* `Path:98` (`lines_return`: `angles t ht`, `act.orbit`), used by `Join.path`.
* Outside the High files (constructors of `Inputs`, not part of Proposition A):
  `ZeroJoinMeridianReference:84`, `ZeroJoinStrain:69,96` (through `AngularDefect`/03).

**Limits of the audit.** Import graph, search and reading, not a build. I did not audit the
proofs of the non-High files that build `Inputs` (`ZeroJoinMeridian*`, `ZeroJoinSlab`, …) beyond
the readers listed; that is M280's common first step.

## 4. Cost

"Reuse" = statement and proof unchanged after re-basing on `Join₀`. Lines are new or changed Lean
lines (estimates, no build).

| step | lemma | 34 (file: lemma) | new lines |
|---|---|---|---|
| §1 | `IsoJoin`, `pair'`, `field'`, `strength'`; split `Join₀` | `Join` (76 lines) | 70 |
| P1–P2 | `lines_return'`, `path` | `Path:91–193` (proof unchanged) | 15 |
| P3 | `Path.curve` | `Trace:33` reuse | 0 |
| P4–P9 | `scalar'`, `speed_an`, `T_an`, `k_an`, `eq_tangent'`, `max_point'` | `Trace:42–90`, `Curve:39–95` | 80 |
| G0 | `curved`, `turns` | `Curve:97,110` reuse | 0 |
| P10 | `trace_A`, `trace_n`, `trace_eta`, `trace_beta` | `Curve:71–86` reuse; `Constants:29` | 35 |
| — | `Point`, `Real`, `Flat`, `Scalar`, `Physical`, `Radial`, `Curvature`, `Track`, `Periodic`, `Force`, `View` (core) | reuse (about 1,330 lines) | 0 (re-basing only) |
| V1–V6 | facts in $K$ | replace `View:114–127`, `Block:29–62` | 60 |
| O0–O3 | order ideals | generalize `Orders:19` (`second_product`), `Block:71` (`dx`) | 90–120 |
| V7 | `H ∈ Z j`, `Y j H` | — | 20 |
| G1 | `T pressure = 0` | `Force:61` (`force`) | 30 |
| G2 | Lemma 1 | `Force:95` (`pressureX`), `star_TX`, `star_XT` | 50–70 |
| G3 | `2 b² H = ρ TΛ` | `Physical` identities | 10 |
| G4 | `curved'` | pattern of `Curve:97` | 50–70 |
| G5 | tower (with T4′ for the pressure) | `Constants:29–69` is the case $n=1$ at zero pairing | 60 for $j=1$; **250–400** for all $j$ |
| G6 | Lemma 2 | `Track.equal`, `max_point'`, `num_of_T` | 70–90 |
| §2.4 | `J_visible`, `delta_visible` | `Basic` (49 lines), `Trace:155` | 45 |
| §2.5 | `first'`, `quad_visible` | `Cyclic:59,70`, `Shear:27–55` reuse | 35 |
| §2.6 Step 1 | `Layer₀` | `Layer` (162 lines; four lemmas copied with `c = 0`), `Wronskian` reuse | 120–150 |
| §2.6 Step 2 | `v.layer` | `Block:64,68`, `View:77,85` reuse | 60–80 |
| §2.6 Step 3 | N1–N4, `ratio` | `Periodic:28,75,91`, `Ratio:26,38` (copied with `E`) | 65 |
| §2.6 Step 4 | `second'`, `obs_visible`, `tests` | `Second:58–70`, `Geometry:11` | 30 |
| | **inside the tests, order one** | | **sum ≈ 1,000–1,150; say 800–1,300** |
| | **all finite orders** (G5) | | **+ 250–400** |
| A2 | regular join | Mathlib Lagrange multipliers | 40–80 |
| A3 | order transfer | — | 150–300 |
| — | top theorem (as `zeroJoin_high_modes`, `ZeroJoinHigh:41`) | | 40 |
| | **Proposition A in total** | | **≈ 1,300–2,100** |

Not included: the generalization of `ZeroJoinSetting` and of the constructor of `Inputs` (A4), and
Proposition B (fixed modes).

## 5. Appendix: the same four tests at zero pairing (B4.4b)

Outside the brief; added because the result is short. Setting: 34's `Join` (with `ha : α c = 0`),
the field `setting.leaves` replaced by `chart` as in §1.1 (A1 applies; `speed_ne_zero` holds as in
34), and a new field `iso : ∀ x ∈ S, ∀ y ∈ S, f.b x = f.b y`. No order hypothesis: M181 Lemma 3.
Evidence: by hand against the source, internally checked; identities F6 of lemma1_check.py.

1. **`J`, `Δ`, `quad` hold verbatim.** `Basic` and `First` (with `Shear`, `Cyclic`, `Quartic`,
   `Force`, `Radial`) never read `varying` ([audit.txt](audit.txt), column "varying": only `Curve`,
   `Max`, `Second`). They need `path` (P1, P2), `curved`, `turns`.
2. **`obs`.** `View.constants` (`Constants:91`) holds verbatim and gives $c,d$ with `v.F = v.num c`,
   `v.F₁ c = v.num d`. Replace the rest of `View.exclude` (`Second:45`), which uses `varies` and
   `Inflection`, by:
   * Z1. $c=0$: `iso` gives $g=Tb/b=0$ on $S$, so `v.p b.g = 0` (`on_zero`), `v.F = 0` (`View.H`,
     `Block:33`).
   * Z2. $p(XH)=p(r)\,T\lambda/(2W)$ with $\lambda=p(X\,\texttt{Lam})$: G3 and `View.xt` (`View:89`);
     this is V7 for $j=1$. (`Lam` $=$ `speed^2*(1+eta)`; `Xeta` $=0$.)
   * Z3. $(Xp)|_S$ is a constant $P_1$: `pressure_TX` (`Pressure:60`) at every base point gives
     $T(Xp)=0$ on $S$; `Point.force` (`Force:61`) evaluated on $S$ shows that $(Xp)|_S$ is the
     restriction of a rotation-invariant function; paths.
   * Z4. $X\Lambda=2(bk/\rho-P_1)$ on $S$ (`pressure_force`, `Pressure:69`, evaluated), so
     `along f.X Λ` is a `Trace` (`Trace.congr`) and tracks $\lambda$. No tower.
   * Z5. G6 for $j=1$ with $\eta=0$, $\beta=k$: `v.F₁ 0 = v.num d` gives
     $T\lambda=d\,b\,(2P_1+\lambda)$ on $S$; at a maximum and a minimum point of $X\Lambda$ on $S$,
     $d\,(2P_1+X\Lambda)=0$; in both cases ($d\ne0$, $d=0$) $X\Lambda$ is constant on $S$. By Z4,
     $k=c_0\rho$ on $S$ with a real $c_0$, and $c_0\ne0$ by `curved`.
   * Z6. **Lemma 3 without the area integral.** Let $k=c_0\rho$ on $S$, $c_0\ne0$. With
     $\zeta=\langle e,x\rangle$: $T(T\zeta)=k\,T\rho$ and $T(T\rho)=-k\,T\zeta$ (in 34's variables
     $T\zeta=-n\rho$, $T\rho=t\rho$; `Tn`, `Tt`, `Radial:57,72`, `Slope:50`). So $T(T\zeta-c_0\rho^2/2)=0$ and
     $T\zeta=c_1+c_0\rho^2/2$ on $S$. At a highest point of $S$, $T\zeta=0$ (`max_point`); let
     $\bar\rho$ be its radius: $T\zeta=\tfrac{c_0}{2}(\rho^2-\bar\rho^2)$. Put
     $w=T\rho+c_0\bar\rho\,\zeta$, rotation invariant. Then
     $$Tw=-c_0(\rho-\bar\rho)\,T\zeta=-\tfrac{c_0^2}{2}(\rho-\bar\rho)^2(\rho+\bar\rho)\le0 .$$
     Along a path that returns to a rotated copy of its start (`path hx hx`, $t\ne0$), $w$ is
     monotone and takes the same value at both ends, so $Tw=0$ on the arc, $\rho=\bar\rho$ on the arc,
     $t=T\rho/\rho=0$ on the arc, hence on $S$ (`Trace.propagate`, `trace_t`), against `turns`. ∎

   M181 ends Lemma 3 with $\oint kN\,d\ell=0$ against the enclosed area; the monotone function $w$
   needs no Green formula and has the shape of `Ratio.no_one`.
3. **Cost.** P1, P2: 15 lines. Z1–Z5: 100–140. Z6: 80–130 (as `Inflection` + `Inflection.impossible`,
   which it replaces). Not used any more: `Max`, `Inflection`, `Straight`, `Curve.varying`. So the
   high-mode tests of B4.4b cost about 200–300 new lines. The fixed modes (M181 Theorem 1, second
   bullet) are not covered here.

## 6. What was not done

* No Lean build. The scratch file `lean-pressure/scratch/M287.lean` (copy:
  [scratch_M287.lean.txt](scratch_M287.lean.txt)) prints the reused statements and contains drafts
  of the ring lemmas in M181's form (with the $\pi$ terms; superseded by §2.6 Step 1, which needs
  none of them). Run it, then start with `Layer₀` and O0–O3, which need nothing from the geometry.
* A3 has a paper proof (§1.3) only; its Lean form (pull-back of `f.X` to the family's variables) is not designed.
* G1, G2, G4 are written as computations with the frame lemmas of 34; the formulas are checked
  (lemma1_check.py), but the two inner products $\langle D\,\texttt{star}[R],\cdot\rangle$ need
  `equiv` lemmas that I located (`ZeroJoinMeridianEquiv:69`, `ZeroJoinMeridianCalculus:57,80`) and
  did not check line by line.
* P5–P7 were checked by hand only.
