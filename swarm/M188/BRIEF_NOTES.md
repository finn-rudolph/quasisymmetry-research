# M188 brief notes

## Closest earlier work

- **X140** (R21, Astra).
  - Vacuum candidates on the potential disk: analyticity, finiteness unless $\mathcal T\equiv0$, order at most 3 when
    $\mathcal T\equiv0$, weak symmetries and waveforms, selection, and collar/accumulation rigidity.
  - Graph: e51972a2, 85f1eafb, 18a60bf8, 3bb84886, ff4c5d30.
  - Its open questions 2–3 became [3c2a0e8c]. The work is local at closed orbits; no existence result.
- **X141** (R21). A resonant (1,0) QA leaf in a filled nonsymmetric vacuum [99f4cd15, 78db043f]. Closure comes from a
  reversing reflection. Its result.md says transverse QS must leave that closed-line class because "the magnetic time
  period is a submersion on the disk".
- **X145** (R21). The single-torus rank test and common profiles [caa0259d]. Single-torus classification of annular
  López fields [c88d7cfc].
- **M183** (R23). Two-torus exclusions in the single-chart harmonic-morphism vacuum [2229f7c4]. Its open question 1
  includes one transverse torus in that class; it goes to X169 with the referee extension.
- **X144 and X148.** Transverse QS leaves in force-free and pressure fillings. All lines are closed and the shear is
  zero. In X144 closure comes from the free current.
- **Literature.** `refs/Exact_QS_surface.tex` solves vacuum QS on one surface locally and leaves realization with an
  axis open.

## What is new

- **Problem split.** Finite return versus infinite return, by observation (A). The finite-return case contains X140's
  exceptional set $\mathcal T\equiv0$ (85f1eafb).
- **Reflection parity (B).** It excludes the only known closed-line vacuum mechanism that has functional freedom, at
  every amplitude. It applies to every leaf meeting the mirror plane, rational or not.
- **X141's period remark is a near-$c\nabla\phi$ statement.** It is not the reason for the exclusion (first test).
- **Perspective.** The question becomes one about where a vacuum field's integrability comes from. Earlier work used
  jets at orbits instead.

## Proofs of (A) and (B) (brief writer, internally checked, not refereed)

**(A) Global finite return.**
1. Let $D$ be a potential disk, i.e. a level set of $\Phi$ meeting the solid. $P$ is the return after one potential
   period. $P$ is real analytic on all of $D$, because every line of the filled solid returns.
2. A smooth leaf on which $\iota=j/q$ carries an invariant smooth area form, since the flow is divergence-free and
   tangent to a smooth filling. Its section circle therefore has a smooth invariant measure of full support, so
   $P|_\Gamma$ is conjugate to rotation by $2\pi j/q$, and every orbit has period $q$.
3. If $\iota\equiv j/q$ on an open interval of leaves, then $P^q=\mathrm{id}$ on an open set, hence on the connected
   disk $D$.
4. Now let $S$ be transverse with section $\Gamma$. On the line through $a\in\Gamma$,
   $F(a,t)=f(M\alpha(a)+(M\iota-N)t)$ with $t\in[0,2\pi q)$. The coefficient $(M\iota-N)\,2\pi q=2\pi(Mj-Nq)$ is a
   nonzero multiple of $2\pi$. So $A_g(a)=\int_0^{2\pi q}g(F(a,t))\,dt$ does not depend on $a\in\Gamma$.
5. $A_g$ is continuous on the disk bounded by $\Gamma$ and constant on its boundary. So it is constant there or has an
   interior extremum.

**(B) Parity.**
1. Let $R$ be a plane reflection with $\mathbf B\circ R=-R_*\mathbf B$ on an open set. Both sides are analytic, so the
   identity holds on the connected domain.
2. On the mirror plane $\Pi$, the tangential part of $\mathbf B$ changes sign, so $\mathbf B\perp\Pi$. Hence $\Phi$
   is constant on each component of $\Pi\cap U$.
3. A line through $p\in\Pi$ is mapped onto itself, reversed. Measuring potential time $t$ from $p$, the reflection
   acts as $t\mapsto-t$, and $F\circ R=F$. Hence $F(p,t)=F(p,-t)$.
4. Let a leaf $S$ meet $\Pi$. $S$ is transverse to $\Pi$, since $\mathbf B\in TS$ is normal to $\Pi$. A component
   $\gamma$ of $S\cap\Pi$ is a closed curve transverse to the flow on $S$. It is essential and is a whole level circle
   $\{\varphi_B=\varphi_0\}$ of $S$, because $\varphi_B=\Phi/G+\text{const}$ on $S$.
5. Every line of $S$ meets $\gamma$. For irrational $\iota$ this is density. For closed lines it holds because a
   transversal has intersection number of one sign, so it cannot be disjoint from a closed orbit.
6. So for every $\theta\in[0,2\pi)$, $f(c+s)=f(c-s)$ for all $s$, where $c=M\theta+(M\iota-N)\varphi_0$. Here $s$
   ranges over all of $\mathbb R$:
   - if $\iota$ is irrational, $t\in\mathbb R$;
   - if $\iota=j/q$, one closed period gives $|s|$ up to $\pi|Mj-Nq|\ge\pi$.
7. Since $M\ne0$, $c$ covers the circle. Then $f(x)=f(y)$ for all $x,y$: take $c=(x+y)/2$. So $f$ is constant.
8. For $M=0$ the condition only says that $f$ is even. In the resonant case $F$ is constant on each line. Neither is
   excluded.
9. If $\Pi$ meets the axis, every leaf meets $\Pi$. The component of $\Pi\cap V$ through the axis point runs from
   inside $S$ to $\partial V$, and $S$ separates the two.

## First test

**Script and record.** `swarm/M188/brief/mirror_test.py`, output `swarm/M188/brief/mirror_test.txt`, sha256
`c6fa8dc084e9f4e6632cb32bfc08d33e91388a32335582e34bcc5442ad2f9baa`. Command:
`SW_MEM_GB=1 SW_THREADS=1 swarm/sw run M188 swarm/M188/brief/mirror_test.py`. It finished in under a minute and used
well under 200 MB.

**Field.** $\Phi=\varphi+\epsilon\,Y_9(1.5R)\cosh(1.5z)\sin 9\varphi/|Y_9(1.5)|$. It is harmonic and reversed by
$y\mapsto-y$ (and by 17 further mirror planes). There is no continuous symmetry. The parameter $\delta=9\epsilon$ is
the modulation of $R B_\varphi$ at $R=1$.

**Results** (numerical, float64, DOP853 at rtol $10^{-12}$):
1. **Identity return.** $\max|P(a)-a|$ is $2.3\times10^{-12}$ at $\delta=0.05$ and $1.4\times10^{-12}$ at
   $\delta=0.3$, over 12 points each.
2. **Period $T=\oint dl/|\mathbf B|$ on $z=0$, $R\in[0.92,1.06]$.**
   - At $\delta=0.05$, $T$ increases monotonically. This is the submersion regime X141 described.
   - At $\delta=0.3$, $T$ has a strict interior local minimum at $(R,z)\approx(0.9700,0)$, $T=6.96698$.
   - The finite-difference Hessian at the minimum has eigenvalues 3.5 ($z$) and 200 ($R$). The sampled gradient,
     $6.6\times10^{-4}$, is at the level of the $h=10^{-3}$ difference error.
   - $RB_\varphi\ge0.53$ on lines through a circle of radius 0.02 about the minimum.
   - So the level circles of $T$ about the minimum give an analytic nested filling with an axis. On every leaf of
     that filling, the necessary condition of (A) for $T$ holds.
3. **Evenness.** $F(t)=F(-t)$ in potential time to $8\times10^{-12}$ relative.

**What it shows.**
- The obvious closed-line vacuum class can satisfy the period condition far from $c\nabla\phi$, so the period does not
  exclude it.
- Parity (B) does exclude it, at every amplitude.
- A transverse vacuum example therefore needs finite return without a reversing reflection, or global integrability
  with infinite return.
- The test does not probe either of those. I know of no quick numerical test that would decide them.

**Not run.** A first-order rank test of "finite return near a generic reflection base". It is not decisive. Around
bases with $n$-fold symmetry the first variation of $P$ vanishes for all modes $\not\equiv0 \bmod n$; this follows
from $2\pi/n$-periodicity of the lines. Around generic bases the answer is expected to be "only rigid motions", but a
finite basis cannot certify that. The second-order analysis at $n$-fold bases is research, so I left it to the lane as
an opening.

## Likely failure point

**Finite return without a reflection.**
- In vacuum no free function guarantees closure.
- Near generic reflection bases, closure is plausibly rigid to first order.
- Holomorphic closure (López, harmonic morphisms) belongs to X169.
- A nonexistence proof would need either a rigidity theorem for finite-return vacuum fields or a contradiction from
  the common level circle of all averages $A_g$ together with harmonicity. Neither has a known starting lemma.

**Infinite return.**
- This needs a globally integrable vacuum field with a prescribed QS leaf.
- The only sheared integrable nonsymmetric vacuum families known have finitely many parameters
  (`refs/vacuum_nested_surfaces.tex`).
- The first local compatibility condition (07660800) is empty in vacuum, so there is no cheap local obstruction to aim
  at either.

**Expected outcome.** A full answer in 4 h is unlikely. A complete treatment of the finite-return case, or a sharp
reduction with one new exclusion, is realistic.

## Recommendation

**Launch.** It serves the R24 aim directly: one QS surface in an analytic (here automatically analytic) filling.

- **Changes against the problem as given.**
  - The brief splits the question by finite and infinite return. It puts the finite-return case first, because that
    case contains X140's $\mathcal T\equiv0$ exception. Settling it would close the third part of 3c2a0e8c and
    confine the other two parts to infinite return.
  - It removes the reflection class up front with (B).
  - It leaves the harmonic-morphism single chart to X169. It keeps $M=0$ (7903ea55) and the resonant case separate.
- **The angle the user asked for.** The new perspective is integrability as the object of study: a global quotient
  disk, or an integrable system. Earlier work used local jets and waveforms at orbits.
- **If the lane succeeds by proving nonexistence for finite return.** A counterexample can then live only in an
  infinite-return integrable vacuum field. That is a different and better-delimited place than X140's exceptional set.

## Outside this task

**A note for the graph.** The remark in `swarm/X141/result.md` ("transverse QS requires leaving this small closed-line
class because the magnetic time period is a submersion on the disk") is correct near $c\nabla\phi$ only. Far from
$c\nabla\phi$, in the same reflection class, the period has interior minima (first test). Parity (B) is what excludes
transverse QS there. Fact 99f4cd15 carries no such claim, so nothing in the graph is wrong; the remark should not be
reused as a general obstruction.
