STATUS 07:08 | now: complete, result.md | since last: 10 cubic and 24 bounded checks replayed, fast and repaired pole rederived, CLAIM | next: independent review via theorem.md and bounded.md

## Work plan and conventions

Workstation limit 09:15 EST on Dec 13, 2026. Local scripts via
`PYTHONDONTWRITEBYTECODE=1 SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X158 ...`.
Read the original assignment in [BRIEF.md](BRIEF.md). No initial inbox.
Before reading LANE I used read-only git branch/status in the initial directory check. All lane updates use `swarm/sw sync`.

Use the unchanged polar vector field of [X153](../X153/theorem.md), with
the particular reduced residual N equal to a real finite nonconstant
Laurent oscillator by the [pilot](BRIEF_NOTES.md). The first attempt
is to replace the vanished scaled N row on [the isotropic section](../X153/boundary.md)
by its transported derivative. Test the mixed sectors including order
five, then track the secondary equilibria. Seek a proof applying also
to both cubic harmonics together. The algebraic subsystem and the
physical conclusion will be separated, identifying precisely which
pieces of X152 are needed.

## 04:20 milestone

The transcendental case appears closed for **any** real finite Fourier
$N=C_{43}$ at fixed frequencies on one lattice, using $Q_2,C_{32},Q_3$.
On the normalized isotropic section of X153 use
$(\delta+7a-5bt)\mathcal N=0$ from differentiating before specialization.
The old mixed certificate cannot be used at order five. The new
[main](check_mixed.txt) and [secondary](secondary.txt) tests both pass
exactly, through 11 on the main section, 5 and 8 on the other two. At
$X=0,Y=1$ the old cube fails ideal membership, the fourth power works.
The two-prime [pilot](pilot.txt) only suggested the powers for the
rational matrix construction. At the fast fixed point the old $N_7=0$
is lost. But $M_8=0$ makes $H$ rational in $R$ with slope $3Sn$ at
infinity, and at most one finite simple pole. Thus $N_7$ has a double
pole at infinity with at most one additional simple pole. If $R$
transcendental, the nilpotent derivation must vanish as it kills the
nonconstant $N_7$. All jets are then in $\mathbb C(R)$, hence so is
the leading Fourier clock by differentiating. Its two extremes force
balanced pole degrees, impossible. See forthcoming algebraicity.md.
For the algebraic case X152 J suffices (plus D for constants), but
there may be a shorter verification using X151 and only specializing
new logarithmic endpoints. No cluster needed.

## 04:29 milestone

Read [ORCH inbox](INBOX.md). Agreed focus on full simultaneous case,
independent proof and a precise recommendation for earlier activation.
[Theorem A](algebraicity.md) gives the moving algebraicity claim by
a method discovered independently before learning of X152's parallel
result. The [extra series audit](audit.txt) and a rerun of
`brief/transport.py --compare` (byte-for-byte transcript) pass.
[Theorem T](theorem.md) has a complete route conditional on X152 J,
with constant curvature treated by X85. Building the separate algebraic
proof. In X151 notation on a logarithmic pole, set
$A'=A+2n^3 k^4 Q-n^2 k^2(16C/5+77TQ/10)$. Its top weight drops to
four and $A'_4+3J N_4=0$ modulo the leading three lower rows.
Hence $DN=n A$ forces $r=-3/4$ in the only case where a new
leading oscillator changes the local classification. See final
[check](logarithmic.txt). Next check first correction, partner tests,
and conic pivots retaining the true cubic shape at level six.

## 04:43 milestone

Read [ORCH update](INBOX.md) about X159's denominator-two assignment.
[Theorem T](theorem.md) now has a full proof at both denominators,
with both phases of both cubic pairs simultaneously and arbitrary
quartic transport, as a CLAIM. No X152 theorem is required. X152
introduced the distinction between ordinary and logarithmic places
in this context and the regular normal frame there. I use these
ideas with fresh calculations and X151's accepted local balances.
See [Lemma L](places.md) and [Lemma C](conics.md). In particular
$A'_4+3JN_4=0$ forces $r=-3/4$ at a changed leading weight. At
the next order $A'_1+3JN_1=93n^3/320$ contradicts the oscillator
if spin diverges. The $r=-1$ relation $N_1=12Jnt C_1/5$ uses
zero shear. The two explicit conics are eliminated by direct
forced Cartesian rows, keeping $c_{03}$ and recomputing the
shape. Index three fails at P5, index one at P6.

**Additional finding.** [Proposition S](sharpness.md) classifies
the active P5 survivor. There is exactly one real moving point up
to phase, reflection and gauges, with $A$ near 2.051469, $n=2W$,
$W$ near 0.2231275, $p_\psi(0)$ near 0.179457, cubic index one.
This explains the necessity of P6 locally. All 70 P5 coefficients
were checked and the unique root is isolated by Sturm. An Arb
Taylor enclosure gives scaled separation in $(0.0855,0.0856)$
between the two extrema normals, excluding **every** closing multiple.
The scripts [logarithmic](logarithmic.txt), [conic](conic_cert.txt),
[survivor](survivor.txt) and [closure](closure.txt) all pass.
Superseded exploratory scripts and logs were removed. No runs or
cluster requests pending. Next audit the proof, strengthen checks
for the new P5 point and recommend a precise direction for the
earlier transports.

## 05:13 milestone

Read [inbox](INBOX.md) with X152's [accepted review](../X152/REVIEW.md).
Avoid counting the cubic P6 overlap twice. The separate new
[Q5 replay](curl_check.txt) verified all 27 shape components at
the two conic ratios and every raw Laurent row. The
[direct P5 substitution](point_check.txt) verifies the 70 zeros
and two units in a 56-dimensional quotient algebra.

[W+](quadratic.md) now covers **both** components suggested by
the X152 referee for the regular signed chart at $P_*$ in dimension
three, with both cubic harmonics allowed. It is additional work
and not required by T. The common clock gives $Y S^2=0$ on the
section from a polynomial identity, so only the $Y=0$ slot tests
are new. The [short bases](both_core.txt) suffice. The
[optional sector](both.txt) without the identity finished inside
the 15-minute cap and also gives $U_4^2,S_5^2$ in its ideal.
The [normal test](vertical.txt) uses a determinant norm and
derivative gcd to kill the generic angular projections, then
two orders of divisibility to kill the $Y=0$ conic. The same
rank test alone fails at $t=1$. [projection.md](projection.md)
uses X159's chart idea there. The [quartic alone](positive_r.txt)
forces the fast point at the forbidden tilt. The
[second-order normal check](second.txt) implements X159's pilot in
the corrected graph coordinates. [H1](tilt.md) is now excluded
on the large-tilt chart even with nonzero quadratic, by a single
extra column and the [projected rational quadratics](tilt.txt).
No claim that the chart at $P_*$ is always attained. X159 has
an independent strategy for bounded and unbounded tilt and X160
works on first activation. No local runs or cluster jobs pending.

## 05:44 milestone

Read [inbox](INBOX.md). Independently of X160's proposed scale
matching I found a signed-section route to the first pair, all
three alternatives of X152 U. Draft [I](early.md) and records
[polar](first.txt), [N](first_n.txt), [fast](first_fast.txt),
[point series](first_cert.txt), [graphs](first_graph.txt),
[changes](first_chart.txt), [finite angle](first_d.txt),
[infinite angle](first_infinity.txt) pass exact checks. The
critical alternative goes directly to $E_*$ with $F=48$ and no
positive spectrum. At $P$ put $X$ finite generic, keep $F,U$
and replace the scaled quintic by its derivative when $Y=0$.
One unneeded lexicographic Sympy run at $V=0$ hit 900 seconds
without an answer. Small rational Singular membership tests replace
it. The top weights in the two other P5 rows were inspected but
are not used. Superseded scripts and logs removed.

The surviving series lie on two explicit graphs or the isolated
curve to $B_2$. The exceptional angular family at $Y=0$ has
$b=2t+\kappa\sqrt{t^2-1}$. At $b=0$ use the reciprocal of the
growing $rY a_+$ and retain $\ell rY a_+$ and the ratio of the
quadratic to the first. If $t_0=0$, the last possible positive
curve in the reciprocal chart has $Y$ moving and $t=b=s=a=0$.
Use the valuation along it at generic $X,Y$. Writing
$\rho=\operatorname{ord}_h r$, the order $3\rho-1$ in the
$a$ equation if $\rho<1/2$, or the first order of either
reciprocal or ratio otherwise, demands an algebraic solution of
an Euler equation with a forbidden residue.

If $\kappa^2=4$ instead use $\zeta=1/t$, $q=bt,l=st$,
$Z=t^2 Y,A=at,\Phi=\zeta^3F$, $e=\ell/\zeta^5,r_*=r/\zeta^2$.
This point has $q=1,l=-2,\Phi=8$. At orders 6 and 8 the
projected quartic forces $D=\zeta^2U=B=\ell rY a_+/\zeta^2=A=0$.
Then $l+2q+Z=0$ and $\Phi(q+Z/4)=8$. Where $\Phi$ blows up
apply the reciprocal chart as well. One reaches $q=-1,Z=4$
directly or via $q=Z=0$. The only outgoing series at the former
is $(Y+4)(1-\zeta^2)=4,\ b=-tY/4$ on the angular graph. This
reaches the fast point at generic tilt, impossible. Writing out
the details next. No pending processes or cluster requests.

## 05:58 milestone

Read [inbox](INBOX.md). [Proposition I](early.md) fully written,
including [finite](first_reciprocal.md) and [infinite](first_horizon.md)
angle proofs. These need X152 S, T, U and do not use X160's results.
The same method excludes the bounded-tilt case on surfaces unless
$s_0=-In$ by [first_surface.md](first_surface.md). X159's
combination applied with both first and second terms forces
$E=89/36$ and the incompatible $C_4$ condition. This check is
[exact](first_clock.txt). Grades CLAIM, no external review.

The remaining direction most closely related to I is $s_0=-In$.
Then $X/n+I$ vanishes as $k\to\infty$, so retain $F=j(X/n+I)C_+$
and $B=\ell C_+$ together, and similarly $U,V$ for the quadratic.
[shift_rate.py](shift_rate.py) inspects the faces of X152 U at
zero shift. A separate exploratory [generic clock](fiber.py)
calculation looks at $k\to\infty$ with bounded $D\log k$. The
latter may help with divergent tilt above a clock endpoint since
the first pair is bounded over generic clock. Neither test
is a proof in the exceptional cases. No pending processes.

## 06:42 milestone

Read [inbox](INBOX.md), including 05:59 and 06:34. The cubic
result has its own [review and replay index](theorem.md#review-guide).
X160's dimension-three result is now accepted. I leave
unbounded tilt to X161.

**CLAIM, bounded tilt exhausted.** The new [Proposition Z](zero_shift.md)
handles the exceptional shifted residue in dimension two. Pair
it with [first_surface.md](first_surface.md) for all bounded
tilts. The new proof uses [X160's matching lemma](../X160/continuation.md)
for one singular scale and X152 S and U. It does not rely on an
exclusion theorem from X159. X159's choice of two projections
and its membership target were helpful. The main new steps are
as follows.

* [zero_chart.md](zero_chart.md) retains $F,B,U,V$ and derives
  the actual projected field and $R,N$ for both growing sign
  choices, with the profile factor
  $\Gamma=b_{02}-b_{20}+I b_{11}+13/4$. At $B=0$ repeat the
  membership test with $H$ alone if $V=0$. If $V$ is active
  the common clock actually gives $N=0$. The two exact
  [rational products](shift_v.txt) verify the weight-15 target
  with the stronger row. The reciprocal charts of I are
  [adapted](zero_reciprocal.md) at $\Lambda=0$.
* For $B\ne0$ a divisorial valuation gives an algebraic Euler
  parameter from the leading coefficient of $h$ in powers of
  $\ell$. [zero_angle.md](zero_angle.md) excludes a moving angle
  by the infinite places of this curve. This avoids the large
  elimination with three extra slots and a moving profile.
  [zero_stationary.md](zero_stationary.md) handles a fixed
  angle by recovering a second copy of U.
* [zero_scale.md](zero_scale.md) treats both the singular
  cancellation $p\sim a_+/(2K)$ at the initial clock pole and
  the one remaining stationary-angle curve $B=2Y$.
  With $u=2K h/A_+,\ P=up,\ Q=(p-jT)/(Ku),\ V_0=Ku^2$,
  match to $K=h^{-2/3}R$ unless the quadratic or index-three
  cubic intervenes at $h^{-1/2}$ and is contradicted. At
  $2/3$ the [linearized calculation](shift_linear.txt) has a
  factor $E(E-2)(8(E+2)+V_0)$ on the first correction of $Q$.
  It cannot have a nonzero algebraic solution. Two remaining
  rows force incompatible velocity corrections.

Superseded attempts had a symbolic matrix hit 900 seconds after
a name collision, and two Singular tests hit 35 and 60 seconds.
The fixed section generator now clears the old variables and
verifies agreement with both earlier formulas. The unsuccessful
bases are replaced by Euler comparisons and a rational product
check. No pending computations or cluster requests. All linked
tests have completed. Continuing a full audit and arranging exact
replay.

## 06:49 · Hold Z for one pole

The audit found a wrong limit of $st$ for a pole of $t$ in case
4 of [zero_angle.md](zero_angle.md). The correct value at $M=-2$
is $-15$, because $E\log t\to3$. The two rows have the common
root $\Gamma=1/4$. I am treating this possibility separately.
This affects only Z. Meanwhile [the second exporter](shift_audit.py)
confirms both projected equations and all 68 first-correction
coefficients, [transcript](shift_audit.txt).

## 06:51 · Repair for review

At $M=-2,Y=-8,\Gamma=1/4$, use $(a,bt,Y,-F/(Bt),t^{-2},st)$
and multiply the $st$ equation by $t^{-2}$. The first variation
has **no** exponent, by [two rational minors](shift_pole.txt).
See [the written repair](zero_angle.md#a-pole-of-degree-three).
The $st$ limits in the earlier scripts have been corrected and
replayed. Z is again a complete CLAIM for independent review.
Keep the exceptional case open in any use until that review.

## 06:54 · Joint proof for review

Use **[bounded.md](bounded.md)** first for the surface result.
It points to a single projected proof of both shifts, bypassing
the dimension-three logarithmic comparison and the original
reciprocal substitution at ordinary shift. All the first-pair
results remain CLAIM pending independent review.
[X159 accepted](../X159/REVIEW.md) for the quadratic-first case.
X161 and X163 have the other first-pair routes, no new blocker
reported by X161 as of 06:52. Leaving those routes to them as
instructed. No pending cluster requests.

## 07:08 · Complete

Read [inbox](INBOX.md) through 07:00. See [result.md](result.md)
for scope, failures, dependencies and next steps. The main
review guides are [T](theorem.md#review-guide) and
[bounded tilt](bounded.md). [X161](../X161/theorem.md)
now has a separate CLAIM for all first-pair surfaces by the
curvature projection. My bounded-tilt proof does not use it.

The [direct Taylor calculation](fast_audit.txt) starts with
X160's complex exporter and reduced-row certificates. It
constructs the polynomials before eliminating the Taylor data.
It confirms the two ordinary order-two identities, profile
comparisons, disappearance of both free slots, and the incompatible
conditions on $E$. A second [angular check](angle_audit.txt)
verifies the nine rest points, the large-$Y$ identity and
coefficient limits, and the repaired pole using evaluations at
rational arguments. In the cubic problem the certified spatial
separation implies a displacement exceeding $0.766\,m$ after
$m$ periods.

The [replay](replay.sh) completed both lists from the repository
root. During replay two Singular metadata lines initially differed
in time and peak memory only. The [comparison](replay.py) now
removes those fields and matrix times, preserving the Singular
input hashes. All [ten cubic](replay_cubic.txt) and
[24 bounded](replay_bounded.txt) transcripts agree. Checked
local links and file sizes. No jobs running and no pending
cluster requests. All my proof claims await independent review.
