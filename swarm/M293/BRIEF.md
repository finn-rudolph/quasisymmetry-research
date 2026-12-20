# M293: cubic-first transport with shear lies on a conic, hypothesis (K) of M278's Theorem 1

**Rules:** `rules/LANE.md` (repository lane; write only in `swarm/M293/`).

## The problem

The user agreed on 20 Dec that this lane should prove the hypothesis (K) of M278's Theorem 1, or find where it fails.
"Fourth-order QS" means M278's **strict** notion (the user's choice).

**Setting.** We work in the real toroidal-flux Cartesian Boozer disk of `b29712d1`, with the conventions of
[X162 disk.md §1](../X162/disk.md): $B_0=\eta=1$, $I_0=0$, $k>0$, $n=w_0/g\ne0$, $l=g\varphi_B$, $D=d/dl$, $K=k^2$,
$x=-n\sigma$, $L=D\log k$, $p=x+L$, $T=\tau-I_2+n/K$, $H=j_2/n$. A **strict fourth-order jet** is P5 plus (R4) and
(R5$_0$). See [M278 result.md §1](../M278/result.md#1-the-notion-of-a-fourth-order-jet); (R4) is ACCEPTED in
[M278 REVIEW.md](../M278/REVIEW.md), verdict 1.

**Cubic first.** Degrees one and two of $\beta$ are particular, i.e. there is no first or second transported pair. The
cubic difference is $(x^2+y^2)(a_1x+b_1y)+a_3(x^3-3xy^2)+b_3(3x^2y-y^3)$ with $D(a_m+ib_m)=imn(a_m+ib_m)$, and at least
one pair is active. Then $N=(a_1-3a_3)/5$, $DN=nA$, and the third relation holds
([X158 theorem.md §1, (1)–(2)](../X158/theorem.md#1-the-change-to-level-five)).

**(K).** Assume a strict P5 jet on a real analytic arc with:
- a cubic first pair;
- moving curvature;
- $j_2\ne0$ and $p_\psi(0)\ne0$. If $\mathrm{pp}=0$, (R5$_0$) already gives $j_2b_C=0$.

Then the leading data lie on a conic: there are constants $A>1$, $\omega\ne0$, $v$ with

```math
K=A+\sqrt{A^2-1}\cos2\omega(l-l_0),\qquad \sigma=\frac{D\log k}{\omega},\qquad \tau=\omega\Big(v-\frac1K\Big),\qquad
I_2=\omega\big(v+(\lambda-1)A\big),\quad \lambda=n/\omega .
```

This is X158 Lemma L's conclusion ([places.md](../X158/places.md), (1)) with $j_2\ne0$.

**What counts as success.** Theorem 1 of M278 concerns closed embedded axes. So the closed form also suffices:
- **(K$_{\rm closed}$):** the same statement for data periodic in $l$ on a closed axis.

The lane may use periodicity. Either form, or a counterexample to either, answers the question.

On a conic the rest is done: $(\lambda,h)\in\{(2,1),(4/3,3)\}$ gives the curve $\Gamma_3$ and two isolated points
([M278 §3.3](../M278/result.md#33-cubic-first-transport-with-shear-on-the-conic); REVIEW verdicts 5, 7, 8 ACCEPTED).

## What is known

**At $j_2=0$ (`ad58b373`).** X158 proves the conic from two results:
- **Theorem A:** algebraicity over $\mathbb C(k)$ given a finite Fourier residual (`40380b5f`,
  [algebraicity.md](../X158/algebraicity.md));
- **Lemma L:** the places of the compact curve ([places.md](../X158/places.md)), built on X151's
  [Theorem J](../X151/spin.md) and [level5.md](../X151/level5.md).

X158's scope is "zero transform derivatives" ([X158 REVIEW, Scope](../X158/REVIEW.md#scope-and-conventions)).

**M278's audit with $H$ symbolic** ([§3.5](../M278/result.md#35-the-reduction-to-the-conic-with-shear); REVIEW
verdict 13 ACCEPTED). The steps of the $j_2=0$ proof transfer as follows:
- **Transfer unchanged:**
  - L §3, the leading logarithmic faces (3), (4);
  - L §4 at ratio $-3/4$, i.e. (5).
- **Changes, ratio $-1$, divergent spin:**

  ```math
  C_1=\tfrac{n^2}{8t}(-4H+4Pt^4-P-2t^4+t^2+1),\qquad N_1-\tfrac{12Jnt}5C_1=-\tfrac{2i}5Hn^3 .
  ```

  - With the first harmonic alone, the order-one equations force $H=0$, so that case is excluded.
  - With a third harmonic, the order-one equations are consistent, and $(A'+3JN)_1\equiv0$.
- **Not audited with shear:**
  - Theorem A;
  - the ordinary-pole profile table L (2), which shifts by $-H/5$ (fast) and $+H/3$ (linear tilt): see
    [X151 level5.md](../X151/level5.md#excluding-mixtures);
  - L §4 at ratios $-2/3$, $-7/16$;
  - L §5.

**The three missing steps.** M278 names them for the ratio $-1$ divergent-spin case with a third harmonic:
1. the exclusion of the fractional exponent $3/2$;
2. "every infinity has the same type";
3. L §5 (no ordinary pole beside a bounded logarithmic pole).

**First test, done for this brief: step 1 does not transfer as a local test.** Script:
[brief/half_shear.py](brief/half_shear.py) → [brief/half_shear.txt](brief/half_shear.txt). It takes X151's own
machinery (`spin_half.py`) and makes two changes:
- $P$ stays free, with $H=5/32-3P/16$ from $C_1=0$ at $g=-1/4$;
- the third-harmonic term $c\,u^{s}$, with $D\log u^s=-3Jn$, is added to $N$. In the chart it contributes
  $[z^{5/2}]=-2\delta_{3/2}[z^1]$.

At order $5/2$ this leaves $M$: $118P-96W-59=0$ and $N$: $94P+288W+337=0$, with $W=I_2n$. At $P=5/6$ these reduce
to X151's pair $144W-59=432W+623=0$. With shear they have exactly one solution:

```math
g=-\tfrac14,\quad P=-\tfrac5{14},\quad W=-\tfrac{59}{56},\quad H=\tfrac{25}{112},\quad d=\tfrac{25}{14}.
```

So step 1 needs higher orders or a global argument at this one profile point. This check is internal (one engine).

**Tools already available.**
- **Sinusoid (J4):** it carries no real third-order solution at any shear (M278 Proposition 3, accepted in outline).
  If (J1)–(J4) survive with $H$, it closes the divergent case.
- **(*) of M277:** "every real periodic P4 particular solution with moving curvature is a conic"
  ([M277 classification.md §5](../M277/classification.md#5-strata-covered-or-open-with-the-reason)). It would give
  (K$_{\rm closed}$), because the cubic pairs do not enter P4. It is unproved, and the conic stratum is complete
  (Theorems A, F there). Theorem A of X158 makes the lower state algebraic here, so (*) is only needed for algebraic
  data.
- **Engines:** X151's `spin_series.py` and `pole7.py`, with $H$ as a variable; X158's `logarithmic.py`.
- **Second engine:** X162 (`b29712d1`, [cartesian.py](../X162/cartesian.py)), and the referee's conic ring
  [M278 review/conic_x162.py](../M278/review/conic_x162.py).

## What is wanted

**Success.**
- **Result:** a proof of (K) or of (K$_{\rm closed}$).
- **What it means:** M278's Theorem 1 then holds for strict jets, conditional only on two lanes running now:
  - the jet form of "$w_0=0$ forces a circle" (M294);
  - the arithmetic of the meeting angles on $\Gamma_0,\Gamma_1,\Gamma_3$ (M292).
- **Where a counterexample could still live:** at the rational meeting points of those three curves, a set M292 is
  examining. For exact fields nothing changes: they are rigid (`9bf982ee`).

**Failure.**
- **Result:** a real moving, non-conic arc that is strict at P5 with a cubic first pair and shear, or the precise
  local configuration no argument excludes.
- **Where to look first:** the profile point above, and the integer-exponent branch at ratio $-1$ with a third
  harmonic.
- **What a candidate must also pass:** (R4) and (R5$_0$), closure, and a second engine.
- **What it would mean:** a fourth geometry for Theorem 1(b).

## Angle

Redo the parts of X158's argument that M278 lists as not audited, with $H$ symbolic, in X151/X158's engines. Do the
three missing steps and the unaudited items above. Do not take the ACCEPTED transfers as given beyond their stated
scope. The alternative is (*) for periodic algebraic data. The lane chooses.

## Setup

- **Model:** Fable 5.2, xhigh.
- **Cores:** 12–13, 3 GB.
- **Time limit:** 4 h.
- **Cluster:** allowed.

## Reading

- [M278 result.md](../M278/result.md): §1, §2 (Theorem 1, (K)), §3.3, §3.5.
- [M278 REVIEW.md](../M278/REVIEW.md): verdicts 1, 5, 8, 13 and open question 1.
- [X158 places.md](../X158/places.md), [theorem.md §1](../X158/theorem.md), [algebraicity.md](../X158/algebraicity.md),
  and [X158 REVIEW.md](../X158/REVIEW.md), sections A and L.
- [X151 spin.md](../X151/spin.md) and [level5.md](../X151/level5.md) ("Excluding mixtures").
- [M277 classification.md §1, §5](../M277/classification.md).
