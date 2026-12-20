# M302 referee review

Referee of M302 (Opus 5.5, 20 Dec 2026, 13:50-14:40 EST, cores 2-3). I read BRIEF.md, BRIEF_NOTES.md, result.md,
proof.md, NOTES.md and all scripts and outputs. For context I also read M183 §1 (Proposition A), M180 `smooth.md` §3,
M281 `result.md` and `linear.md` §3, the M281 part of the X314 REVIEW, the M295 result table, and the facts 93bf8dad,
22ddbfcd, 5a3f3149, 6628b8e7, adc439ff, b018fce0, d5878711, 9d82e1fc, f8a0624e, 3899a3d5 and a2d18233.

**Reruns** (on copies in `review/`):
- `SW_CORES=2-3 SW_MEM_GB=2 swarm/sw run M302 swarm/M302/review/circles.py` gives ALL PASS in 12.5 s. Its PASS/FAIL
  lines match `code/circles.txt` (`review/circles_rerun.txt`).
- `... review/congruent.py` gives ALL PASS in 1.4 s, identical to `code/congruent.txt` (`review/congruent_rerun.txt`).
- `SW_THREADS=1 ... review/shapeflow.py` gives the same eigenvalues and residuals. Only the signs of zeros and the
  order of the ± pairs differ (`review/shapeflow_rerun.txt`).
- **Independent check:** `review/raw_chart.py` gives ALL PASS in 3 min (`review/raw_chart.txt`). It does not use
  the lane's body-frame formulation. It starts from the raw chart $X=R(a,b,c)\,Y+t$, with arbitrary functions
  $a,b,c,t_i$ of $(s,\sigma)$ and an arbitrary curve family $Y(s,\tau)$. From $\beta_i=\langle X_\tau,X_i\rangle/|X_\tau|^2$
  and $\omega=\det[X_s,X_\sigma,X_\tau]/|X_\tau|^2$ it checks the following:
  - the reductions (a), (b), (c) of proof.md §0;
  - the Maurer–Cartan convention and the bracket;
  - Lemma S: $X_\sigma=\zeta(X)$, $\partial_\sigma\zeta=\mathrm{Ad}_g\partial_\sigma\xi^\sigma$, and
    $\partial_s\zeta=\mathrm{Ad}_g(\partial_s\xi^\sigma+[\xi^s,\xi^\sigma])$;
  - the planar volume identity (V), built from raw 3-vectors;
  - the identity behind the helicity remark (V0) below.
- **By hand:** I re-derived every case of proof.md, as summarised under R3.

## Verdicts

### R3. Congruent lines on a QS band in class K force a rotation: ACCEPTED

**Statement** (proof.md, Theorem).
- **Field.** $B$ is in class $\mathcal K$ on a band: constant pressure, force-free with $\lambda$ a function (vacuum
  allowed), all lines closed. It has a line-time chart $X(s,\sigma,\tau)$ with $X_\tau=B/|B|^2$ and a common period
  $T_0$.
- **Tori.** The band tori are $S_s$, $s\in(s_1,s_2)$. Every $S_s$ is angular QS (M183 (1.1)) with $|B|$ nonconstant
  on it.
- **Lines.** On each torus the lines are congruent as parametrized curves: $X=g(s,\sigma)Y(s,\tau)$ with $g$ smooth
  into SE(3). This holds after a section change, and the closing in $\sigma$ may be up to a symmetry of the
  parametrized curve.
- **Conclusion.** On a subshell there is a rotation $\zeta$ with $[\zeta,B]=0$, and $\lambda$ is constant on each of
  its tori. No analyticity is assumed. A standalone collar suffices.

**Evidence.**
- Written proof: proof.md §§0–5.
- Exact identities: `code/congruent.txt`, `code/circles.txt` (reproduced).
- My re-derivation of every case, and `review/raw_chart.txt`.

**My check, case by case.**

**(V0) Band normalization.** I re-derived it, and it does not depend on the disk hypothesis of M183 A or on the
marking.
- On any QS torus of the band, $B^\flat|_S=d\tau+\beta_\sigma d\sigma$ and the flux form $w\,d\sigma$ are closed.
  The QS phase is a constant combination of their primitives.
- So for an R-type torus $F$ does not depend on $\tau$, which is impossible here. For a T-type torus,
  $k'=\beta_\sigma+c\,\alpha'$ with $c$ constant on the torus.
- $F=F(s,\tau)$ is nonconstant in $\tau$, so $k$ is constant. Hence $\beta_\sigma=c\,\alpha'$, with
  $\alpha'=\omega_{s\sigma}/\langle\omega_{s\sigma}\rangle$.
- **New remark (needed below).** Averaging over $\sigma$ gives $c=I$. In (1.1) this reads
  $-(MG+NI)=I(M\iota-N)$, that is $M(G+\iota I)=MT_0/2\pi=0$. So in an untwisted congruent chart the helicity is
  $(0,\pm1)$ in the line marking. Then $f'=\beta_\sigma-I\alpha'=0$, and **the QS generator is
  $K=\pm\partial_\sigma|_\varphi=\pm\partial_\sigma|_\tau$**, up to a factor depending on $s$ alone in case A. In other
  words, the brief's ansatz is exactly *the flow of the QS generator maps each line onto the next by a Euclidean
  motion*. (Identity checked in raw_chart.txt, part g.)

**(1) Lemma K: correct.**
- The binormal argument and the pitch dichotomy for a 2-dimensional $V\subset\ker L$ are right.
- The case $\dim=1$ (screw, or a pure rotation, only for non-analytic curves) is right.
- Upper semicontinuity of $\dim\ker L_s$ is right.
- One sub-case is not written: $V$ spanned by two translations. Then $Z=\emptyset$ and $U_2$ is the whole circle,
  so the curve is straight, which is impossible.

**(2) $\ker L=0$: correct.** $\xi^\sigma=I\xi_0(s)$ and $\partial_\sigma\xi^s=(\partial_\sigma\beta_s)\xi_0$. The
$\sigma$-derivative of MC gives $\partial_\sigma^2\beta_s=0$, so $\partial_\sigma\beta_s=0$ by periodicity. This case
needs only $\beta_\sigma\neq0$, not the volume identity.

**(3) Planar, case B: correct.**
- (V) (re-derived from raw vectors) gives $\nu\,l^\eta=\mathrm{Om}\,h$ at the critical points of $|Y-p|$.
- Non-collinear critical points: $\eta=\eta(s)$ and $\xi^s=(\beta_s/I)\xi^\sigma+\kappa(s)$. Then MC gives
  $\partial_\sigma\beta_s=0$.
- Collinear critical points: (E1) and (E2) are right; I recomputed the se(2) and $\mathfrak p$ parts of MC.
  - In (i), $\varphi(\eta_1)=0$ removes both the $c_s$ term and the $\beta_sc_\sigma$ term. What remains is
    $c_\sigma=R_s(c)$, and a periodic solution of an autonomous scalar ODE is constant.
  - (ii) is right. Every point off $L_c$ has $\mu\neq0$, because all zeros of $\mu$ lie on $L_c$. So the
    limit at the maximum of $|Y-p|$ is legitimate.
- The density claim "curvature in $\{0,1/r\}$, hence constant" is imprecise: arcs about $p$ can have different
  radii. The correct argument:
  - $\kappa=0$ on $\overline{\{\mu\neq0\}}$, and $\kappa=1/|Y-p|>0$ on $\overline{\mathrm{int}\{\mu=0\}}$;
  - these two closed sets cover the circle and are disjoint, so one of them is empty;
  - hence the curve is straight (impossible) or a circle about $p$ (excluded).

  The same fix applies to NOTES §2 and to NOTES §4, sliding case A.

**(4) Planar, case A: correct.** There is a shorter ending. Where $\partial_\sigma\beta_s\neq0$, the line
$\{l^\eta=0\}$ through $p$ meets the curve, and there $X_\sigma=g_*(l^\eta e_3)=0$. The vacuum symmetry argument
(steps 1–5) checks.

**(5) Non-planar, screw kernel: correct.**
- $c$ constant: right. se(3) has no non-abelian 2-dimensional subalgebra, since $\mathrm{ad}_\xi$ has spectrum
  $\{0,\pm i|\Omega|\}$.
- $c$ varying: steps 1–5 check. I re-derived the transport identity [c4] by hand.
- At step 6 the case is in fact **empty**. With $[\xi_0,\eta_1]=0$, $\mathrm{span}(\xi_0,\eta_1)$ is the algebra
  of rotations about and translations along the screw axis. Hence $D_{01}=\text{const}\cdot r\,r_\tau$, which
  vanishes where $r$ is extremal on the closed line. That contradicts $(A_0-I\mu)D_{01}=\mathrm{Om}\,G\neq0$.
- The lane's conclusion ("symmetric") is vacuously true. Its phrase "the band is invariant under the rotation" would
  not follow anyway: $B$ is invariant, the tori need not be.

**(6) Non-planar, pure-rotation kernel: correct.**
- The one-sided limit at an arc endpoint is legitimate, because $r=\langle d,e_\phi\rangle$ is smooth up to the
  endpoint.
- The bound $|a|G\le|\Omega_1||w||d_\tau|$ is right, and so is the case split of $Z$ into transversal and
  tangential points.
- Then: $\mu$ is constant on each arc, $D_{01}\to0$ at an arc endpoint, and the contradiction follows.

**(7) Localization and the whole shell.**
- The intervals of constant type are open and dense in $(s_1,s_2)$. That suffices for property 3 directly.
- result.md extends the rotation to the connected shell by 22ddbfcd. That needs the QS generator, not just some
  Killing field, to agree with a rotation. (V0) supplies this: $K=\pm\zeta$.
- 5a3f3149's hypotheses (nested compact regular tori, fixed primitive helicity, $b_s$ nonconstant) hold on a band in
  $\mathcal K$. So the extension is valid.

**Missing for ACCEPTED:** nothing. The fixes above are of wording.

### R2. Every circle-line QS band in K has congruent lines, hence is symmetric: ACCEPTED

NOTES §1.2 and proof.md §6. I re-derived both steps:
- the $\beta_\sigma$ identity $-w_1\sin\theta+w_2\cos\theta+\rho\Omega_3+\rho\theta_\sigma=\beta_\sigma v$;
- the compatibility relation $-\rho_\sigma=\rho\beta_\sigma v_\tau/v+w_1\cos\theta+w_2\sin\theta$.

In case A, comparing modes gives $\rho_\sigma=0$. In case B, multiplying by $\theta_\tau$ and integrating gives
$-2\pi m\,\rho_\sigma=0$. So $\theta_\tau=v/\rho(s)$ is independent of $\sigma$, and R3 applies.

Scope: any circle radius and centre along the torus, any speed law.

### R1. Congruent circles with the Möbius law: ACCEPTED

- The exact algebra reproduces.
- I checked the case logic: on an open set with $\mathrm{Om}_2\neq0$, [4a], [4b], [4c] and [4c′] give a pointwise
  contradiction, and the degenerate determinant is handled by [3e].
- R1 is now a special case of R3, planar case B. The Möbius law is forced only where $\beta_\sigma\neq0$. Its $I=0$
  branch rests on R3 case A, which covers every speed law.

### R4. The failing condition: ACCEPTED, as a corollary of R3

On the subshell, $\partial_\sigma\beta_s=0$, so $\lambda=I'/\mathrm{Om}$ is constant on each torus (vacuum in case A).
So $h=\langle\lambda\rangle-\lambda=0$ (M180 §3; a2d18233).

### Sliding lines, planar (NOTES §4; result.md, Ideas 2): accepted in outline

**Claim.** Same shape $Y_0$, with the speed profile sliding along it.
- In case B with turning number $\neq0$, the line is a circle.
- In case A, $S_0$ is constant or the line is a circle.

**Check.**
- The translates of $w_0$ lie in a space of dimension at most 4. So $w_0$ is a trigonometric polynomial in arclength,
  and each of its harmonics lies in $\mathrm{span}\{1,\cos\Theta,\sin\Theta,H\}$.
- A range comparison then gives $|\Theta_\varphi|=\tilde k$ on a dense set, so the curvature is constant.

**Scope correction.** The range argument needs only that $\Theta$ covers a full turn, which holds for **every nonzero
turning number**, not only $\pm1$ as NOTES §4 and result.md (Ideas 2) say. result.md's scope line ("except case B
with turning number 0") is the correct scope.

Written as a sketch, hence "in outline".

### Closure identity for the planar shape flow (NOTES §4): accepted in outline

For every periodic $\theta$: $\int hn\,F\,d\tau=0$ with $F=\theta_\tau+h^{-1}\partial_\tau(h_\tau/\theta_\tau)$.
Integrating by parts with $T_\tau=\theta_\tau n$ and $n_\tau=-\theta_\tau T$ checks. It explains the eigenvalue pair
$\pm i\omega_0$ that the lane computed. Incidental.

### Numerical probes (shapeflow, shapevol 1–4): numerical, inconclusive

The lane's own reading is right: they exclude nothing. The base data were not realized by a band, and the searches
are local. shapeflow reproduces.

### Self-similar fields (NOTES §3): heuristic, plausible

## Errors and overstatements

All minor. None changes a conclusion.

1. **proof.md §3.2**, "{mu != 0} contains three non-collinear points ... curvature in {0, 1/r}, hence constant".
   Correct argument: $\kappa=0$ on $\overline{\{\mu\ne0\}}$ and $\kappa=1/|Y-p|$ on
   $\overline{\mathrm{int}\{\mu=0\}}$. These closed sets are disjoint and cover the circle. The same applies to
   NOTES §2 ("Density facts used") and NOTES §4 (sliding, case A).
2. **proof.md §1** (Lemma K, second bullet). The case of a pencil of two translations is missing. There $Z$ is
   empty and the curve is straight.
3. **proof.md §4**, "c varying", step 6, and **result.md R3**, "the band is invariant under the rotation about that
   axis". Correct statement: this sub-case does not occur, because $D_{01}\propto r\,r_\tau$ vanishes on every closed
   line. Even where such a rotation commutes with $B$, it need not preserve the tori.
4. **NOTES §4 and result.md, Ideas 2**, "turning number +-1". Correct: every nonzero turning number. The remaining
   planar sliding case is turning number 0.
5. **result.md, opening paragraph** ("the field is a rotation, so by fact 22ddbfcd ... it fills the connected
   shell"). A step is missing: 22ddbfcd propagates the QS generator. Add that in an untwisted congruent chart the
   helicity is $(0,\pm1)$ in the line marking, so the QS generator is $\pm\partial_\sigma=\pm\zeta$. Property 3 fails
   already on the subshell without this step.

## Relation to the graph

**R3 with R2: new.** It answers in a class the question recorded in the notes of 3899a3d5: "for a nonvacuum
force-free shell, what forces a rotational subinterval on a transverse rational band?". No fact is contradicted.

Proposed fact (proved, ACCEPTED). Topic: next to 3899a3d5 and a2d18233.

> **Congruent lines on a QS band of closed-line force-free fields force a rotation (M302).**
> - **Setting.** $B$ is smooth, nowhere zero and force-free ($\operatorname{curl}B=\lambda B$, vacuum allowed). It is
>   given on a band of nested compact regular tori $S_s$, $s_1<s<s_2$, of a smooth first integral, with no axis or
>   filling required. All lines are closed, with a line-time chart $X(s,\sigma,\tau)$, $X_\tau=B/|B|^2$ and a common
>   period (class $\mathcal K$ of 93bf8dad, here on a collar).
> - **QS.** Every $S_s$ is angular QS with nonconstant $|B|$, at one primitive helicity.
> - **Congruence.** The lines on each $S_s$ are congruent as parametrized curves: after a section change,
>   $X=g(s,\sigma)Y(s,\tau)$ with $g$ smooth into SE(3). The closing in $\sigma$ may be up to a symmetry of the
>   parametrized curve. Equivalently, the QS generator maps each line onto the next by a Euclidean motion. In an
>   untwisted chart the helicity is $(0,\pm1)$ in the line marking.
> - **Conclusion.** On a subshell a rotation $R$ commutes with $B$ and is the QS generator up to a constant factor.
>   By 22ddbfcd the QS generator is that rotation on the whole connected shell. $\lambda$ is constant on every torus,
>   so the defect $h$ of a2d18233 is 0. No analyticity is assumed.
> - **Consequences.**
>   - The congruence hypothesis holds automatically for circle lines, so **every circle-line QS band in
>     $\mathcal K$ is rotational**.
>   - X170's alternative (2) (d5878711) cannot hold on every torus of a band in $\mathcal K$ unless $v\equiv0$, which
>     is physical rotation. Here $t$ parametrizes the lines with a common speed $b(t)$ and $u$ is the parameter of the
>     QS generator, as in X170 §1. So at zero shear in $\mathcal K$, (2) survives only on single tori.
> - **Open.** Lines whose shape varies along the torus.
> - **Evidence.**
>   - Lane: `swarm/M302/proof.md`, `swarm/M302/NOTES.md` §§1.1–1.2; exact algebra in `swarm/M302/code/circles.txt`
>     and `swarm/M302/code/congruent.txt`.
>   - Referee: re-derivation of every case, and a raw-chart check (`swarm/M302/review/raw_chart.txt`, review files
>     not committed).
> - **Verdicts:** swarm/M302/REVIEW.md#Verdicts.

**Planar sliding lines (accepted in outline): new.** A note under the fact above:

> Planar lines of one shape whose line-time speed profile slides along the shape reduce to circles, hence to the fact
> above. This holds when $\beta_\sigma=0$, or when $\beta_\sigma\ne0$ and the turning number is nonzero. Open: turning
> number 0, and nonplanar sliding lines. (M302 NOTES §4; REVIEW, Verdicts.)

**Relation to neighbouring facts.**
- M295 KC: a type-(R) torus in $\mathcal K$ whose lines are circles is a torus of revolution (single torus). R2 is
  the T-type band analogue. With b018fce0 (resonant bands are azimuthal), circle lines are now excluded on every QS
  band in $\mathcal K$.
- 9d82e1fc (X169 P5) is a single-torus statement under a congruence hypothesis. R3 is the band statement, smooth,
  in $\mathcal K$.

## Open questions

1. **Shape-varying lines in $\mathcal K$.** Is there a QS band in $\mathcal K$ (with $b_s$ nonconstant) whose QS
   generator does not act on the lines by Euclidean motions? In the untwisted line marking: the lines of each torus
   share their line-time speed profile, while their curvature or torsion varies along the torus.
   - Necessary conditions: $\lambda$ varies along the tori (M180 §3), and $K(|K|^2)\neq0$ (6628b8e7).
   - This is now the whole content of M180's "one open site".
   - The planar version (NOTES §4 reduction) is the band analogue of X314 open question 5, the second half of
     74af2f38.
2. **Planar sliding at turning number 0, and nonplanar sliding lines.** For the nonplanar case:
   $\mathrm{span}\{\langle T_0,\zeta Y_0\rangle\}$ has dimension 6. Low priority.
3. **Weaker hypothesis.** Does it suffice that the QS generator preserves only the curvature of the lines as a
   function of line time, and not the torsion? For planar lines this is congruence. For nonplanar lines it would be
   a strictly stronger rigidity statement. It would sit next to 6628b8e7's "$K(|K|^2)=0$ implies Killing".

## What it answers

- **The user's question** (a closed-form smooth QS shell without symmetry): no example. The lane delivered (N), the
  weakest deliverable. That (N) is clean, though.
  - The class the brief proposed is excluded, and slightly more: all circle lines, every helicity and closing twist,
    vacuum and variable $\lambda$, a standalone collar, no analyticity.
  - The failing condition is named: Maurer–Cartan integrability forces $\partial_\sigma\beta_s=0$, hence $h=0$.
- **Reach beyond the brief's class.**
  - Proved: circle lines without assuming congruence; X170's (2) on bands in $\mathcal K$.
  - In outline: planar sliding lines with nonzero turning number, or with $\beta_\sigma=0$.
  - Not reached:
    - shape-varying lines (open);
    - closed-line pressure bands, where $\beta$ is not $\tau$-independent and the method does not apply as
      written; X314's radial return formula is the tool there;
    - sheared or pressure shells (M281);
    - single tori (M295, X170).
- **Premise.** The brief asked a fair first question. Congruence makes QS automatic, so it was the cheapest exact
  test at the one open site. The lane shows it fails non-perturbatively.
  - The brief did not ask the prior question: does *any* first-order non-rigid direction exist in $\mathcal K$ about
    a symmetric band? A closed-form example is pointless without one.
  - M281 lists exactly this as its Next step 4 ("hours"), and it has not been run.
- **For the user.** In $\mathcal K$ the two natural closed-form ansätze, congruent lines and circle lines, are now
  excluded on bands. What remains has line shapes that vary along each torus, and is not obviously closed-form.

## Tools and techniques

- **Body velocities modulo the normal-Killing kernel.**
  - Write a family of congruent curves as $g\cdot Y$. Then the class-$\mathcal K$ conditions become linear
    conditions $L(\xi)=\ldots$ on the body velocities, and the obstruction is the Maurer–Cartan equation.
  - Lemma K ($\dim\ker L\in\{0,1,3\}$, with the screw/Legendrian and rotation cases) is a clean, reusable lemma
    about Killing fields normal to a closed curve.
  - The method applies wherever lines (or other curves) are related by rigid motions. Examples: X169/X170 congruent
    planar-line single-torus questions extended to bands, and M295-type single-torus classes once a second torus is
    added.
- **The planar symmetric pair** $\mathrm{se}(3)=\mathrm{se}(2)\oplus\mathfrak p$, with
  $[\varepsilon,\eta]=l^\varepsilon\nabla l^\eta-l^\eta\nabla l^\varepsilon$ on the plane. It is a fast way to handle
  out-of-plane motions of planar curves.
- **The helicity remark (V0).** In an untwisted line-time chart with $F=F(s,\tau)$, (1.1) forces $M=0$ in the line
  marking.
  This identifies the QS generator with $\partial_\sigma$, which makes "congruence" a statement about the QS
  generator.

## Important

- **Nothing accepted in the graph is shown wrong.**
- For the merge: R3 and R2 are ACCEPTED with the scope above. The extension to the whole shell needs the
  identification $K=\pm\zeta$ ((V0), Errors 5); add it to the fact text.
- **Before any further closed-form construction lane in $\mathcal K$, run M281's Next step 4.** That is the
  first-order test about a symmetric band with constant rational $\iota$, at the resonant modes $k_\parallel=0$. By
  R3, the rigid motions per $\sigma$ are excluded non-perturbatively, so any first-order kernel found there is
  shape-varying. If the kernel is empty, the smooth force-free band of closed lines is rigid at first order and the
  user's target in $\mathcal K$ is unlikely. If it is not empty, it shows where to look.

## Next steps

1. **(hours; highest value) First variations in $\mathcal K$ at the resonant modes** (M281 Next step 4, with M302's
   chart). The steps:
   - **Background.** Take an axisymmetric force-free band with constant rational $\iota$, that is $q$ constant on an
     interval. This needs a Grad–Shafranov solve with $F(\psi)$ tuned.
   - **Unknowns.** Write $X=e^{\sigma\zeta}(Y_0+\varepsilon W)$ with $W$ in Fourier mode $e^{im\sigma}$.
   - **Conditions.**
     - QS at first order, in the section with $\delta k=0$: $\langle Y_{0\tau},W_\tau\rangle=0$, so the
       deformation of the lines is inextensible.
     - $\tau$-independence of $\delta\beta_\sigma$, $\delta\beta_s$ and $\delta\omega$.
     - The linearized (1.1), $\delta\beta_\sigma=(I/\mathrm{Om})\,\delta\omega$ for $m\ne0$, which relates the
       $\tau$-independent values.

     That is 4 equations for 3 unknowns of $(s,\tau)$ per mode.
   - **Gauge.** Quotient by $W=\hat\xi(s)Y_0$ and by the reparametrizations of $(s,\sigma)$.
   - **Output.** The smallest singular values per $m$, as in M281 `linqa*.py`.
2. **(half a day; only if step 1 finds a kernel) Planar shape-varying lines on an actual congruent base band**
   (NOTES §4 hand-off). Use the linear kernel from step 1 as the starting direction.
3. **(low) Sliding lines at turning number 0, and nonplanar sliding lines.** Open questions 2 and 3.
4. **(idea) Pressure bands with closed lines.** The body-velocity method needs $\tau$-independence of $\beta$, which
   pressure breaks. Combining it with X314's radial return formula ($T'-\Theta p'=-2\mathcal K$, affine in $\Theta$
   over the orbits) might give the pressure analogue of R3 for congruent lines.
