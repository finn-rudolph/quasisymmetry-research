# M180 — Question 2.a with current: an interior QS shell in a filled equilibrium

## The problem

**Setting.** This is the filling of [Question 2.a](../../OPEN_QUESTIONS.md#L37). Let $B,p$ be smooth and real on a Euclidean solid torus $U$, with
$B\ne0$, $\operatorname{div}B=0$ and $(\operatorname{curl}B)\times B=\nabla p$. There is an embedded closed magnetic axis
$\Gamma$. Nested compact regular magnetic tori $S_s$, $0<s<s_*$, are the levels of a smooth first integral; they fill
$U\setminus\Gamma$ and shrink to $\Gamma$, and $p$ is constant on each of them. The label may be degenerate at
$\Gamma$.

**Shell.** Fix $0<s_1<s_2<s_*$ and one primitive $(M,N)$. Every $S_s$ with $s_1<s<s_2$ has nonconstant
$|B|=b_s(M\vartheta_B-N\varphi_B)$ in the joint covariant and contravariant Boozer angles (the convention of
[5a3f3149] and [X145 §1](../X145/surface.md#L17)). No QS assumption is made off the shell.

**Question.** Must one rotation group about a fixed line preserve $B$? "Yes" answers 2.a negatively. A smooth example
with no such rotation answers it positively.

Keep three steps apart:

- **seed:** an open sub-shell on which the QS generator $K$ equals a rotation;
- **propagation:** from that sub-shell to the whole angular interval;
- **extension:** from rotation on the shell to $B$ being rotation-invariant on all of $U$.

**Suggested first case (A) — real-analytic $B$ on $U$.** This class contains every linear force-free field
$\operatorname{curl}B=\lambda_0B$ with $\lambda_0$ constant, because then $\Delta B=-\lambda_0^2B$. The case
$\lambda_0\ne0$ is the nonvacuum force-free case to start with. The class also contains vacuum, and analytic
equilibria with pressure. Prove that the shell forces a rotation, or find the exact configuration where the argument
stops.

**Full question (B) — smooth fields beyond the analytic case.** Here $\lambda=J\cdot B/|B|^2$ is nonconstant or $\nabla p\ne0$.
State the open seed and extension problems as self-contained statements, and say which step of (A) fails and why.
Pursue a promising route to a proof or counterexample here if one emerges, particularly for nonvacuum
force-free fields with variable current. On transverse rational bands, check what would force a rotational
subinterval without QS at the core. The order of attack is yours.

## What is known

- **Angular filling theorem** [9bf982ee] ([X162 proof](../X162/proof.md), [force-free supplement](../X162/force_free.md),
  scope in the [X164 review, Verdicts](../X164/REVIEW.md#verdicts)). Suppose every regular torus of a filled punctured
  solid around an embedded closed magnetic line is angular QS with one primitive helicity. Then one rotation
  preserves $B$ and every torus. This holds for any leafwise pressure, including constant pressure with variable
  force-free $\lambda$. It applies to any such filled tube, not only to one around the given $\Gamma$.
- **Angular action on any angular interval** [5a3f3149]. It gives $K$, $A=B\cdot K$ and
  $d\Psi=\iota_K\iota_B\Omega=w_s\,ds$, with $A$ and $w_s$ flux functions, and $\mathcal L_K B^\flat=-h\,d\Psi$ with
  $Bh=0$. An open band with $M\iota=N$ is azimuthal with $J=0$ [b018fce0]. Such a band is a seed; it is impossible
  when $\lambda_0\ne0$.
- **Propagation** [22ddbfcd] and [adc439ff] ([X155 review](../X155/REVIEW.md#verdicts), §6). Equality with a rotation
  on any open sub-shell gives it on the whole connected angular interval, through zeros of $A$ and $w_s$. One torus
  of revolution with rotational strength also suffices. Propagation stops at the ends of the interval.
- **Vacuum shell theorem** [ff4c5d30] ([X140 result §1](../X140/result.md#L40); details in
  [continuation.md](../X140/continuation.md) §§1–3 and [periodic.md](../X140/periodic.md)). It uses vacuum on the
  **whole enclosed solid**. Its tools are $F=|B|^2$, $G=B(F)$, $H=B(G)$, $W$ and $T=\det(\nabla F,\nabla G,\nabla H)$
  ([e51972a2], [18a60bf8]), analytic continuation on potential sections, Hopf's lemma for subharmonic $F$, and (N)
  at the end. A vacuum collar inside a pressure filling does not meet its premise.
- **Analyticity in magnetic time** [6102a54e]. Trajectories, and their first variations, are analytic in magnetic
  time for every smooth MHS equilibrium.
- **Closed lines.** On closed-line tori the weak form (W) is strictly weaker than the Boozer form ([7a162f01],
  [91e264cc]). L2's closed-line branch with varying axial strength exists to high finite order [60a25b24].
- **Standalone shells with current.** Local rigidity is open there.
  - [6628b8e7]: on full-profile shells, $K$ is Killing iff $K(|K|^2)=0$.
  - [5c4e1065] and [2f603818] are proved only on analytic filled tubes about an elliptic axis [c4785b0e].
- **Gluing.** Shells of pure type with different symmetries are separated by $B=0$ [88a3983a]. This covers pure
  types only.

**First test of this brief** ([brief/](brief/); exact; seconds on cores 8–11):

- [rank_test](brief/rank_test.txt): Beltrami ABC fields ($\operatorname{curl}B=B$).
  - With $C=0$ ($y$-translation symmetry), $T\equiv0$ and $\nabla F\times\nabla G\parallel e_y$.
  - With $(A,B,C)=(2,3,5)$, $T\ne0$, and $dT/d\varepsilon\ne0$ already at first order about the symmetric field.

  So $T\equiv0$ is a genuine constraint on analytic fields.
- [cylinder_glue](brief/cylinder_glue.txt) and [gold_hoyle_ff](brief/gold_hoyle_ff.txt): a periodic cylinder with a
  uniform-twist band, so all lines close, and a mode resonant on the whole band.
  - With pressure, force$\cdot B_0=-p_0'\,\delta B_r$. Then the remaining rows reduce to $-2\beta B_z\,\delta B_\theta$,
    so $\delta B=0$.
  - Force-free Gold–Hoyle: the radial row is $4i\beta^3r^2\,\delta B_r/(m(1+\beta^2r^2))\propto\lambda_0'\,\delta B_r$,
    so $\delta B=0$.
  - Non-resonant modes obey Newcomb's regular ODE on the band.

  Hence in this model no non-symmetric first variation can be glued flatly to the symmetric field across a closed-line
  band.

## The angle

Analyticity carries information **across** flux surfaces. That is the characteristic direction of MHS, and X155's
propagation does not reach it. For real-analytic $B$ both missing steps can come from it:

- **Extension.** $\mathcal L_RB=0$ on an open set gives $\mathcal L_RB\equiv0$ by the identity theorem.
- **Seed.** Put $F_0=|B|^2$ and $F_{k+1}=B(F_k)$. On the shell $K$ annihilates every $dF_k$, so every $3\times3$
  minor of the Jacobian of $(F_k)$ vanishes there, and hence on $U$.

The following are suggestions from the brief writer. Check each implication and all exceptional cases.

- The rank of $\{dF_k\}$ and its kernel line $N$ are invariant under the $B$ flow, by the series in magnetic time.
- On an irrational torus that rank is therefore the same everywhere, and $N$ is tangent to the torus either
  everywhere or nowhere.
- Where $N$ is tangent and the rank is two, let $\omega$ be the $B$-invariant leaf area and put $K:=N/\omega(N,B)$.
  This $K$ commutes with $B$ and $B/F$ and preserves $F\omega$, so its components in Boozer angles are constant.
  Their slope is rational where $F$ is nonconstant.
- That gives angular QS on core tori. The angular filling theorem on a tube around $\Gamma$, or around any closed line
  bounding such a tube, then gives the rotation.

Possible stopping points to investigate. Treat these as hypotheses, including the continuation and finiteness assertions.

1. A rational plateau at the core. Analyticity then closes all lines on $U$. The weak symmetry need not be Boozer,
   since $A=B\cdot K$ need only be constant on lines.
2. Tori where $N$ is transverse. There nearby tori have conjugate $B$ flows and constant $\iota$.
3. Degenerate loci: rank at most one, $N\parallel B$, isodynamic tori. Check whether analyticity gives any finiteness here,
   since the given foliation itself may only be smooth. But a shell of rank at most one, with strength independent of the label, is
   exactly where X140 needed Hopf's lemma.

The route is yours.

## What is wanted

1. `result.md` with a theorem for real-analytic fields: exact hypotheses, and a proof written in this directory.
   Otherwise give the precise configuration where the argument stops, with the strongest partial theorem (for example
   the case of dense irrational tori). The filled vacuum case of [ff4c5d30] must come out as a check.
2. For smooth non-analytic current, the strongest progress available on the seed and extension questions.
   Identify any unresolved steps precisely and explain where analyticity is used.
3. The next lane you recommend.

**If it works.** 2.a is "no" for every real-analytic filled equilibrium, with any current or pressure; this includes
linear force-free fillings. A counterexample could then only be non-analytic, in one of two ways:

- **A non-rotational angular shell** with variable current or pressure. This is the standalone-shell question
  [5c4e1065] and [2f603818], with transported $h$ on rational bands.
- **A rotational shell inside a non-symmetric smooth equilibrium.** This needs a flat non-symmetric deformation across
  a flux surface.
  - The cylinder tests only address the specified modes and profiles. Check separately what happens at simple
    resonances. Do not infer a general force-free exclusion from these tests.
  - It remains possible at a shearless rational surface where the pressure gradient has the Suydam-stable sign. There
    Newcomb's equation has an irregular singular point and flat one-sided solutions. This is heuristic and
    classical, not tested here.

**If it fails.** The stopping configuration is an analytic structure that any analytic counterexample must realize,
for example a closed-line core with a non-Boozer weak symmetry. That is a concrete target for both sides.

## Setup

Fable 5.2 xhigh, in the repository, cores 8–11, 2 GB, cluster available, up to 4 h.

## Reading

[OPEN_QUESTIONS 2.a](../../OPEN_QUESTIONS.md#L37); [X162 proof](../X162/proof.md) statement and step 1;
[X164 review, Verdicts](../X164/REVIEW.md#verdicts); [X155 review](../X155/REVIEW.md) Verdicts and §6;
[X140 result §1](../X140/result.md#L40). Graph: 9bf982ee, 5a3f3149, b018fce0, 22ddbfcd, ff4c5d30, e51972a2, 6102a54e,
7a162f01, 5c4e1065. This brief's [first test](brief/).

Started 2026-12-13 10:56 workstation time. Finish by 2026-12-13 14:56.
