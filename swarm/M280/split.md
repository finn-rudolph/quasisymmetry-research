# B4 as an assembly of companions

B4 is `QS.IsodynamicContinuation` ([draft](x316_drafts/IsodynamicContinuation.md),
[Lean](x316_drafts/IsodynamicContinuation.lean)). Sources: [X186 proof](../X186/proof.md),
[rotation](../X186/rotation.md), [sources](../X186/sources.md), [check](../X186/review/check.md),
[M181 proof](../M181/proof.md), [M186 shell check](../M186/review/shell.md). Numbers B4.1–B4.5 follow
[plan §4](../../rounds/R25/rigidity_formalization/plan.md#4-the-sub-split-of-b4-a-first-cut).
Proofs: [B4.1](proofs/B4.1.md), [B4.2](proofs/B4.2.md), [B4.3](proofs/B4.3.md),
[B4.4](proofs/B4.4.md), [B4.5](proofs/B4.5.md).

## 1. Three changes to the first cut

1. **One joint family, no global marking.** X186 §1 extends the translation $Z$ over the whole
   interval in "one transported marking". B4 does not need that. The frontier argument is local,
   and 01 (`HasJointAtlas.local_family`) gives a joint family on a neighbourhood of the frontier
   surface. So every local companion takes one family $X$ on its whole label interval as a
   parameter, and $Z$ is the translation by a fixed integral vector **in that family**. No gluing
   of families is needed anywhere in B4. (B3 needs a global family for other reasons.)
2. **Flatness without Fourier coefficients.** "The nonzero frequencies of $|B|^2$ have zero
   transverse jet" is stated as: for every $j$ the derivative $\partial_t^j\,|B|^2(X_t(u))$ at
   $t_0$ does not depend on $u$. The three frontier cases are then the three values of the least
   $j$ at which this fails ($0$, finite $\ge1$, none), which is pure logic. The persistence
   arguments of X186 §1 ("a nonzero Fourier coefficient persists") become Taylor expansions of this
   function of $(t,u)$. No Fourier series enters B4.1–B4.4.
3. **The rotation is identified with a translation once**, in B4.1b, and only the assembly B4.2
   uses it. The local companions start from the translation $Z$ and its agreement with the rotation
   field on the known side. B4.3 matches 02's generator $K$ with $\pm Z$ by the invariance of the
   strength (B4.1c). The plan had the identification inside B4.3.

## 2. New definitions

All in a new file `QS/Defs/FamilyTranslation.lean`. Existing definitions are used as they are.
Recall `HasAngularOrbit Φ K X M N ε`: with $k=\varepsilon(N,M)$, $K(X(u))=DX(u)k$ and
$\Phi_v(X(u))=X(u+vk)$ for all $u,v$.

```lean
/-- Translation of the angles of one joint family by the fixed integral vector (N, M). -/
structure IsFamilyTranslation (V : Set E3) (B : E3 → E3) (s : E3 → ℝ) (I : Set ℝ)
    (X : ℝ → ℝ × ℝ → E3) (M N : ℤ) (Φ : ℝ → E3 → E3) (Z : E3 → E3) : Prop where
  family : IsJointFamily V B s I X
  coprime : Nat.Coprime M.natAbs N.natAbs
  action : IsFreeCircleAction V Φ Z
  orbit : ∀ t ∈ I, HasAngularOrbit Φ Z (X t) M N 1

/-- In the family X, the transverse derivatives of the squared strength at t₀ of order ≤ n
are constant on the surface. Order 0 says that the surface is isodynamic. -/
def HasFluxStrengthJet (B : E3 → E3) (X : ℝ → ℝ × ℝ → E3) (t₀ : ℝ) (n : ℕ) : Prop :=
  ∀ j ≤ n, ∀ u u' : ℝ × ℝ,
    iteratedDeriv j (fun t => strengthSq B (X t u)) t₀ =
      iteratedDeriv j (fun t => strengthSq B (X t u')) t₀

/-- The hypotheses common to the three local companions. -/
structure FrontierSetting (V : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ)
    (X : ℝ → ℝ × ℝ → E3) (M N : ℤ) (Φ : ℝ → E3 → E3) (Z : E3 → E3) (o e : E3) (t₀ : ℝ) :
    Prop where
  band : IsRegularBand V B p s I
  quasisymmetric : ∀ t ∈ I, IsQuasisymmetricOn (leaf V s t) B s
  translation : IsFamilyTranslation V B s I X M N Φ Z
  unit : ‖e‖ = 1
  mem : t₀ ∈ I
  known : MatchesRotationOn V s (I ∩ Set.Iio t₀) Z o e ∨
    MatchesRotationOn V s (I ∩ Set.Ioi t₀) Z o e

/-- The common conclusion: agreement on a two-sided neighbourhood of t₀. -/
def FrontierSetting.Continues ... : Prop :=
  ∃ E : Set ℝ, IsBandInterval I E ∧ t₀ ∈ E ∧ MatchesRotationOn V s E Z o e
```

Remarks for the statement lane.

* `HasFluxStrengthJet` depends on the family only through reparametrizations
  $u\mapsto Lu+d(t)$, which preserve it (lower orders constant in $u$ kill the extra terms). The
  companions do not need this: each is stated for one family.
* The definitions deliberately avoid a "transverse order" function. Finite order is
  `HasFluxStrengthJet B X t₀ 0 ∧ ∃ n, ¬ HasFluxStrengthJet B X t₀ n`.
* `IsFamilyTranslation` on a sub-band: if `IsBandInterval I E`, restrict everything to
  $V_E=\{x\in V:s(x)\in E\}$. The restriction lemmas for `IsRegularBand`, `IsJointFamily` and
  `IsQuasisymmetricOn` are needed by B4.2 and B4.3 (35's proof has the first, in
  `propagate_interval`).

## 3. The companions

Throughout, $F=|B|^2$ (`strengthSq B`), $R$ = `rotationField o e`, $T_v$ = `rotatePoint o e v`,
$Q_v$ = `rotateVector e v`, $S_t$ = `leaf V s t`, $V_E=\{x\in V: s(x)\in E\}$.

### B4.1 Translation (four statements, one lane or two)

**B4.1a `QS.FamilyTranslation`.** Let $V,B,p,s,I$ be a regular band, $X$ a joint family on $I$ and
$(M,N)$ coprime integers. Then:

1. there are $\Phi,Z$ with `IsFamilyTranslation V B s I X M N Φ Z`;
2. for any such $\Phi,Z$ and all $x\in V$, $v\in\mathbb R$:
   $s(\Phi_vx)=s(x)$, $\;Ds(x)Z(x)=0$, and with $Y=B/F$,
   $$D\Phi_v(x)\,Y(x)=Y(\Phi_vx),\qquad \det D\Phi_v(x)=F(x)/F(\Phi_vx);$$
3. there are smooth $A,w:I\to\mathbb R$ with $\langle B,Z\rangle=A\circ s$ and
   $B\times Z=(w\circ s)\nabla s$ on $V$, and $A(t)^2+w(t)^2>0$ for every $t\in I$.

**B4.1b `QS.RotationIsTranslation`.** Let $V,B,p,s,I$ be a regular band, $X$ a joint family on $I$,
$\|e\|=1$ and `IsRotationSymmetry V ∅ B s I o e`. Then there are integers $M,N$ with
`IsFamilyTranslation V B s I X M N (rotatePoint o e) (rotationField o e)`.

**B4.1c `QS.SymmetryOfMatch`.** Let $V,B,p,s,I$ be a regular band with
`IsFamilyTranslation V B s I X M N Φ Z`, $\|e\|=1$, and $E$ a band interval of $I$ with
`MatchesRotationOn V s E Z o e`. Then `IsRotationSymmetry V_E ∅ B s E o e`, and
$\Phi_v=T_v$ on $V_E$ for every $v$.

**B4.1d `QS.TranslationDefect`** (identities (1) of X186 §2). In the setting of B4.1a.2 put
$\sigma(x)=D(\log F)(x)Z(x)$. Then on $V$:

1. $[Z,B]=\sigma B$ and $\operatorname{div}Z=-\sigma$;
2. there is a smooth $\lambda:V\to\mathbb R$ with
   $\langle DB(x)Z(x),\xi\rangle+\langle B(x),DZ(x)\xi\rangle=\lambda(x)\langle\nabla s(x),\xi\rangle$
   for all $\xi\in\mathbb R^3$ (this is $\mathcal L_ZB^\flat=\lambda\,ds$);
3. $\big(D\lambda(x)B(x)\big)\nabla s(x)=-\sigma(x)\nabla p(x)$;
4. $\int_0^{2\pi}\sigma(\Phi_vx)\,dv=0$ and $\int_0^{2\pi}\lambda(\Phi_vx)\,dv=0$;
5. for $v=Z-R$: $\operatorname{div}v=-\sigma$ and
   $\langle Dv(x)B(x),\xi\rangle+\langle B(x),Dv(x)\xi\rangle
   =\lambda(x)\langle\nabla s(x),\xi\rangle-\sigma(x)\langle B(x),\xi\rangle$.

Where $w\ne0$, X186's $h_a$ is $-\lambda/w$ and $\Psi=\int w\,ds$. The form with $\lambda$ avoids the
division and holds on all of $V$.

### B4.2 Frontier (the assembly)

**B4.2 `IsodynamicContinuation_of`.** 01 ∧ B4.1a ∧ B4.1b ∧ B4.1c ∧ B4.3 ∧ B4.4 ∧ B4.5 ⟹
`QS.IsodynamicContinuation`. A proof-internal theorem in the pattern of `propagateRotation_of_joins`
([PropagateRotation.lean:86](../../lean-pressure/QS/Proofs/PropagateRotation.lean#L86)). It imports
statements only.

### B4.3–B4.5 The three local companions

Each assumes `FrontierSetting V B p s I X M N Φ Z o e t₀` and concludes `Continues`.

| Companion | Extra hypothesis | Words |
|---|---|---|
| **B4.3 `QS.VaryingFrontier`** | `¬ HasFluxStrengthJet B X t₀ 0` | the strength varies on $S_{t_0}$ |
| **B4.4 `QS.FiniteOrderFrontier`** | `HasFluxStrengthJet B X t₀ 0 ∧ ∃ n, ¬ HasFluxStrengthJet B X t₀ n` | $S_{t_0}$ is isodynamic, of finite transverse order |
| **B4.5 `QS.FlatFrontier`** | `∀ n, HasFluxStrengthJet B X t₀ n` | all transverse jets of $F$ at $S_{t_0}$ are flux functions |

In words, B4.5: *Let a regular band with quasisymmetry on every surface have a joint family $X$ on
$I$, and let $Z$ be the translation by the primitive vector $(N,M)$ in $X$. Let $t_0\in I$, and let
$Z$ equal the generator of the rotations about $o+\mathbb Re$ on all surfaces of $I$ below $t_0$ (or
all above). If every transverse derivative of $|B|^2$ at $S_{t_0}$ is constant on $S_{t_0}$, then
$Z$ equals that generator on all surfaces of an open interval around $t_0$.* B4.3 and B4.4 read the
same with their hypotheses on $S_{t_0}$.

No hypothesis says on which side the unknown surfaces vary, how the isodynamic set looks, or that
the phases agree. The known side can itself contain isodynamic surfaces.

## 4. Dependency graph

```
01 JointBoozerAtlas ──────────────────────┐
                                          ▼
B4.1a ──► B4.1b ───────────────────────► B4.2 ──► B4 = QS.IsodynamicContinuation
   │                                      ▲
   ├────► B4.1c ──┬─► B4.3 ───────────────┤   (B4.3 also uses 01, 02, 35)
   │              ├─► B4.4 ───────────────┤   (B4.4 also uses 01, 31; reuses the proof of 34)
   └────► B4.1d ──┴─► B4.5 ───────────────┘   (B4.5 uses no proved companion beyond B4.1 and 01)
```
B4.2 also uses B4.1a and B4.1c directly. B4.4 and B4.5 use both B4.1c and B4.1d.

| Companion | Uses (proved statements) | Size (Lean lines, my estimate) | Can start |
|---|---|---|---|
| B4.1a | band, family; reuse of 02's construction (`RegularAction*`, `JointBoozerActionVector`) | 600–1,200 | now |
| B4.1b | B4.1a | 500–1,000 | now |
| B4.1c | B4.1a.2 | 200–400 | now |
| B4.1d | B4.1a; pattern of 03 (`AngularDefect*`) | 600–1,200 | now |
| B4.2 | all statements | 300–600 | when B4.1–B4.5 are frozen |
| B4.3 | 01, 02, 35, B4.1c | 400–800 | now |
| B4.4 | 01, 31, B4.1a, c, d; see [B4.4](proofs/B4.4.md) | 6,000–12,000, of which a large part adapts 34 | after its sub-statements are frozen |
| B4.5 | 01, B4.1c, d; see [B4.5](proofs/B4.5.md) | 20,000–35,000 in about twelve sub-companions | sub-companions J1, J2, C, G now |

The proof lanes of B4.1a–d, B4.3 can run in parallel at once: each needs only the statements of the
others. B4.4 and B4.5 are independent of each other and of B4.3.

## 5. Sub-companions

B4.4 splits in three ([B4.4](proofs/B4.4.md)): **B4.4a** common line (new, short), **B4.4b** zero
pairing (M181 Theorem 1: 34's proof with two lemmas replaced), **B4.4c** nonzero pairing (M181
Theorem 2: Propositions A and B).

B4.5 splits in twelve ([B4.5](proofs/B4.5.md) §2): **J1** join geometry, **J2** shear, **C** error
calculus, **G** level map, **R** rows, **E1a–c** rotation estimate, **S** components and exact
phase, **O** observations, **E2a** high-mode sources, **E2b** fixed frequencies, **Σ** summation.

Where each proof is written:

| Sub-companion | File | State |
|---|---|---|
| B4.4a | [B4.4 §3](proofs/B4.4.md#3-proof-of-b44a) | complete step list |
| B4.4b, B4.4c | [B4.4 §5](proofs/B4.4.md#5-outline-of-b44b-and-b44c-with-the-reuse-of-34) | statements, outline against M181, reuse map of 34; not expanded |
| J1 | [B4.5_J1.md](proofs/B4.5_J1.md) | complete step lists, with the jet facts quoted by other files |
| J2 | [B4.5_shear.md](proofs/B4.5_shear.md) | complete; a new route, needs a referee |
| C | [B4.5 §3](proofs/B4.5.md#3-the-error-calculus-c) | complete |
| G, R, E1a, E1c, S, O.2–O.3, E2a, Σ | [B4.5_expansions.md](proofs/B4.5_expansions.md) | step lists; R's identities are those of rows.py |
| E1b | [B4.5_E1b.md](proofs/B4.5_E1b.md) | complete given R.1–R.6 |
| O.1, E2b | [B4.5_E2b.md](proofs/B4.5_E2b.md) | complete given R, S, O.3, O.4 |
| O.4 | [B4.5_O4.md](proofs/B4.5_O4.md) | complete given J1 and the three facts of the shear file |
