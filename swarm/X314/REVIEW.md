# X314 referee report

Reviewed the lane at 7120f82, R25. X314 is a repository lane (Codex), outside the round's aim. Its question:
two QS tori of one helicity (C), or of independent helicities (I), in a nonsymmetric real-analytic filling
([43164507](../../knowledge/graph/43164507.md)). Paths below are relative to `swarm/X314` unless stated.

**How this review was done.** The lane states about 40 results in 45 files (5000 lines). I checked Theorem Q,
Corollary 14, Proposition 15, Theorem R, G §1 and Proposition 8 myself. Six sub-referees (Opus, cores 6–11) each
read one file group line by line and wrote independent scripts:

| Group | Scope | Scripts |
|---|---|---|
| A | rotation, rational-rotation, point-fold, force-rotation, resonance-rotation, meridian, momentum, zero-current | `review/A/` |
| B | stationary, orthogonal, active-regular, active-fold, closed-resonance, normal-frame | `review/B/` |
| C | motion, lines, conformal, affine, tangent, axial-scale, commuting | `review/C/` |
| D | metric, diagonal, complex, repeated, period-metric, quadratic-metric, projective, projective-vacuum | `review/D/` |
| E | envelope, coincidence, terminal, paired, axis | `review/E/` |
| F | finite, two, planar*, infinity, double | `review/F/` |

I did not take their grades on trust. I reran every script of theirs on cores 4–5 (about 6 min in all, the longest
`review/B/l10_ode.py` and `review/B/k_jets.py` at 2–2.5 min). Each one reproduces its log up to printed timings and
an appended exit line. B's `k_sing.py` was stopped without an answer and is superseded by `k_reduce.py`. I re-derived both errors that A reports (E3 and E2 below) by
hand, and checked F's finite §1 and Proposition 8 against my own reading. Where a grade below rests on a
sub-referee's line-by-line reading, I say so. That reading is a referee check, not the lane's internal one.

**Lane scripts.** All eight `NAME_check.py` reproduce byte for byte under
`SW_CORES=4-5 SW_MEM_GB=2 SW_THREADS=1 SW_TIMEOUT=300 swarm/sw run X314 swarm/X314/NAME_check.py`, in under 2 s
each. The outputs are in `review/NAME_rerun.txt`. Four caveats:
- C: `motion_check.py`'s line "squared-amplitude midpoint" checks only a root-sum identity. The decisive midpoint
  lemma (axial-scale.md:140–145) was not checked by the lane. `review/C/motion_review.py` checks it.
- E: `envelope_check.py`:26–27 are tautologies. `review/E/envelope_frame.py` checks the identities they stand for.
- B: `active_check.py` covers only part of active-fold.md. `review/B/m4_merid.py` and `m6_vert.py` cover the rest.
- A: `fold_check.py` inherits the missing column in point-fold §4 (see Errors).

All files that the lane's results cite are in git.

## What it answers

**Neither (C) nor (I) is decided.** The lane found no example, and it proves no theorem for unrestricted pairs.
What it does prove:

* **One genuinely new general tool, Theorem Q (ACCEPTED).** In an analytic filling whose lines all close, a
  force-free field is determined, on the connected domain, by its strength on one physical regular torus together
  with the oriented primitive orbit class. This holds with no QS and no matching of other tori. In the smooth
  category it gives flatness.
  - This extends brief item 4 ("vacuum fixes the field from either torus") from vacuum to all closed-line
    force-free fields.
  - It does **not** exclude a pair. It only says that in that class a pair must be two QS tori of one and the same
    unique continuation.
* **Rigidity under extra structural hypotheses** that analyticity does not supply. The brief said in advance that
  results of this kind would not count as the answer (BRIEF.md, "What is wanted"). They are:
  - Theorem H/P: a local projective or conformal symmetry of the line directions.
  - Theorem N: rotational total pressure $RQ=0$ on an open set.
  - Theorems B/C: finite trajectory spectra.
  - Theorem D: planar congruent lines.
  - §4: moving folds.

  Several of these are correct and some are useful. One of them, the four-hit comparison in F §5, is the only step
  in the lane that uses two tori. But the class it applies to is very thin: C judges Theorem H vacuous in practice
  as an obstruction, and I agree.
* The brief's suggestion "lines closed near both tori" is the class where Q lives. Q is the right first step
  there; the second step (comparing two traces of one continuation) was not attempted.

**The premise was right.** The brief asked for a general theorem or a construction and warned that the likely
outcome was a class result. That is what happened. The lane's honest lead sentence in result.md says the same.

## Verdicts

Notation as in result.md: a filling as in BRIEF.md, $J=\operatorname{curl}B$, $F=|B|^2$, $Q=p+F/2$. An **angular
torus** has nonconstant strength in one primitive phase in joint Boozer angles.

### Q. Closed-line force-free fields from one trace (trace.md, trace-geometry.md, next-return.md; my own check)

**Q1. Theorem Q, parts 1–2. ACCEPTED.**

*Hypotheses.* Two nonvanishing analytic MHD fields $B,\tilde B$ with a common embedded regular magnetic torus $S$.
Each field has its own collar of regular magnetic tori on which:
- all lines are closed;
- the pressure is constant on each of its own tori.

*Statement.*
1. At constant pressure on both collars, equal strength on $S$ (as a function of the physical point) and the same
   oriented primitive orbit class imply $B=\tilde B$ on the common connected domain.
   - The unoriented class gives the same conclusion up to sign.
   - A constant factor on the strength rescales the field.
2. At nonconstant pressure, the same conclusion holds if either
   - the spatial pressures agree up to a constant, or
   - both primitive periods are constant on their collars.
3. Smooth category: the conclusion is flatness of $B-\tilde B$ at $S$.

*What I checked line by line.*
- §1. The circulation comparison. Both orbit families lie in the same class $c$, and both $B^\flat|_S$ and
  $\tilde B^\flat|_S$ are closed. Hence $\langle[\beta]-[\tilde\beta],c\rangle\ge0$ from a $B$ orbit and $\le0$ from
  a $\tilde B$ orbit. Equality forces $B=\tilde B$ on $S$.
- §2 (1). The leading coefficient $C$ is tangent. Also $Q-\tilde Q=O(x^{k+1})$, $p-\tilde p=-x^kI$, and
  $\mathcal L_B\eta=0$ for $\eta=C^\flat|_{TS}$. The last identity uses closedness of $\beta|_S$ for
  $\langle C,\nabla_VB\rangle=\langle\nabla_CB,V\rangle$.
- §3 (2), by variation of constants:
  - At $k=1$ the term $(\nabla x\cdot\varepsilon)C$ appears, but the normal component of $\varepsilon$ solves a
    homogeneous equation with zero initial value, so $\varepsilon$ stays tangent.
  - The bound $T-\tilde T=O(x^k)$ comes from a flow box.
  - Pairing with the transported $\eta$ gives $\int|C|^2dt=-IH_0$.
- At constant pressure, or with $p=\tilde p$, we have $I=0$, so $C=0$. With constant periods, $H_0=0$, so $C=0$.
- The dependency finite §1 (primitive periods are analytic first integrals on closed-line collars) is ACCEPTED by
  F. It is M180's return-map technique.

**Q2. Theorem Q part 3 and §4 (5). ACCEPTED.**

Let $S$, the strength on $S$ and the oriented line class be preserved by an ambient isometry (with field reversal
for a reversed class).
- At constant pressure, the isometry preserves the closed-line field on the common domain. A connected group of
  rotations doing this commutes with $B$.
- At nonconstant pressure the conclusion holds unless all three of the following hold:
  - $p-p_0$ and $T-T_0$ have the same order $m$ in a flux label;
  - $\lim T'/p'=\Theta$ on all of $S$;
  - $\Theta\ge\int dt/F$ on every orbit, with $\Theta$ the explicit minimum (3) and therefore constant on $S$.

What I checked:
- The order count: $x-\tilde x$ has order $k-m+1$, and the positive geometric sums cancel.
- The minimizer and Cauchy–Schwarz.
- Formula (6), exactly (`review/trace_checks.py`).
- The dependency G §1 (period and action are flux functions; see Q5).

**Q3. Corollary 14. ACCEPTED.**
- In an analytic filling with all lines closed, one resonant angular torus fixes the whole field up to scale and
  sign. The inputs are its embedded shape and its unoriented primitive class. Proof: intrinsic uniqueness
  [60bf0101](../../knowledge/graph/60bf0101.md), plus G §1 (resonance forces constant pressure), plus Q.
- Mirror statement. Suppose a plane reflection preserves a regular torus of such a force-free field and its
  strength, and reverses the orbit class. Then the field is **vacuum**, with no sign hypothesis on the current
  factor. I checked:
  - the plane meets $S$;
  - $B$ is normal to the plane on a 2-dimensional patch;
  - hence $J\cdot n=0$ there, $\lambda=0$ on an open set, and $\lambda=0$ everywhere.

**Q4. Proposition 15. ACCEPTED** (given Q2 and G §1).

Setting: closed lines, primitive period constant on $S$, nonconstant pressure. Then
$$T'-\Theta p'=-2\mathcal K,\qquad \mathcal K=\int_0^Tf\,\mathrm{II}(B,\xi_t^\sharp)\,dt,$$
holds on every orbit of $S$. Here $f$ is the normal spacing ($\operatorname{div}_S(fB)=0$, unique up to an
orbit-constant factor), and $\xi$ is the minimizer of Q (3). Consequently $\mathcal K\ne0$ on one orbit is enough
for any trace isometry to extend.

What I checked:
- $g'=-2f\mathrm{II}$, the derivative of $Q$, and that $\eta=C^\flat-2f\mathrm{II}(B,\cdot)$ is closed with
  $\eta(B)=-p'$.
- The return derivative and the pairing with the minimizer.
- §2's rotational formula (3).
- The circular-section example, exactly and at 30 digits (`review/trace_checks.py`): the test is exceptional only
  at $|t_*|a/d=1$, i.e. one azimuthal turn per meridian.

Equation (2) holds without any isometry. On a transverse angular torus, $f$ is fixed up to one scalar
($f|B\times Y|$ constant). So (2) is a pointwise necessary condition on one closed-line QS torus at nonconstant
pressure: $\mathcal K$ must be an affine function of $\Theta$ over the orbits.

**Q5. G §1 (commuting.md §1). ACCEPTED** (also C).
- In an analytic filling with all lines closed and nonconstant pressure, $dS=-T\,dp$ for the action
  $S=\oint B^\flat$. Hence $S$, $T$ and $\bar F$ are flux functions.
- So an angular torus is transverse, even at a level with $p'=0$.
- This strengthens [bde114cd](../../knowledge/graph/bde114cd.md) in the all-closed class.

**Q6. Theorem R. ACCEPTED.**

*Hypotheses.* A regular torus of revolution with rotational strength, in an analytic filling with all lines closed.
No QS, and no symmetry of other levels.

*Statement.* Unless $[R,B]=0$ throughout:
- the pressure is nonconstant;
- the meridional speed is nowhere zero;
- the two orbit means $\overline{G_*}=0$ and $\overline{\chi G_*}=0$ hold;
- $T'/p'-\Theta=O(x^2)$.

What I checked line by line:
- (3), $C=(B\cdot C)\xi^\sharp$ from the zero mean of $b^Y$ and the minimization. Also that $U$ has a zero (zero
  enclosed flux of $R$).
- The projected identity (4), including (5), from the dual of $[fn,B]$ being
  $2f\mathrm{II}(B,\cdot)+d\beta(X,\cdot)$.
- $q_{k+1}$ and $[x^{k+1}](u-\bar u)$ from $\operatorname{div}[R,B]=0$.
- The cancellation to (6), and the ODE argument (a zero of $aU$ forces $aU\equiv0$).

For transverse QA tori of revolution this applies through [8115bb9a](../../knowledge/graph/8115bb9a.md) (the trace
is rotational).

### H/P. Local symmetries of line directions (result.md §1; sub-referees C and D)

**H0. What H assumes.** On some open set there is a nonzero infinitesimal projective or conformal $K$ with
$[K,B]\parallel B$. Since $K$ is polynomial, this continues to a global symmetry of the line foliation. Two
features make it weak in practice:
- The brief excludes commuting Killing fields, so only dilations, anisotropic affine maps, special conformal maps
  or projective maps remain.
- Only dilations are symmetries of the equilibrium equations. They are handled by E §4 with one torus.

No known one-torus example is known to have such a $K$. The lane has no route from QS to $K$ (motion.md:17).

**H1. Theorem F (axial-scale.md). Accepted in outline (C).**
- *Hypotheses.* Affine $K$ in the uniaxial form (1) with $c\ne d$, and two angular tori of independent
  helicities.
- *Statement.* Only the azimuthal vacuum survives.
- *The two-torus step, §§4–6: correct as written.*
  - Tangency forces $u=0$ and $cd<0$.
  - $m$ increases outward, so both tori are transverse with $\nabla p\ne0$.
  - Along a $K$-orbit, $A$ and $C$ scale like $e^{2ct}$ and $e^{2dt}$, so the orbit meets each torus twice.
  - QS fixes $|1+r(H/Z-1)|^2$ on each torus, which gives a common midpoint.
  - The invariant $A^{|d|}C^{|c|}$ and the midpoint lemma force $|c|=|d|$ and $|H|=1$.
  - Stops give an eikonal equation and planar single-frequency ellipses.
- C re-derived the midpoint lemma, which the lane's script does not check.
- Two corrections to the text:
  - line 145, "integrating from zero", should cite the monotone l'Hôpital rule;
  - line 156 should say that Theorem C forces $B=c\nabla\phi$, which contradicts the transversality and pressure
    of §4.
- Missing for ACCEPTED: nothing in F itself beyond those edits. Its dependencies (Theorem C, tangent §1, finite §1)
  are ACCEPTED below.

**H2. Theorem E (lines.md), conformal.md, tangent §§2–3. Accepted in outline (C).**
- affine.md and tangent §1 are **ACCEPTED**.
- The squarefree specialisation in conformal.md:62–64 and E §1 (BF ≡ 0 gives $c\nabla\phi$) are sketched but
  hold.
- Wording: "tangent to one selected torus" (lines.md:10) means tangent at every point of it, not the pointwise
  tangency of tangent §1.

**H3. Theorem G (commuting.md). Accepted in outline (C).** Invertibility of the horizontal matrix (line 31) is
terse.

**H4. Variable commutator factor: the metric family. ACCEPTED (D).** Files: metric, diagonal, complex, repeated,
period-metric, quadratic-metric.
- D re-derived 63 identities in exact sympy (`review/D/check_*.py`, 30 s in all; I reran all three).
- D read the logical steps line by line, and found every real Jordan type of $M$ covered (D's table).
- One unstated step, in quadratic-metric.md:46. "The energy varies over an open interval" needs the stop heights to
  vary. The fix: the stop set $\Sigma=\{Dz=0\}$ is transverse to $B$; if $z$ were constant on $\Sigma$, then $B$
  would be tangent to that plane on $\Sigma$, a contradiction.
- A harmless overall sign at metric.md:26.

**H5. Theorem P and projective-vacuum. ACCEPTED (D),** given Theorem E.
- D checked that the "continuation at infinity" continues only the algebraic germ (3) over a Zariski-open set. No
  global continuation of the physical field is assumed.
- **Standalone corollary (projective §2), ACCEPTED.** It needs no QS and no filling. If an analytic MHD field has
  a projective line symmetry with $c\ne0$ and $B\cdot c\not\equiv0$, then $p$ is constant and $J=0$.

**H6. Theorem H as a whole (motion.md). Accepted in outline.**
- C and D found the case split complete.
- Its components are ACCEPTED or accepted in outline: H1–H5, and Theorems B, C and two §6 (F2, F4).
- Missing for ACCEPTED:
  - the outline items in H1–H3 written out;
  - a second reading of E §1;
  - the edits listed.

### N. Rotational total pressure (result.md §2; sub-referees A and B)

**N1. Theorem A and Lemma 1 (rotation.md). ACCEPTED (A).**
- *Hypotheses.* $RQ=0$ on an open set, and one angular torus with irrational direction.
- *Statement.* $[R,B]=0$, preserving the filling and the axis.

**N2. Lemma 2, point-fold §§1–3. ACCEPTED (A).** `review/A/jet_flint.py` re-derives table (3) and (4) over
$\mathbb Q$ with a general jet of $Q$.

**N2'. Lemma 2 §4** ($L$ constant on $S$ only). **Statement true; the proof as written misses a column. Corrected in this review (A, rerun by me).** See Errors E1.

**N3. Proposition 3, Theorem I, Theorem J. ACCEPTED (A).** Respectively: some nonclosed line gives $D=0$ on an
orbit; constant pressure; resonance.

**N4. Proposition 12 (meridian.md, $\ell=0$). Accepted in outline after correction.** See Errors E2.

**N5. Proposition 4 (zero-current.md). ACCEPTED (A).**
- *Vacuum case.* A vacuum field with rotational strength commutes with the rotation.
- *Force-free case.* The same holds with all lines closed, constant pressure, and $J=0$ at one point.

**N6. Theorem K (closed-resonance.md) and Lemma 9 (normal-frame.md). ACCEPTED (B).**
- *Theorem K.* $RQ=0$ on an open set, all lines closed, and one resonant angular torus give $[R,B]=0$. Constant
  pressure is forced by G §1.
- B's independent check of the §4 jets:
  - `review/B/k_jets.py` recomputes them in unscaled magnetic time through order 5.
  - `review/B/k_reduce.py` reduces them; Singular then returns the unit ideal on $mtN\ne0$ and on the slice
    $t=-1$.
- `normal_check.py` treats the exceptional $t=-1$ as the text says.

**N7. Theorem M (active-fold.md §§1–7). ACCEPTED given Proposition 11 (B).**
- B re-derived §§1–7 by hand, with exact Taylor checks:
  - `review/B/m4_merid.py` for (3)–(4);
  - `review/B/m6_vert.py` for §§6–7 at $m_*=2,3$, a quadratic-in-$z$ model, the general $m_*$ by hand.
- The final step (line 178) needs one more sentence. With $\partial_zQ=0$, $B_z=0$ on all tori, which is impossible
  for a dense line.
- The headline (any finite transform, some nonclosed line) is an assembly of A, I, J, L, Proposition 11 and §§1–7.
  It is **accepted in outline**.
- `active_check.py` checks (1), $m''$, $m'''$, (4) given $n'',z''$, (6), $c_*$ and the vertical arc. It does not
  check (2), (3), §4, §5 or the §§6–7 coefficients.

**N8. Proposition 11 (active-regular.md), Theorem L (stationary.md), Lemma 10 (orthogonal.md). Accepted in
outline (B).** For ACCEPTED, three asserted steps need to be written out:
- active-regular.md:77: $\sigma_1$ independent of the orbit "by straight angles". Also the §4 contact argument.
- stationary.md:18: the adaptation of X144 shear §1 to a general rational basis.
- orthogonal.md:74: "the same argument applies at the other zero".

B checked Lemma 10's ODE by series (`review/B/l10_ode.py`).

**N9. Theorem N (momentum.md) as a whole. CLAIM.**
- The case split is complete (A).
- The third bullet ($L$ constant on $S$) has the gap E3 in the subcase: active pressure, all lines closed,
  transverse, with a critical-time fold.
- The first two bullets rest on:
  - Theorem M (outline) and Proposition 12 (outline) for some nonclosed line;
  - Theorem K (ACCEPTED) for all-closed resonance.

  So they stand **in outline**.

### Moving fold under rotational total pressure (result.md §4; sub-referee E)

**Standing setting.** $RQ=0$ on an open set, and a transverse angular torus with variable $L=R\cdot B$. Beyond
Proposition 13: constant pressure and all lines closed.

**M1. Theorem S (coincidence.md). ACCEPTED (E).**
- *Hypotheses.* Two distinct analytic force-free fields with:
  - closed lines in their regular collars;
  - identical **spatial** strength;
  - current factors of the same strict sign;
  - agreement at one point.
- *Statement.*
  - The coincidence is isolated on a section, of negative index.
  - The fixed-energy return modulo the flow is the identity.
  - The normal holonomy is $\pm I$.
  - A parallel frame diagonalises the normal Hessian of $1/|B|$.
  - The same holds at zeros of $[R,B]$ when $RF=0$ and $\lambda\ne0$.
- E re-derived §2 line by line (`review/E/s_t_algebra.py`).

**M2. Proposition 13 (envelope.md). Accepted in outline (E).**
- What E verified:
  - the strict sign $d(\ell^2)/dt=r^2Pm^2/c>0$ along a simple moving fold;
  - that the fold ends at a stop before the next critical time;
  - all case orders of the zero of $\dot F$.
- **Lane check.** Two lines of `envelope_check.py` ("mean radial", "mean tangential", lines 26–27) are tautologies.
  They compare a formula with its own rearrangement, so the frame identities (4) were not checked by the lane.
  `review/E/envelope_frame.py` checks them from Cartesian derivatives at 60 digits.
- For ACCEPTED: write out the Gronwall elimination of §§4–5.

**M3. Proposition 16 (terminal.md), Theorem T (paired.md), Corollaries 18, 19, 21. Accepted in outline (E).**
- E checked the sensitive steps:
  - the umbilic extension in 16 §4;
  - the lower endpoint in T;
  - $|M|=1$, by the winding of the matching angle and the embedding.
- E suggests that paired.md Part 3 cite Theorem S instead of Q. Both apply: $\rho_*B$ and $B$ coincide on all of
  $S$.
- Corollary 18 depends on the common magnetic-time period on all of $U$ (axial-scale §1 / M180 §5.3).

**M4. Proposition 17, Corollary 20 (axis.md). Accepted in outline (E).** One gap, at axis.md:46: "W cannot
vanish identically" is unjustified. The fix: $W\equiv0$ gives $D=0$ and $Y=\beta R$. Then $K=R-(L/F)B$ is a
horizontal normal variation, which contradicts the identity return as in terminal §3.

Everything in §4 is a restriction on a hypothetical counterexample **inside the scalar class $RQ=0$**. Nothing in it
leads to a contradiction.

### Finite spectra, planar lines, infinity, X142 sign (result.md §5; sub-referee F, my check of §1 and Prop 8)

**F1. finite §1. ACCEPTED (F, me).** On a collar of regular tori with all lines closed, the primitive period is an
analytic first integral. Proof: an analytic return map to a disk is the identity, and the return time is the
primitive period. This is a dependency of Q, F and G.

**F2. Theorem C. ACCEPTED (F).**
- *Hypotheses.* Periodic trajectories with finitely many positive Cartesian harmonics in magnetic time on an open
  set, which are either planar there or have a sum-free support.
- *Statement.* One angular torus forces $B=c\nabla\phi$; the transverse case is impossible.

**F3. Lemma 2, finite §4. ACCEPTED (F).** Finite support plus one rotational trace on a torus of revolution
(with $\ell\ne0$ and nonzero meridional speed) gives $[R,B]=0$.

**F4. Theorem B and the quadratic-pressure corollary (two.md §6). ACCEPTED (F).**
- *Theorem B.* At most two positive harmonics per trajectory on an open set: resonance gives $c\nabla\phi$; the
  transverse case is exactly the axisymmetric oscillator (11) with $|\iota|=2$.
- *Corollary.* If $Q=p+|B|^2/2$ is a quadratic polynomial on an open set (no periodicity assumed), one angular torus
  forces a commuting rotation.
- F checked (11) independently in Cartesian coordinates. Missing note at two.md:43: it uses $\dot v_y=0$
  ($Dv_y=-Cw_y$), which is true but unstated.

**F5. Proposition 8 (infinity.md). ACCEPTED (F, me).** No constant-pressure filling agrees on an open set with a
Cartesian polynomial field, or with a global analytic field that has a regular homogeneous expansion at infinity.
- I checked:
  - the virial identity for $m\le-2$;
  - $f\not\equiv0$ via $H^1(S^2)=0$;
  - the exponential growth of the leading current factor along forward $v$-orbits in $\{f>0\}$, hence $J=0$;
  - that a global gradient field cannot have a closed axis.
- The last paragraph (affine current, arbitrary pressure) depends on H and stays at H's grade.

**F6. double.md. Identities ACCEPTED (exact, F).** The disclaimer is accurate: this does not settle
[d975806e](../../knowledge/graph/d975806e.md).

**F7. Theorem D (planar.md, planar-jet, planar-rank, planar-pencil). Accepted in outline (F).**
- Its hypotheses are exactly those of X169 P5 ([9d82e1fc](../../knowledge/graph/9d82e1fc.md)): planar
  trajectories and congruent orbits in aligned flow time.
- It upgrades P5 to full rigidity: a commuting rotation preserving the torus.
- F re-derived planar-jet (2) by hand.
- For ACCEPTED it needs:
  - a second reading of planar-rank.md:36, :40 and planar-pencil.md:74–80;
  - the sentence that the rank bound of X169 degree §1 holds on the whole section circle, not only on an interval.

**F8. two-circles.md.** No new claim (the lane's own 07:57 correction): alternate derivations of X169 disk.md
([94fc7088](../../knowledge/graph/94fc7088.md)). Not reviewed.

## Errors and overstatements

- **E1. point-fold.md:120–122** (Lemma 2 §4: $L$ constant on $S$, $L_1(y)$ varying).
  - The lane writes $\dot U-(Fr^2-b^2)$ as a combination of $FC$, $FG$ and $G$. In fact it is
    $$(a-df)C+(d+\theta_y)FC+\theta_yd\,FG+\theta_y(a-df)G,\qquad a-df=h_*p'\ell.$$
    The column $C$ is missing whenever $p'\ne0$, and momentum.md §3 uses this lemma exactly then.
  - The statement still holds:
    - at $b^2=3/4$, $\det[C,FC,FG,G]$ on rows 2,4,5,6 has no $w^5$ term, so the lane's coefficient $16807/81920\,f_2^3$
      still decides when the coefficient of $C$ is constant;
    - if every coefficient varies with the orbit, $\det[T,C,FC,FG,G]$ on rows 2,4,5,6,7 has $w^8$ coefficient
      $21609/655360\,f_2^5\ne0$.
  - Evidence: `review/A/jet_flint.py`, exact over $\mathbb Q$ with python-flint; I reran it. `fold_check.py` checks
    the text as written and inherits the missing column.
- **E2. meridian.md:49–51.** Following the root drops the chain-rule term.
  - I re-derived it. $a=m\rho\dot\rho$ does not depend on $y$, so $d_y=(\dot r_ya+r_y\dot a)/a^2$. Differentiating
    $d=\dot r/a$ along $\dot y=-\dot r/r_y$ gives $\ddot r=0$ at each root, not $\ddot r+\dot r\dot r_y/r_y=0$
    (`review/A/meridian_root.py`). Lines 51–58 argue from the wrong identity.
  - Correct ending: the force is radial about $(r_*,z_*)$, so $\ddot r=\mu(t)(r-r_*)$. At a root this gives
    $\mu\equiv0$ on a time interval. Then $\nabla Q=0$ on an open set and $F$ is constant on $S$, a contradiction.
  - Proposition 12 survives.
- **E3. momentum.md:43–57 (Theorem N §3), a gap.**
  - Subtracting the two passes correctly gives $jG+bC+eS_*=0$. But the pass equation is
    $$\dot U/F=(\beta j+\lambda_0)C+\lambda_1S_*+\mu G,\qquad \mu=-\frac{h_*k_1k_2(L_{1,1}-L_{1,2})}{k_1-k_2}.$$
    The lane drops $\mu G$. I checked by hand that the residual is $k_i(j_i-j)G$ with
    $j_1-j=-k_2(j_1-j_2)/\Delta k$; `review/A/two_pass.py` agrees.
  - Eliminating $G$ through the Gram equation puts $\mu/j$ into the coefficients, and $\mu/j$ is time-dependent when
    $\Gamma=h_*p'\ne0$.
  - For $\Gamma=0$ the term can be absorbed. For $\Gamma\ne0$ without a fold, only the Gram equation is used, so
    those cases stand in outline.
  - **Not proved:** the case of active pressure ($p'\ne0$ at $S$), all lines closed, transverse, $L\equiv\ell\ne0$
    on $S$, with a critical-time fold. There active-fold §§2–7 are applied to the wrong pass equation.
- **result.md §2** states the third bullet of N ("$L=R\cdot B$ constant on the selection alone") without that
  exception. Until E3 is repaired, that bullet holds except in the subcase above.
- **result.md §6** says the eight scripts are "exact internal checks" of the listed items. Three of them check less
  than that:
  - envelope_check.py:26–27 are tautologies (E). The frame identities (4) are now checked in
    `review/E/envelope_frame.py`.
  - motion_check.py:89 checks only the root sum, not the midpoint lemma (C).
  - active_check.py does not check (2), (3), §4, §5 or the §§6–7 coefficients of active-fold.md (B). B's scripts
    `review/B/m4_merid.py` and `review/B/m6_vert.py` now cover (3)–(4) and §§6–7.
- **Smaller fixes**, none of which changes a statement:
  - axial-scale.md:145: cite the monotone l'Hôpital rule.
  - axial-scale.md:156: Theorem C gives $c\nabla\phi$, which is excluded by §4.
  - quadratic-metric.md:46: the stop heights vary (fix in H4).
  - axis.md:46: $W\not\equiv0$ (fix in M4).
  - two.md:43: the unstated $\dot v_y=0$.
  - planar.md:13: the global rank bound.
  - metric.md:26: overall sign.
  - lines.md:10: "tangent to one selected torus" means at every point.
  - paired.md Part 3 can cite S instead of Q.

## Relation to the graph

No accepted fact is contradicted. Proposed new entries follow (statement, scope, grade, evidence).

1. **Closed-line force-free fields are fixed by one strength trace.** (Theorem Q.)
   - *Statement.* Let two nonvanishing real-analytic MHS fields share an embedded regular magnetic torus $S$. Assume
     each has a collar of its own regular magnetic tori with all lines closed and leafwise constant pressure.
     - If both pressures are constant, equal strength on $S$ (as a function of the point) and the same oriented
       primitive orbit class force equality on the common connected domain.
     - At nonconstant pressure the same holds if the spatial pressures agree up to a constant, or if both primitive
       periods are constant.
     - In smooth regularity the conclusion is flatness at $S$.
     - Any ambient isometry preserving $S$, its strength and the oriented class preserves such a field. A
       connected group of such rotations commutes with $B$.
   - **ACCEPTED** (X314 REVIEW, Q1–Q2). Files: `swarm/X314/trace.md`, `swarm/X314/finite.md` §1. One torus.
   - Extends the vacuum remark in X314 BRIEF item 4.
   - **Consequence.** Combined with [8115bb9a](../../knowledge/graph/8115bb9a.md) (a transverse QA torus of
     revolution has rotational trace): in an analytic force-free filling with all lines closed, a transverse QA torus
     of revolution forces a commuting rotation. This is new beside [5b9fce30](../../knowledge/graph/5b9fce30.md),
     which needs irrational transform or nonzero shear.
2. **Resonant shape determines the field; a mirror forces vacuum.** (Corollary 14.)
   - *Statement.*
     - In an analytic filling with all lines closed, the embedded shape and unoriented primitive class of one
       resonant angular torus determine $B$ up to scale and sign.
     - A plane reflection preserving one regular torus and its strength, and reversing the orbit class, forces
       vacuum in a closed-line force-free field, with no sign hypothesis on the current factor.
   - **ACCEPTED** (Q3). Extends [60bf0101](../../knowledge/graph/60bf0101.md). File: `swarm/X314/trace.md` §5.
3. **All-closed fillings with nonconstant pressure have no resonant angular torus.** (G §1.)
   - *Statement.* In an analytic filling with all lines closed and nonconstant pressure, the primitive period and
     action are flux functions, so every angular torus is transverse, also where $p'=0$.
   - **ACCEPTED** (Q5). Strengthens [bde114cd](../../knowledge/graph/bde114cd.md) in this class. File:
     `swarm/X314/commuting.md` §1.
4. **A radial return formula on a closed-line torus, and two tests for rotational traces.** (Proposition 15,
   Theorem R.)
   - *Proposition 15.* With all lines closed and nonconstant pressure, $T'-\Theta p'=-2\mathcal K$ holds on every
     orbit of a regular torus. A trace isometry extends to the field unless $\mathcal K\equiv0$.
   - *Theorem R.* On a regular torus of revolution with rotational strength, in an analytic filling with all lines
     closed, a field without the rotation needs:
     - nonconstant pressure;
     - nowhere-zero meridional speed;
     - $\overline{G_*}=\overline{\chi G_*}=0$;
     - $T'/p'-\Theta=O(x^2)$.
   - **ACCEPTED** (Q4, Q6). Files: `swarm/X314/trace-geometry.md`, `swarm/X314/next-return.md`.
   - The circular-section example is exceptional only at one azimuthal turn per meridian.
5. **Scalar symmetry of total pressure.**
   - **ACCEPTED** (N1–N3, N5): if $RQ=0$ on an open set for a rotation $R$, one angular torus forces $[R,B]=0$ in
     each of these cases:
     - the torus is irrational (Theorem A);
     - some line is nonclosed and the pressure is constant (Theorem I);
     - some line is nonclosed and the torus is resonant (Theorem J);
     - vacuum, with rotational strength and no QS (Proposition 4);
     - all lines closed and the torus is resonant (Theorem K).
     Files: `swarm/X314/rotation.md`, `rational-rotation.md`, `point-fold.md`, `force-rotation.md`,
     `resonance-rotation.md`, `zero-current.md`, `closed-resonance.md`, `normal-frame.md`.
   - **Accepted in outline** (N7, N8, N4): the same with some nonclosed line and any angular torus of finite
     transform (Theorem M, with Proposition 11, Theorem L and Proposition 12). It follows that under $RQ=0$ no
     sheared angular torus exists without the rotation.
   - **CLAIM:** Theorem N as a whole, because of E3 (N9).
   - New, beyond [9fb472d0](../../knowledge/graph/9fb472d0.md) (separated total pressure).
6. **Finite trajectory spectra.** (Theorems B, C, the finite §4 lemma, the quadratic-$Q$ corollary.)
   - *Statement.* An angular torus forces rotation if, on an open set, any of these holds:
     - trajectories in magnetic time have at most two positive harmonics;
     - they have finitely many harmonics and are planar or sum-free;
     - $p+|B|^2/2$ is a quadratic polynomial.
   - In the transverse two-harmonic case the field is exactly the oscillator with $|\iota|=2$.
   - **ACCEPTED** (F2–F4). Files: `swarm/X314/finite.md`, `swarm/X314/two.md`.
   - Nearest fact: [a63fcd5b](../../knowledge/graph/a63fcd5b.md).
7. **No polynomial force-free filling.** (Proposition 8.) Also none with a regular homogeneous expansion at
   infinity. **ACCEPTED** (F5). File: `swarm/X314/infinity.md`.
8. **Projective line symmetries force vacuum.** A projective line symmetry with $c\ne0$ and $B\cdot c\not\equiv0$
   forces constant pressure and zero current, with no QS. **ACCEPTED** (H5). File: `swarm/X314/projective.md` §2.
9. **Theorem H/P.** Local projective or conformal line symmetry plus two angular tori (one if non-affine) force a
   commuting rotation. **Accepted in outline** (H6).
   - Only the uniaxial step uses two tori.
   - Record it with the note that no known field satisfies the hypothesis.
10. **Theorem D.** Planar congruent transverse tori are rigid. **Accepted in outline** (F7). It upgrades
    [9d82e1fc](../../knowledge/graph/9d82e1fc.md) and answers the congruent half of
    [74af2f38](../../knowledge/graph/74af2f38.md).
11. **Moving fold.**
    - Theorem S: **ACCEPTED** (M1). It stands on its own as a comparison theorem for closed-line force-free fields.
    - Propositions 13, 16, 17; Theorem T; Corollaries 18–21: **accepted in outline**, as restrictions inside
      $RQ=0$ (M2–M4).

The open facts [43164507](../../knowledge/graph/43164507.md), [2baabc0b](../../knowledge/graph/2baabc0b.md) and
[d975806e](../../knowledge/graph/d975806e.md) stay open.

## Bearing on M281 and M289

**M289 (shear at one QS torus).**
- **Q needs closed lines on a collar, so it never applies at a sheared torus.** All of result.md §§3–4 is
  zero-shear information.
- **Q §1 extends, and that extension is relevant to M289.** The circulation comparison works for any torus once
  the orbit class is replaced by the asymptotic cycle. This is my own lemma, a CLAIM with complete proof:
  - *Setting.* $B,\tilde B$ are tangent to $S$ with tangent currents and equal strength. They preserve area
    densities $f\,dA$ and $\tilde f\,dA$, with positively proportional classes $[i_B f\,dA]$ and
    $[i_{\tilde B}\tilde f\,dA]$ in $H^1(S)$. For irrational tori this is the same transform and orientation.
  - *Statement.* Then $B=\tilde B$ on $S$.
  - *Proof.* $\int\alpha(B)f\,dA=\int\alpha\wedge i_Bf\,dA$ depends only on the classes, and Cauchy–Schwarz runs in
    both directions.
  - *For M289.* On an irrational torus, $|B|$ and $\iota$ fix the trace. Combined with M289's note that there QS
    depends on the trace alone, QS of an irrational torus is a condition on $(S,|B|_S,\iota)$.
- **Under $RQ=0$, single sheared tori are excluded.** If $RQ=0$ on an open set, Theorems A, I and J (ACCEPTED)
  exclude a nonsymmetric field with one angular torus in each of their cases:
  - irrational;
  - nonclosed line with constant pressure;
  - nonclosed line with resonance.

  A sheared torus has nonclosed lines nearby. So in (A), a sheared nonsymmetric example needs total pressure that is
  not rotational about any line, at least in those cases.
  - Theorem M (N7, accepted in outline) completes the list for every finite transform. Together these give: if
    $RQ=0$ on an open set, no sheared angular torus exists without the rotation.
  - The corollary of two.md §6 also excludes quadratic $p+|B|^2/2$.
- **Q and flat.md together.** In smooth regularity, Q gives flatness of $[R,B]$ at a torus of revolution with
  rotational strength bounding a closed-line force-free collar. M289's flat.md (flat-defect continuation on a
  constant-pressure side, CLAIM) would then give rotation on that side. Worth one line in M289, but closed lines on
  a side means zero shear there.

**M281 (useful smooth QS shells).** The X314 tools that survive in smooth regularity are:
- Q's flatness;
- G §1 ($dS=-T\,dp$ and $T$ a flux function where $p'\ne0$);
- Proposition 15 (2).

Two consequences for closed-line shells:
- **Pressure bands.** On a smooth band of constant rational transform with $dp\ne0$, every QS torus is transverse
  (smooth G §1). Each one satisfies $T'-\Theta p'=-2\mathcal K$, with $f$ fixed up to one scalar by
  $f|B\times Y|=$ const. So $\mathcal K$ must be affine in $\Theta$ over the orbits of each torus. That is a
  concrete per-torus necessary condition for any closed-line candidate shell with (U3).
- **Force-free bands.** On the force-free rational bands of M180 smooth §3, Q's smooth flatness applies instead.
  Any isometry preserving one torus of the band, its strength and its class preserves the field to infinite order
  at that torus.

Everything else in X314 (H, N, B–D) uses analyticity.

## Open questions

1. **Uniqueness without closed lines.** Let two force-free (or MHS) fields share a magnetic torus $S$ with the
   same strength on $S$ and the same transform on $S$. Suppose also that they have the same transform profile as a
   function of enclosed toroidal flux. Do they coincide?
   - §1 extends (lemma above). At constant pressure the leading difference is then $\eta=a(d\theta-\iota\,d\varphi)$
     with one constant $a$ per order, so one scalar per order must be fixed by the profile.
   - This is the natural generalisation of Q to sheared tori.
2. **Realisation.** For which embedded tori with a marked class does a closed-line force-free continuation with
   resonant angular trace exist? By Corollary 14 it is unique when it exists.
   - In (C) with a resonant torus, a pair in that class is a second angular torus of the continuation of the first.
   - X141's continuation (isolated, [78db043f](../../knowledge/graph/78db043f.md)) has none; no other continuation
     has been studied.
3. **The exceptional slope.** Does a nonsymmetric analytic all-closed filling with nonconstant pressure contain a
   torus of revolution with rotational strength? It must pass $\mathcal K\equiv0$, $\overline{\chi G_*}=0$ and
   $T'/p'-\Theta=O(x^2)$.
4. **The gap E3.** Theorem N in the subcase: active pressure, all lines closed, transverse, $L$ constant on $S$,
   critical-time fold.
5. **Noncongruent planar transverse tori** (the second half of [74af2f38](../../knowledge/graph/74af2f38.md)).
6. **Variable momentum under $RQ=0$, all lines closed.** Can the moving-fold restrictions of §4 ($|M|=1$, discrete
   symmetry, identity return on all orbits, Corollary 21) be met at all? No example of any field satisfying them is
   known.

## Tools and techniques

- **Circulation comparison** (Q §1, extended above). This is a cohomological comparison of $B^\flat|_S$ on a
  common torus. It gives the whole tangent trace from $|B|$ and the class or cycle. It is short and general.
- **First-differing-jet return identity with a positive form** (Q §3). Compare the two flows from one point over a
  period, and pair with the transported leading covector. The result is a sign identity $\int|C|^2=-IH_0$.
  - It is the mechanism behind Q, R and S.
  - It should work wherever two equilibria share a closed-line torus, for example in comparing a candidate with
    its isometric images, or two branches in a continuation.
- **Radial return formula** $T'-\Theta p'=-2\mathcal K$ (Proposition 15). A computable single-torus test from
  embedded data. Recommended to M281 and to any construction on a closed-line torus.
- **Pullback of force balance under affine or projective flows over an exponential-polynomial ring** (H/P). It
  makes a line symmetry into polynomial identities. It is reusable if a symmetry ansatz ever appears, but has no
  present target.
- **Four hits along a commuting motion** (F §5). The only mechanism in the lane that transports information
  between two tori. It needs a motion, which a general field does not supply.

## Important

1. **Do not record Theorem N as proved.** Its "L constant on the selection" bullet has a gap (E3) in the subcase:
   active pressure, all lines closed, transverse, with a critical-time fold. The components listed in graph item 5
   are ACCEPTED separately.
2. **Three lane scripts check less than result.md §6 says.**
   - envelope_check.py:26–27 are tautologies.
   - motion_check.py does not check the midpoint lemma.
   - active_check.py omits most of active-fold §§2–7.

   The decisive identities are now checked by the review scripts. Cite those, not the lane's lines, as exact
   evidence for (4) of envelope.md, for F §5 and for Theorem M.
3. **Theorem Q is the result worth carrying forward.** No accepted fact is shown wrong.

## Next steps

1. **(Recommended lane, one torus.) Q without closed lines.**
   - Prove or refute open question 1 for force-free fields, first at a sheared rational torus.
   - The output decides whether a QS torus with prescribed shear is a well-posed unique continuation problem. That
     feeds 2baabc0b and M289.
   - Fable or Opus, 4 h, pencil and paper, sympy for the next-order coefficient.
2. **(Recommended, follows the lane's own first recommendation.) Continuation from one resonant torus.**
   - In the closed-line force-free class, compute the unique jet of the field from the shape of one resonant
     angular torus (Corollary 14). Derive the first condition that a second angular torus of the same continuation
     imposes.
   - This is version (C)'s cleanest open subclass: closed lines, constant pressure, one surface determining
     everything.
   - 6 h, one core, symbolic.
3. **Repair E3** only if Theorem N is wanted in the graph. Its hypothesis $RQ=0$ is not supplied by analyticity,
   and the remaining subcase is narrow. Low priority.
4. **Do not continue the H, N or §4 directions.** Each adds restrictions inside a class (line symmetry, scalar
   symmetry, moving folds) that a general field does not enter. The lane's two-torus mechanism exists only in the
   presence of a motion.
