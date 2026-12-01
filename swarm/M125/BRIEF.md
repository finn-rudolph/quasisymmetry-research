Last updated 2026-11-30 by Claude Opus 5.5, for the user. Lane M125 (Fable, effort max).

# M125. Math lane: why does (AX)(i) hold?

This lane is not run under `rules/LANE.md`: no status lines, no evidence grades, no referee-oriented write-up, no
cluster. The only rule kept is the workstation's memory safety (`rules/COMMON.md`, "Running code on the
workstation"). The lane's job is to understand, not to certify.

## 1. The question

(AX)(i) (`statements/AX.md`, Sec. 5; self-contained): for every real $(h_0,g_0,s_0)$ with $g_0s_0\ne0$ there is a
stage $L$ with $J_L(h_0,g_0,s_0)=\varnothing$. In words: where the magnetic axis of a stellarator-symmetric
quasisymmetric vacuum field crosses a symmetry line, the strain $s_0$ of the symmetry field vanishes.

The form we want proved is the **formal** one:

> **(i-formal)** For every $(h_0,g_0,s_0)\in\mathbb C^3$ with $g_0s_0\ne0$ there is no formal power series $\chi$
> (harmonic, $\sigma$-odd, in the normal form of `statements/AX.md` 4.2, with parameters $(h_0,g_0,s_0)$) for which
> $T$ and $D$ vanish as formal series.

By M119's verdict 9 (`swarm/M119/REVIEW.md`; Łoś and Tarski transfer) together with the Nullstellensatz,
(i-formal) implies (i) at finite stages, with no bound on $L$. If (i-formal) is false, the target is the real version
(no formal solution over any real closed field containing $\mathbb R$), and the argument must use positivity.

**Why it matters.** (i) is the one open input of Theorem 1 once the first target of (ii-a) is closed (M120 part (a)
is exact; part (b) waits for the cluster job CERT21D). (ii-b) and the second target of (ii-a) are proved. With (i),
the stellarator-symmetric vacuum theorem has no open hypotheses. The certificate route to (i) needs an exact
certificate on every surface, curve and point of a stratification of $\mathbb P(1,1,1,2)$, and every attempt to make
the exceptional sets explicit has stalled (`rounds/R13/STRATEGY.md` Sec. 0). A readable argument would replace all of
it.

## 2. What is wanted, in order of value

1. A proof of (i-formal), or of the real version, written for a mathematician. Computer algebra only for identities
   a reader can rerun in minutes.
2. A proof on an open set of parameters, e.g. a neighbourhood of $\varepsilon=0$ in $\mathbb P(1,1,1,2)$ (angle A)
   or a cone. This already gives Theorem 1 for an open class of fields (guide Sec. 6.4, last paragraph).
3. A mechanism: an identity or reduction that says what the stage-10 obstruction at the crossing *is*, and why it
   does not vanish when $s_0\ne0$, even if some cases are left.
4. A negative result with its exact scope: "no argument of type X can prove (i)" (M56 did this for sign arguments
   on $\det S$), or a complex formal solution with $s_0\ne0$, which would show that (i) needs reality.

Not wanted: more certificates on lines, rays or planes; Gröbner bases with symbolic parameters; cluster runs. A
computation is welcome when it is small and the reason is visible in it.

## 3. What is known (pointers; read what you need)

**Status of (i).**
- Generic validity over $\mathbb C$ at stage 10, off a proper Zariski-closed $Z$ that contains $h_0g_0s_0=0$ and is
  not explicit: [fc3ae9bc] (`swarm/M46/theorem.md`, Sec. 8).
- No complex exception to (AX) is known (guide Sec. 6.2). Mod $p$: no $\mathbb F_p$-point of the failure set at 21
  primes [73f54d5f]; unit ideal on whole planes and on 100 of 100 random rays (`swarm/M123/result.md`, Sec. 2). This
  is evidence that the true failure set is empty even over $\mathbb C$, i.e. that (i-formal) is true.

**Structure of the stage-10 obstruction at the crossing** (graph section "Q2: structure of the stage-L conditions";
`swarm/sw facts show <id>`):
- Re-centring: the stage-9 truncation of a stage-10 jet lies in the container $E_T$ [dd5bb762, ae63ff29]. Invariant
  stage 10 is exactly $M(y)\,\xi(y)=0$, with $\xi=(\partial_z+\rho)y$ the vector that slides the base point
  [d23b8cb5] (`swarm/M40/theorem.md` Sec. 0-2, `swarm/M63/result.md`).
- Five explicit functionals decide stage 10 [f306189d]; the transfer map is $\lambda(o)=Sv$ [684e7444].
- All stages at once: X39's "frozen obstruction tower" is explicit at every stage $L$, with coefficients rational in
  $m=L-7$ [eaaacfba, 7ba570a5]. It is finitely generated over $k[q,r,w]$ when $h\ne s$ and not finitely generated
  when $h=s$ [97381efd].

**Presentations.**
- The smallest one: M119's Cauchy data (`swarm/M119/lane/AX_COMPUTATION.md`). After the pivots, stage 10 is 10
  residuals in 5 unknowns with weights (4,3,2,2,1) and guards $hgs$. The stage-9 cover has degree 536.
- The grading: the parameter space is $\mathbb P(1,1,1,2)$, where $\varepsilon$ (weight 2) normalises the quadratic
  part, $\chi=y+\varepsilon(xy-hxz)+\dots$ (`swarm/M123/result.md` Sec. 5, `swarm/M123/lane/grading.py`). The fibre
  $\varepsilon=0$ is regular at three tested directions (mod $p$; M123 NOTES item 2).
- The Hamiltonian picture (`swarm/M119/lane/GEOMETRY.md`, verdict 10). Where $W\ne0$, in the coordinates
  $(t,F,G)=(\chi,|B|^2,B\cdot\nabla F)$ one has $u=\partial_t$, and $T=D=0$ says that $H$ and $W$ do not depend on $t$.
  The equivalent flat-metric form is in guide Sec. 4.2. At the crossing, $\sigma$ acts as $(t,F,G)\mapsto(-t,F,-G)$.

**The line picture.** Lemma F (`swarm/M27/theorem.md` Sec. 2; guide Sec. 5.6 and App. C) settles the branch
$s_0=0$. The crossing is a regular singular point of the line system with exponents that do not depend on the
parameters. At the crossing, the line equations of normal orders 1 and 3 admit solutions with $s_0\ne0$; the decision
needs normal order 5 (guide Sec. 6.5).

**Meaning.** On the elliptic region, $s_0\ne0$ is the same as $\sigma_{\rm LS}'(x_0)\ne0$: the flux ellipse turns
against the Frenet frame at the crossing (guide Table 4; `swarm/S1/result.md` Sec. 1). S1, Sec. 3.1: the stage-10
overdetermination is Garren and Boozer's third-order overdetermination seen at one point.

**New: the torsion identity along the whole axis** (`swarm/M125/astra_axis_obstruction.tex`, two pages, from the
user's experiment of 30 Nov; checked by hand by the orchestrator, not refereed). No stellarator symmetry is used.
The flow of $U=bu$ carries a normal frame around $\Gamma$: $Y=Z/(2b^3)=\kappa m$ and $X=n/\kappa+a(s)\,Y$, with $a$
periodic. Then on all of $\Gamma$
$$\Delta\psi+2\tau=-\kappa^2a'(s),\qquad\text{hence}\qquad\oint_\Gamma\frac{\Delta\psi+2\tau}{\kappa^2}\,ds=0.$$
This is an exact, integrated form of Landreman and Sengupta's $\sigma$-equation. Here $a'$ is the shear of the
transported frame against Frenet; at the crossing that shear is the project's $s$ (guide Table 4). So $s_0$ is a nonzero
multiple of $a'(x_0)$; fix the factor and the sign yourself. Two consequences matter here. First, $s$ extends to a
function on the whole axis, with weighted mean zero. Second, (i) is a statement about $a'$ at one point of a closed
curve. The same note puts global coordinates $(\chi,F,G)$ on the tube, with $u=\partial_\chi$, $H=h(F,G)$,
$W=w(F,G)$, and gives the condition "elliptic iff $h_F(b^2,0)<0$" (end of the note).

## 4. What has been tried and does not work

Do not repeat any of these without a new idea.
- **Stage 9 alone.** The stage-9 conditions (R) are refuted over $\mathbb R$ by a certified real jet in $E_T$ that
  stage 10 still excludes [accd84a5] (M65). The fifth stage-10 functional is needed.
- **Sign of $\det S$.** No sign statement for $\det S$ gives (i), because transversal rigidity fails over $\mathbb R$
  [1c454826, 773c608c] (M56).
- **Hidden algebraic structure at stage 9.** The stage-9 cover has monodromy $S_{536}$: no intermediate cover, no
  rational sheet, no deck transformation [13abce5a] (M68). Any structure has to come from stage 10 or from the
  all-stage tower, not from splitting the stage-9 cover.
- **Physics.** S1 found no physical meaning of $E_T$, of the guards or of the special ratios. The first-order
  near-axis involution is not a symmetry of the escape locus (`swarm/S1/result.md` Sec. 2).
- **Small universal identities.** There is no pure identity up to degree 22 at stages 10 and 11 on three lines
  (`swarm/M121/BRIEF_NOTES.md`, mod $p$). On a ray, the graded form fails up to $N=40$ (M123). If a universal identity
  exists, it lives at a higher stage or degree.
- **The scheme at infinity.** It explains the generic rank deficiency (the upper bound). It does not locate the
  exceptional points (`swarm/M119/lane/AX_GENERIC_DUALS.md`; `rounds/R13/astra_ultra_assessment.md` Sec. 1.2, 9).

The honest risk: taken together, $S_{536}$ and the absence of small identities fit a reading in which stage 10 is
plain overdetermination (5 conditions on a 3-parameter cover) with no reason behind it. If that is the answer, a
precise statement of it is a result too (item 4 of Sec. 2), because it means the certificate route is the only
route.

## 5. Angles (suggestions; the route is yours)

- **A. The limit $\varepsilon\to0$.** Find what $\varepsilon=0$ means geometrically. It is a contraction of the jet,
  equivalent to $(h,g,s)\to\infty$ at fixed curvature. Decide (i) at $\varepsilon=0$, where the system is
  quasi-homogeneous and smaller. Then use properness over $\mathbb P(1,1,1,2)$ to get a neighbourhood. Watch for
  solutions that escape to infinity in jet space (M119's $t$-torsion). Success gives item 2 at least.
- **B. A Lemma F for $s_0\ne0$.** Treat the crossing as a singular point of the line system and ask which formal
  solutions pass through it with $s_0\ne0$. The two pivots $sa$ and $ha$ vanish to first order there, as in
  Briot-Bouquet. Normal order 5 is needed, at least its leading terms in a suitable weighting.
- **C. The all-stage tower** (assessment D6). X39's tower has coefficients rational in $L$. Look for a quantity in
  finitely many low jets that the stage-$L$ obstruction forces to satisfy a relation polynomial in $L$, for all
  large $L$. Infinitely many stages then give finitely many equations.
- **D. Hamiltonian or flat-metric form.** At the crossing, the fixed point of $(t,F,G)\mapsto(-t,F,-G)$: write $s_0$
  as a $t$-derivative of a metric entry and expand flatness formally in $t$. This is the formulation in which
  re-centring (sliding along the axis) should become transparent. The tube coordinates of the torsion note are
  this picture made global.
- **E. The torsion identity.** Express the stage-10 obstruction at $x_0$ through $a$, $\kappa$, $\tau$ and their
  derivatives along $\Gamma$. Ask whether the higher-order conditions force $a'(x_0)=0$ when the axis is
  $\sigma$-symmetric ($\kappa,\tau$ even about $x_0$, $a'$ even, so $a'(x_0)$ is not forced to vanish by parity
  alone).

A first hour well spent: test (i-formal) itself. Run small random complex or $\mathbb F_p$ points through M119's
presentation, and the plane $h_0=0$, where the generic presentation divides by $h$. A complex exception found early
changes the whole lane.

## 6. Output and setup

- Write in `swarm/M125/`. Put the argument in `result.md`, for a mathematician: statements, proofs, the mechanism,
  and what failed with its exact scope. Scripts go next to it.
- Compute only on the workstation, through `swarm/sw run M125 ...`: cores 0-7, at most 6 GB. No cluster.
- Keep the first line of `swarm/M125/NOTES.md` a one-line note of what you are on, refreshed at least every 80
  minutes, so the orchestrator's watcher stays quiet. Nothing else is required in it. Read `swarm/M125/INBOX.md`
  when you refresh it, if it exists.
- Don't read the knowledge graph in full: its index and `swarm/sw facts show <id>` are fine.
- Stop when there is a result of Sec. 2, or a precise reason why none of the angles can work.
- Setup: Fable at effort max, no time limit, no referee until the lane ends. Don't commit; the orchestrator does.

**If it works:** Theorem 1 has no open hypotheses (given (ii-a)), the certificate programme for (i) can stop, and
the mechanism is the first thing to try on (AX0)(i) and (AX_p). **If it fails with a reason:** we learn either that
(i) needs reality (a complex formal solution) or that the certificates are the only route. Either answer settles
the question this lane was opened to ask.
