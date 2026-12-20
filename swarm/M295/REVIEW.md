# M295 review: closed-form analytic field QS on one non-revolution torus

Referee: Claude Opus 5.5, 20 Dec 2026, cores 10–11. I read `BRIEF.md`, `BRIEF_NOTES.md`, `INBOX.md`, `NOTES.md`, `result.md` (it supersedes `result_1.md`; I diffed the two, and nothing in `result_1.md` was withdrawn), every script, and the graph facts the lane cites. My scripts and logs are in [review/](review/). They are not committed.

**Summary.** The lane found no example, analytic or smooth. That is the brief's second outcome. Its exclusions check out:
- The decisive ones are **K3** and **KC**: in class $\mathcal K$ with finitely many line-time harmonics, an (R) torus is a torus of revolution. I re-derived both independently, so they are ACCEPTED. KC is ACCEPTED for $K\le6$ and accepted in outline for every $K$.
- The vacuum theorems **A, A-mirror, A′, A″** are short and correct. ACCEPTED.
- The reflection-class exclusions are exact for the listed families. They are slices only for the general cubic and for three wires.

The lane says that $K\ge4$ is open. In the **analytic** class this case closes. The X170 orbit lemma (resonant.md §1) needs no shear: shear only gave X170 an analytic torus. Combined with 4465763a and KC, it covers every $K$ (see Important).

None of this bears on whether an example exists. Nonsymmetric single-torus examples are already proved (X141, X144, X148). The exclusions constrain the form of a closed-form example, and only within a line-time Fourier ansatz.

---

## Verdicts

Reruns: `review/rerun.sh` runs every lane script except `hm_chart.py` (900 s) and `k4_survey.py`. All of them exit 0 in about 2 min in total. `circle_general.py 6` was run separately ([review/circle_general6.txt](review/circle_general6.txt)). Each output is byte-identical to its section of the committed `.txt`, by md5 of the output lines: k1, k2, k3_lines (all six families), k3_shape, k3_circle, k3_circle2, circle_general for $K=3,\dots,6$, tower, exclude (quad, cubic1, x141ray, circle) and k3_classify_check ([review/rerun.log](review/rerun.log)).

### Vacuum, finite line-time spectrum (§2)

| # | Statement and scope | Grade | Evidence |
|---|---|---|---|
| A | $B=\nabla(\varphi+h)$, $h$ entire harmonic (holomorphic on $\mathbb C^3$). If a closed line is a Laurent polynomial in $e^{i\tau/m}$ in line time, then $h$ is constant on it. | **ACCEPTED** | Proof read line by line, result.md:85–95. $e^{2iH}=c't^{2m}\eta/\xi$ on $\mathbb C^*$. The rational right side has no zeros or poles there, so it is a monomial $c''t^n$. Single-valuedness of $H$ ($\oint H'=0$) gives $n=0$. Every closed line links the axis, because its period in $\tau=\Phi$ is $2\pi\times$(winding). |
| A-mirror | Reflection class ($h$ odd in $y$), $h$ entire. If one invariant torus around the axis has every line a trigonometric polynomial in line time (degrees may vary), then $B=\nabla\varphi$. Covers (R) and (T). | **ACCEPTED** | Each line crosses $P=\{y=0,x>0\}$, where $h=0$. So $h|_S=0$, and $h\equiv0$ by the maximum principle in the solid torus and analyticity. |
| A′ | Wire + entire. If all lines through an open set are closed trigonometric polynomials, then $B=\nabla\varphi$. | **ACCEPTED** | $B\cdot\nabla h=0$ continues to $\mathbb R^3\setminus\{z\text{-axis}\}$. Then $h_\varphi=-r^2|\nabla h|^2$ and $\oint h_\varphi\,d\varphi=0$. |
| A″ | $B$ with entire components, any current and pressure. A closed trigonometric-polynomial line has $\lvert B\rvert$ constant on it. | **ACCEPTED** as stated | $F(L)\cdot(-t^2L'\cdot L'/m^2)=1$ continues to $\mathbb C^*$, so $t^2L'\cdot L'$ is a monomial, positive on $\lvert t\rvert=1$. The parenthetical example "any solution of $\operatorname{curl}B=\lambda B$ on all of $\mathbb R^3$" (result.md:111) needs a citation for the entire extension: harmonicity-hull results for constant-coefficient elliptic operators (Lelong; Kiselman). I believe it is true, but did not check a source. |
| HM | Harmonic-morphism charts $\zeta-t^2\bar\zeta+2tz=th(t)$, $\Phi=\arg t$, have $d+1$ line-time harmonics for polynomial $h$ of degree $d$. At $d=1$ there is no (R) line unless $h_1=0$. | degree 1 exact (`hm_chart.txt` read, not rerun), CLAIM beyond | As an *exclusion* this adds nothing: it is the López class with $d=1$, $g=th(t)$, which **c88d7cfc** excludes for any holomorphic $g$ on the annulus, not only rational $g$ (result.md:47, 305 understate this). Its value is the observation that A′ does not extend to all vacuum fields. |

### Class $\mathcal K$, finite line-time harmonics, any smooth $\lambda$ (§3)

Setting: (1.1), with $\lambda$ an arbitrary smooth function on $D$. I checked that (1.1) is equivalent to class $\mathcal K$ with $\operatorname{curl}B=\lambda B$, $\lambda=\lambda(y)$: $L_{X_\tau}B^\flat=0$ needs $p$ constant, and $L_{X_\tau}\iota_B\mathrm{vol}=0$. No result here uses analyticity.

| # | Statement and scope | Grade | Evidence |
|---|---|---|---|
| K1 | A one-harmonic chart is $c\nabla\varphi$ or the planar confocal-ellipse field. | **accepted in outline** | I re-derived steps 1–2 by hand: the first harmonics give $a\cdot\partial x_0=b\cdot\partial x_0=0$, and $\partial S=-2\beta C$, $\partial C=2\beta S$ give $e$ constant, hence $\beta=-d\chi/2$. Steps 3–4 (Bishop frame, straight centre line) I read only. `k1_check.py` part 1 reruns with 11 PASS. |
| KK (i) | $\partial_iq=2iK\beta_iq$ for $q=c_K\cdot c_K$. So either $q\equiv0$, or the field is vacuum with $\lvert q\rvert$ constant and has no (R) line. An (R) line, or $\lambda\not\equiv0$, makes $c_K$ null everywhere. | **ACCEPTED** | Re-derived (harmonic $2K$ of $X_i\cdot X_\tau$). |
| KK (ii) | $p\,(a+iK\beta)\wedge b=0$ for $K\ge2$. | CLAIM | `k2_check.py` part 6 reruns. I did not re-derive it, and nothing below uses it. |
| K2 | $\le2$ harmonics: every curve of (R) lines spans a surface of revolution, with the lines as parallels. | **ACCEPTED** | Step 1 re-derived: two orthogonal null vectors in $\mathbb C^3$ are proportional. Then $c_1\bar c_2$-nullity forces $c_2=0$; $c_1=0$ would give period $\pi$. Steps 2–5 are KC at $K=2$, checked independently (below). |
| K3 | $\le3$ harmonics, $C$ closed: $S_C$ is a torus of revolution, with the lines as parallels. | **ACCEPTED** | Step 1 (the six families): **I re-derived the classification by hand.** With $d_3=n_+$, $d_2=\mu n_++\gamma e_3$ (no $n_-$ part, by harmonic 5) and $B=-\gamma^2/4$, the cases are: $\gamma=0,\mu=0$ (F1); $\gamma=0,\mu\ne0$, which forces $\lvert D\rvert=2$ (F2); $\gamma>0$, $\mu=0$, which forces $A$ real with $A(4-\gamma^2)=0$ (F3a, F3b); $\gamma>0$, $\mu\ne0$, which forces $e^{-4i\psi}=1$ and $\lvert\mu\rvert^2\gamma^2=16-\gamma^4$ (F3c, F3d). The list is complete. $d_1\ne0$ always, so $I$ is smooth on $C$. Step 2: see the independent check below; the lane's exact minors cover every parameter value (rerun). Step 3: the maximum argument is sound, and I recomputed $\partial_{W_2}I$ independently. In my normalisation of $W_2$ it is $-128(q^2+4)/(q^2(q^2+8)^2)$ on F1 and $-64/q^4$ on F3a. These differ from the lane's by a factor that depends on $q$ and never vanishes. Both are nonzero for $q>0$. Steps 4–6 are KC at $K=3$. |
| KC | Any $K$: if the lines of $C$ are circles run uniformly, then $S_C$ is of revolution. Local along $C$; closedness is not needed. | **ACCEPTED for $K\le6$; accepted in outline for every $K$** | Lane: symbolic identities for $K=3,\dots,6$, in all parameters (rerun, all PASS). The by-hand step for general $k$ is uniform. I checked the structure of volume harmonic $k$: only $b_{k-2},b_{k-1},b_k$ enter, and $\det(e_3,b_{k-2},n_+)=-2iy_{k-2}=-2ix_k$. Independent check below, $K=2,\dots,6,8,10$. |

**Independent check of KC** ([review/kc_linear.py](review/kc_linear.py), [kc_linear.txt](review/kc_linear.txt), [kc_linear_noE6.txt](review/kc_linear_noE6.txt); 3–40 s per $K$):
- I wrote the equations from (1.1) directly, not from the lane's frame relations. Unknowns at a base point of $C$ are $b_k=\partial_nc_k$, $\partial_s\partial_nc_k$, $\beta_n$, $\partial_s\beta_n$, $\partial_n\beta_s$ and $\mu$. The equations are $T_s$, $T_n$ and $\partial_sT_n$ at the point, the volume equation, and $\partial_nT_s$. They are linear homogeneous once $(\partial_sc_0,\alpha,\gamma)$ are fixed.
- At 3–6 random rational points and 4 special points ($\ell=0$, $\alpha=0$, $\gamma$ real or imaginary), for $K=2,3,4,5,6,8,10$: $\gamma\ne0$ forces $\mu=0$ **pointwise**. The lane's open-set step $\partial_sb_j=0$ on $U_1$ is not needed. The check succeeds **even without the nullity of $c_K$** (Lemma KK).
- Control: with $\gamma=0$, $\mu$ stays free.
- Exact over $\mathbb Q$.

**Independent check of K3 steps 2–3** ([review/k3_kernel.py](review/k3_kernel.py), [k3_kernel.txt](review/k3_kernel.txt), 50 s):
- I used my own parametrisation (F2 normalised with $D=2i$), with real unknowns.
- Kernel dimensions at five rational parameters: 2, 1, 2, 1 for F1, F2, F3a, F3b.
- F3c, F3d: a 40-digit SVD on the grid $q=j/200$, $j=20,\dots,399$. The kernel is span($X_\tau$), with a singular-value gap of at least $10^{33}$. Below $q=0.1$ the second singular value decays like $q^5$; that is a degeneration of the normalised curve, not a zero.
- Constant speed holds in every family.

### Reflection class (§4)

| # | Statement | Grade | Evidence |
|---|---|---|---|
| T | Tower $1/\lvert B\rvert=w+N_2\tau^2+N_4\tau^4$ along the line through $(x,0,z)$. | $N_2=-w^2\Delta w/2$: **ACCEPTED** (re-derived by hand from $\Phi=gy-\Delta g\,y^3/6$ and the $O(\tau^2)$ drift). $N_4$: **accepted in outline** | `tower.py` checks $D^2F$, $D^4F$ by direct differentiation along the field on 6 random rational 4-jets (rerun, 24 s). |
| E1 | No (R) torus for: $h$ of degree $\le2$; the three homogeneous cubic modes; $b\,r^2+c\,r^2(6z^2-r^2)$; two circle-seed rays; at every amplitude. | `quad`: **ACCEPTED** (uses only $Z_1$). The rest: **accepted in outline** (they use $N_4$) | Reruns are identical. The resultant logic is correct for every parameter value: a degree drop in one polynomial multiplies the specialised resultant by a nonzero power of a leading coefficient, and a drop in both makes it vanish. No exception is missed. The case $b_2=0$ of `quad` is the $z$-independent field; it is closed by *planar rigidity*, which I checked: $\operatorname{Re}(f+\log f')$ is harmonic inside the line, given $B\ne0$ there. |
| E2 | General cubic; three coplanar wires. | **CLAIM** | 8 random slices each, nothing about exceptional values. |
| Lemma B, *harmonic $w$* | Structure for polynomial $h$. | CLAIM | Not checked. |

I checked one point not spelled out in §1b. In the reflection class every axis-linking line is closed, so any (R) torus is $S_C$ with $C=S\cap P$. No reflection symmetry of $S$ needs to be assumed. The (T) case rests on M183 C2 and X149; that step is accepted in outline.

### Other classes (§5)

| # | Statement | Grade | Note |
|---|---|---|---|
| H | Degree-0 homogeneous vacuum potentials: no candidate without symmetry. | **accepted in outline** | (T): every line of a candidate has the same $F$ range, so $\rho$ is a function of the line's spherical trace, and the candidate curve is a graph over an interval of stream-function values. (R): scaled copies of a closed $C$ sweep an open set (a closed curve is never invariant under translation in $\log\rho$), and then edee85c6 applies. |
| P | $B=\nabla\psi\times x$, $\psi=\operatorname{Re}(e^{-i\Theta(\rho)}G(\xi))/\rho$, is force-free with $\lambda=\pm\Theta'$. | identities exact (rerun, 18 PASS); no-torus statement CLAIM | |
| CK fields | $B=\xi_c/\lvert\xi_c\rvert^2$ | identity exact (rerun); round-$S^3$ remark CLAIM | |
| §1a | Vacuum (R) is a shape problem; a local field exists near any analytic $S$ with the (R) foliation (Cauchy–Kovalevskaya). | **accepted in outline** | The Cauchy data $\Phi\lvert_S=\tau$, $\partial_\nu\Phi=0$ give $\lvert\nabla\Phi\rvert^2\lvert_S=\lvert\nabla_S\tau\rvert^2=F(\sigma)$. |
| K4 survey | Numerical. | numerical | See Errors 4. |

## Errors and overstatements

1. **result.md:47 and 305**, "c88d7cfc ... with rational data". This understates c88d7cfc. The fact covers $d=1$ with any holomorphic $g$ on an annulus, so it excludes every HM chart with holomorphic $h$, not only rational $h$.
2. **result.md:45–49, §6.2 (412–420), §10.1 (476–486)**, "open for $K\ge4$". This is correct only for **smooth** fields. In the analytic class, $K\ge4$ follows from tools already accepted in the graph (see Important). The lane followed the brief addendum, which said a63fcd5b is "Not covered" at zero shear. That reading is too narrow.
3. **result.md:441–442**, "Theorem A-mirror and the tower are exactly statements about that local piece". A, A′ and A-mirror are **global**: $h$ entire, harmonic in the solid torus. A flat profile away from $S$ removes their hypothesis. Only the tower conditions are local at $S$. Correct statement: a flat profile away from $S$ leaves only the local tower obstruction. Theorems A, A′ and A-mirror then no longer apply.
4. **result.md:481–486 and NOTES 3g**, the $K=4$ "curve with a second variation". I reran the search with the lane's seed and refined at 40 digits ([review/orbit_k4_mp.py](review/orbit_k4_mp.py)):
   - Gauss–Newton on the joint system (constant speed, (i), (ii), normalisation) does not converge quadratically. The residual falls only to $1.8\cdot10^{-11}$.
   - $\lvert d_3\rvert$ drifts from $0.0027$ to $5\cdot10^{-5}$, and $\lvert d_2\rvert$ from $0.094$ to $0.032$.
   - So the point may approach a degenerate configuration rather than an isolated exact curve. "The lines that can sit on an (R) curve form a thin special set" is not supported as stated.
   - This is numerical only, and the lane labels it so. No theorem depends on it.
5. **result.md:111**: the entire extension of constant-$\lambda$ Beltrami fields on $\mathbb R^3$ needs a citation (see A″).
6. **Statement of K3 (result.md:206–209)**: the hypothesis is stronger than the proof needs. Steps 1–3 use only that the lines **of $S$** have degree $\le3$. The chart hypothesis enters only through KC, and there any finite number of harmonics near $C$ suffices.

Nothing in the lane contradicts an accepted fact.

## Relation to the graph

| Result | New? | Related facts |
|---|---|---|
| A, A-mirror, A′, A″ | **New** | Single-torus exclusions in the wire + entire class, by a known technique: Laurent continuation to $\mathbb C^*$, as in X170 resonant.md §1 and 97d4a312. X149 (35a48f9c, fefb7665, 14ac0715) excludes only $M=0$ in a broader class. c88d7cfc and 2229f7c4 concern harmonic-morphism data. |
| K1 | **New** | Classification of one-harmonic class-$\mathcal K$ charts. |
| KK (i) | **New** | |
| K2, K3, KC | **New** | The zero-shear class-$\mathcal K$ counterpart of a63fcd5b, which needs shear. In the **analytic** class, the "lines are circles" half of K3 already follows from the X170 orbit lemma with 4465763a (Important). K3 is new as a **smooth** statement. **KC is new in both classes**: X170 resonant.md §§2–3 treats circles only with shear, and only through a logarithmic obstruction under a bandwidth hypothesis on $F_s$. |
| HM | Not new as an exclusion | c88d7cfc. |
| T, E1, E2 | **New** | Explicit exclusions in the reflection class. |
| H | Extends the homogeneous subcase of c88d7cfc and fed719ab to arbitrary holomorphic data. | edee85c6. |
| P | New explicit force-free family with a free profile; it has no tori. | Possibly in the literature; I did not search. |

**Against M275's isolated selections** (M275 REVIEW, "Isolated selections"; `review/selections.md`):
- **No overlap.** Those results need QS on a *sequence* of tori shrinking to the axis, with no ansatz. They conclude constant axial strength, $m\ne0$, $\lvert m\rvert=1$ without a curvature zero, and thinness at curvature zeros.
- M295 needs *one* torus at finite size, inside an explicit ansatz: finite line-time spectrum, specific potentials.
- Neither implies the other, and nothing in M295 bears on d26e56f8 or 90812a34.

**Proposed graph text** (the graph merge copies it):

> **Finite line-time harmonics and resonant tori at zero shear (M295 K2, K3, KC)** — proved, ACCEPTED (M295 REVIEW).
> Class $\mathcal K$ as in 93bf8dad: constant pressure, a one-turn product chart $X:D\times\mathbb R/2\pi\to U$,
> $X_\tau=B/|B|^2$, $\operatorname{curl}B=\lambda B$ with $\lambda$ any smooth function on $D$; smooth, no analyticity.
> Let $X=\sum_{|k|\le K}c_k(y)e^{ik\tau}$ near a curve $C\subset D$ along which $|B|$ is constant on each line.
> (KC) If the lines over $C$ are circles run uniformly, $X(C\times S^1)$ is a surface of revolution with the lines
> as parallels; this holds for every $K$ and pointwise along $C$ (ACCEPTED for $K\le6$; for every $K$ accepted in
> outline: the lane's uniform induction, independent checks at $K=8,10$). (K3) If every line over a closed $C$ has
> degree $\le3$, all are circles, so $S_C$ is a torus of revolution. (K2) The same for $\le2$, locally. Evidence:
> `swarm/M295/result.md` §3; `k3_lines.py`, `k3_shape.py`, `circle_general.py` (exact, rerun); referee
> re-derivation of the line classification and independent checks `swarm/M295/review/kc_linear.py`, `k3_kernel.py`.
> Relates to a63fcd5b (the same with shear) and to the referee extension below.

> **Trigonometric lines in wire-plus-entire vacuum fields (M295 A, A-mirror, A′, A″)** — proved, ACCEPTED.
> $B=\nabla(\varphi+h)$, $h$ harmonic and entire on $\mathbb C^3$. A closed line that is a trigonometric polynomial
> in line time has $h$ constant on it. Hence: in the reflection class ($h$ odd in $y$) one invariant torus of such
> lines forces $B=\nabla\varphi$ (either QS type); without a mirror an open set of such lines forces $B=\nabla\varphi$;
> in any field with entire components such a line has $|B|$ constant. Files: `swarm/M295/result.md` §2.

> **Two-jet exclusions in the vacuum reflection class (M295 tower, E1)** — exact. `quad` ACCEPTED, the rest accepted
> in outline: there is no (R) torus for $h$ of degree $\le2$, the homogeneous cubic modes, the two-term mode-2 seeds
> $b r^2+c r^2(6z^2-r^2)$, or the circle-seed rays, at every amplitude. General cubic, three wires: CLAIM on slices.
> Files: `swarm/M295/tower.py`, `exclude.py`, `exclude.txt`.

> **(open, referee CLAIM) Analytic class $\mathcal K$: trigonometric lines on an (R) torus are circles.** See Important.

## Open questions

1. **Smooth, $K\ge4$.** Let $S_C$ be an (R) torus in a smooth class-$\mathcal K$ chart with finitely many harmonics, and suppose its lines are not circles. Must it be a torus of revolution? The analytic case closes (Important). For the smooth case, a local version of the extrinsic-isometry argument would suffice: a strip with a $\tau$-invariant metric and trigonometric orbits. orbits.md §3 is local except for the periodicity of $\lvert q_j\rvert$.
2. **Is finiteness needed in KC?** Is there a class-$\mathcal K$ field, possibly only local near $S$, with an (R) torus of *tilted* circles ($\gamma_s\ne0$), whose chart necessarily has infinitely many harmonics? A local Cauchy–Kovalevskaya construction would show that the finite-harmonic hypothesis is essential.
3. **Nonsymmetric force-free finite-harmonic charts.** Does any class-$\mathcal K$ chart with finitely many line-time harmonics and $\lambda\not\equiv0$ lack symmetry? If none exists, K2, K3 and KC are vacuous in the force-free case. The lane's examples are vacuum or planar. The classification is not done even for $K=2$.
4. The lane's item: does an entire Beltrami field with $B\cdot\nabla|B|=0$ have a symmetry?

## What it answers

- **The user's question is not answered positively.** No closed form was found.
- **Premise.** The brief was well posed and served the user's request, which lies outside R25's aim. Its addendum was correct about what the graph excludes, with one exception: it marked a63fcd5b "Not covered" at zero shear, but the orbit-lemma half of it needs only an analytic torus.
- **Does "no closed form in these classes" say anything about existence?** No.
  - Existence of a nonsymmetric equilibrium QS on one torus is already proved: X141 99f4cd15, X144 a808ac75, X148 d4dd018b, analytic to the axis by 2c218e3f and 7a6b145b.
  - The excluded classes are *ansatz* classes: a line-time Fourier chart, or specific potentials. They are not "closed form" in the brief's sense, and they do not contain it. A closed-form field built from Bessel or elliptic functions generally has lines with infinite line-time spectrum and is untouched. Conversely, the K theorems allow arbitrary smooth coefficients $c_k(y)$.
  - What the exclusions do say: the natural explicit construction (Issan-type finite harmonics, built together with the curve) cannot produce a type-(R) example in $\mathcal K$. That holds for $K\le3$ in general, and for every $K$ in the analytic class with the extension below.
  - Any closed-form example needs lines with infinite line-time spectrum, or complex singularities that the complexified lines meet (§2). The (T) type in $\mathcal K$ is restricted separately by X170 C9–C10.
  - The perturbative examples, read in line time, must have exactly this transcendental structure.
- **Smooth versus analytic.** The K theorems hold for any smooth $\lambda$, so the free profile of the addendum does not help for $K\le3$ or for circle lines. The vacuum theorems are analytic statements. As the lane says, a flat profile helps only if a local nonsymmetric (R) or (T) torus were known in closed form.

## Tools and techniques

- **Harmonic-by-harmonic reading of (1.1)** in a finite line-time chart. The pieces: top-harmonic nullity; the closed constant-speed curves of low degree with the variation conditions (i) $W\cdot X_\tau$ constant, (ii) $W_\tau\cdot X_\tau$ constant; a shape invariant monotone along allowed variations. Conditions (i) and (ii) are exactly the "last metric entry" conditions of X170 resonant.md §1. Both lanes reached the same object from different sides.
- **Pointwise linear-algebra form of KC** (review/kc_linear.py). Once the circle frame and its $s$-derivative are fixed, the first-order normal data satisfy a homogeneous linear system, and its rank decides tilting. This is reusable for other "circle tori" questions, for example open question 2 with a truncated infinite tail.
- **The two-jet resultant test** with its exceptional-value bookkeeping is rigorous for one-parameter families. It is a cheap filter for any explicit vacuum family with a mirror.

## Important

**The X170 orbit lemma does not need shear. With accepted facts it closes the lane's open case $K\ge4$ in the analytic class (referee CLAIM, to be checked by a second reader before merging).**

*The lemma* (X170 resonant.md §1; X170 REVIEW C6: "The rank-one differential of return minus identity yields an analytic fixed arc"). Shear is used there only to make the torus and the time action analytic. The algebra itself is this:
- Let $T=X_\tau/R$ be a nonplanar closed unit trigonometric curve of degree $m$.
- Let $W$ have degree $\le m$, with $T\cdot W=a$ and $T_\tau\cdot W=-R'$ constant.
- Then $W^2=\Delta^2+2ar-r^2$ and $-R'=(p_\tau/p)(a-r)+p\sigma_\tau\Delta$.
- Comparing orders at $\infty$ gives $\deg\Delta\le-l$. So $\lvert W\rvert^2$ is constant in $\tau$.

I re-derived both identities and the degree count by hand. Exact check: for F1 and F3a the second kernel vector has $\lvert W_2\rvert^2=(q^2+4)^2/4$, constant ([review/k3_kernel.txt](review/k3_kernel.txt)). Numerically, at the lane's $K=4$ point, $\lvert W\rvert^2$ is constant to the residual of the refinement ($10^{-10}$; [review/orbit_k4_mp.txt](review/orbit_k4_mp.txt)).

*Consequence.* Take $B$ real analytic in class $\mathcal K$ and $S=S_C$ an (R) torus with $C$ analytic. $C$ is analytic unless $F$ is $\tau$-independent on an open subset of $D$. Suppose every line of $S$ is a trigonometric polynomial in line time.
1. Conditions (i) and (ii) hold on $S$ (they are K3 step 2).
2. On the open dense set where the degree is locally constant, the nonplanar lines therefore have $\lvert X_s\rvert^2$ independent of $\tau$.
3. If any line is nonplanar, analyticity makes the induced metric $\tau$-invariant on all of $S$.
4. 4465763a (X170 meromorphic Theorem 1, ACCEPTED) then makes the $\tau$-action an ambient rotation. Its orbits are circles, a contradiction.
5. So every line of $S$ is planar, hence a circle.
6. If the chart has finitely many harmonics near $C$, KC makes $S$ a torus of revolution.

This holds for every $K$, and its first half needs only that the lines of $S$ themselves are trigonometric. In the analytic class it supersedes K3 steps 1–3. K3 stays the smooth statement, and KC stays necessary in both classes.

Action: the graph merge should record this as an open (CLAIM) fact beside the K2/K3/KC entry. It should correct the reading of a63fcd5b as needing shear for its "all lines circles" part when the torus is analytic. A short check (next steps 1) would promote it.

## Next steps

1. **(Small; referee addendum or 1-hour lane.)** Write out and check the analytic extension above. Points to settle: analyticity of $C$ (the case where $F$ is $\tau$-independent on an open set), and the uniform degree bound (meromorphic.md §1). Then the brief's primary target is closed in the analytic class for every $K$.
2. **Smooth $K\ge4$** (open question 1): try a local version of orbits.md §3. The Gauss-formula step is local. Only $\deg q\le\deg n$ uses periodicity, and $C$ is closed here.
3. **Circle tori with an infinite chart** (open question 2). The quickest route is a formal-series version of review/kc_linear.py with $K=\infty$: does the descending system have solutions with $\gamma_s\ne0$ once a tail is allowed? A positive answer gives a formal nonrevolution (R) torus of circles. That is the most promising remaining shape for a *structured* example, and a test of whether "finitely many harmonics" is the real obstruction.
4. **On the user's question** I would not launch another closed-form search in these ansatz classes. The remaining honest routes, both with low expectations:
   - the vacuum shape problem of §1a: an explicit analytic torus with the (R) foliation whose interior Neumann problem is solvable in closed form;
   - integrable fields whose lines are elliptic functions of line time.
5. Not worth doing: more random slices in the reflection class (E2), or extending HM, which c88d7cfc already covers.
