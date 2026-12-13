# X168 · Local rotation at a zero-Hessian core with a fixed low derivative count

## The problem

Work in the angular filling of the [R22 theorem](../../rounds/R22/RESULTS.md), with the finite-regularity
conventions of [X165's review, Scope](../X165/REVIEW.md#scope-and-evidence): $B$ and the regular label
$s$ are in $C^r$, $F=|B|^2$, $K$ is the canonical primitive generator, $A=B\cdot K$, $d\Psi=(B\times K)^\flat$.
Use the following reductions. For each jet you need, include the regularity cost of deriving it.

* the core $\Gamma$ is a circle ($r=64$ in every rank, [singular §1](../X165/singular.md#1-circles-at-singular-ranks));
* $K$ agrees with the unit rotation $R$ about $\Gamma$'s symmetry axis to finite order subject to the available derivatives on
  $\Gamma$ ([X154 circle](../X154/circle.md), finite version in [singular §2](../X165/singular.md#2-the-zero-hessian-proof-to-use));
* the transverse Hessian of $\Psi$ vanishes on $\Gamma$. Everything beyond is allowed: a nonzero quartic, any later
  first term, or $\Psi-\Psi_0$ flat;
* no open zero-speed shell accumulates at the core (otherwise [rotation §3](../X165/rotation.md#3-regular-continuation-for-ane0) already applies).

**Prove $K=R$ on a neighbourhood of $\Gamma$ with an explicit, solution-independent derivative count $r$**, by an
argument whose mechanism can be stated in a few lines. The target is actual local rotation, not circularity.
Splitting at the first nonzero term of $\Psi$ does not give a uniform count ([singular §2](../X165/singular.md#2-the-zero-hessian-proof-to-use)).

## What is known

* **The present proof and its cost.** [X154 flat](../X154/flat.md) with [zero_hessian](../X154/zero_hessian.md)
  (ACCEPTED, [audit](../X154/review/flat_audit.md)). Its finite reading is [singular §§3–5](../X165/singular.md#3-finite-inputs-for-the-fitted-orbit-estimate-39),
  ACCEPTED in [X165 review §8](../X165/REVIEW.md#8-why-the-all-rank-result-really-has-a-uniform-finite-order)
  with no numerical bound. The cost sits in the frequency step. A transverse band of width $l=500$ at degree
  $m=10\,000$ ([flat_dispersion (60)–(63)](../X154/flat_dispersion.md)) separates three polynomial types. It yields
  $(in\lambda^2-A_*\lambda-B_*P)V_m=\mathcal R(\mathcal Y_{m-l})$ with $A_*\to1/2$, $B_*\to-1/4$.
  [Flat_modes (64)–(71)](../X154/flat_modes.md) then pays polynomial losses up to $s^{-270}$. In turn this asks
  the fitted-orbit estimate [(39)](../X154/flat_orbit.md) for errors down to $s^{600}$. Power $a$ costs about
  $2a$ induction levels ([X165 review §8](../X165/REVIEW.md#8-why-the-all-rank-result-really-has-a-uniform-finite-order)).
  The steps around it are low order. The support selection ([flat_record](../X154/flat_record.md),
  [zero_hessian §2](../X154/zero_hessian.md#2-selection-of-critical-points)) uses two derivatives. The final
  contradiction [(73)–(78)](../X154/flat.md#transverse-derivative-facts) differentiates $\lambda$, $P$ and the
  averaged current $J$ twice, at points with $g=K\cdot N=0$, $d=o(s)$ and $|\nabla J|/s\to\infty$.
  The precision used there is $o(s^{12})$ by design.
* **Low-order identities.** These include [continuation (2)–(7)](../X154/continuation.md#1-the-two-variations)
  for $U=aK-R$ and $V=[R,B]$, the three differentiated pressure identities ending in $4c\cdot\nabla(Su)=O_2$, and
  $\mathcal L_K B^\flat=-n\,d\Psi$ with the flat scalar defect $n$ ([X154 review §1](../X154/REVIEW.md#1-angular-input-and-the-first-possible-departure)).
  [Magnetic-time analyticity](../X165/magnetic_time.md) also holds, with a uniform radius along field lines.
  Equations (49)–(71) are derived without the strain equation $(\mathcal L_Kg)(B,\cdot)=-n\,d\Psi$. It enters
  only (39) and the bounded-frequency kernel ([zero_hessian §4](../X154/zero_hessian.md#4-bounded-fourier-frequencies-in-69)).
* **Brief first test** (CLAIM, exact sympy checks, [strain_test](brief/strain_test.txt), [vertical_test](brief/vertical_test.txt)):
  1. For any smooth $B,W$: $[B,W]=S(B,\cdot)^\sharp-\nabla(B\cdot W)-(\operatorname{curl}B)\times W$ with $S=\mathcal L_Wg$.
     With $W=K-R$ this gives $V=[R,B]=-\nabla\theta+W\times J-n\nabla\Psi$, $\theta=B\cdot W$, and
     $D\theta=W\cdot\nabla H$ ($H=p+F/2$).
  2. Take the toroidal model $B_0=(A/\rho)e_\phi$ and azimuthal mode $n$. An explicit two-derivative
     combination of $S(B_0,\cdot)=0$ and $\operatorname{div}W=0$ equals $-2n^2(1-n^2)W_\rho/\rho^3$. So $|n|\ge2$
     forces $W=0$. The kernel is rigid motions at $|n|=1$ and $c\rho e_\phi+f(\rho)e_z$ at $n=0$.
     The bounded-frequency step is therefore a two-derivative fact.
  3. Near-toroidal **vacuum** models, where the linearized local departure system is exactly
     $S_W(B_0,\cdot)=0$, $\operatorname{div}W=0$, with modes $e^{i(n\phi+kz)}$:
     * Radial poloidal part $\varepsilon e_\rho/\rho$, $k\ne0$. The three-step compatibility determinant has
       imaginary part $-4\varepsilon nk^2(1-\varepsilon^4)\rho^2\neq0$, so it has no real zero.
     * At $k=0$, $\rho^{-in/\varepsilon}e^{in\phi}e_z$ is an exact local solution for **every** $n$. These are
       field-aligned vertical streams.
     * Vertical poloidal part $\varepsilon\gamma e_z$, the $g=0$ geometry of X154's selected points. The relation
       $k^2\rho^2+(2m-n)^2-m^4=0$, $m=n+\varepsilon\gamma k\rho^2$, has real roots, so there are turning points.
       For imaginary $k=i\kappa$ it stays away from zero unless $\varepsilon\gamma n$ is of order one. The first
       root is at $\varepsilon\gamma\rho=(4n^2-3)^{-1/2}$.

  Heuristic reading. Low frequencies are cheap. The expensive regime is $|n|\gtrsim1/s$, where X154's relation
  lives. There the pointwise strength of these low-order identities depends on the local poloidal geometry, and
  it is weakest at flat points, where typically $d\ll s$.
* **The same difficulty elsewhere.** [M181's infinite-order isodynamic join](../M181/REVIEW.md#verdicts) needs
  separate estimates, now under review in M186. The regular $A=0$ joins use $r=520$ ([rotation §4](../X165/rotation.md#4-the-a0-join-using-only-bounded-radial-order)),
  which enters the present global proof.

## What is wanted

A written proof (CLAIM) of local rotation at every zero-Hessian circular core, with explicit $r$, that replaces
(60)–(71). Ideally it also reduces the power asked of (39), and it says why flat departures cannot exist.
Compare with $r=6$ for definite local rotation ([M184](../M184/REVIEW.md)) and $r=64$ for the circle.
Check M184's correction to the auxiliary kernel before reuse. A conceptual simplification alone is worthwhile.
The existing proof uses steps above order 10,000. No such lower bound on the required regularity is known.

The decisive question to settle early is whether the high-frequency regime admits a **pointwise** fixed-order
rigidity once the strain equation is combined with the current-carrying identities at the $g=0$ geometry. The
alternative is that it has genuine quasimodes, so that any argument must use spatial variation (as X154 does) or
global winding and closure. Either answer is a result. Partial outcomes count if they are explicit:
* a low-degree derivation of the frequency relation, with re-budgeted powers and a stated $r$;
* an explicit quasimode of all the low-order identities in a frozen model, with what it implies for the least
  order of jet-based methods.

**If it works,** the [finite theorem](../X165/REVIEW.md#relation-to-the-graph) (item 8) gets an explicit order
and a conceptual core step. The tool may also serve M181's infinite-order join. A counterexample could then live
only below $C^r$ or outside the hypotheses: interior shells (3899a3d5), skipped isodynamic tori (19da6db2), weak
QS, or singular off-axis foliations. For smooth fields nothing changes, so this is simplification in line with
the round's aim, not progress on the existence question.

**If it fails,** we learn what forces the large order (for example turning-point quasimodes). That also tells the
$C^1$ question where non-smooth counterexamples would have to live.

## Angle

None is fixed beyond the user's request: a conceptual, fixed low-order argument or estimate, aimed at actual
rotation. The facts above are inputs, not a route.

## Setup

Repository lane, Astra persistent, cores 8–11, 2 GB, up to 5 hours. The orchestrator adds the start time.
Cluster available by request. Use `swarm/sw run X168` for local scripts as described in rules/LANE.md.

## Reading

[singular §§2–4](../X165/singular.md#2-the-zero-hessian-proof-to-use) ·
[X165 review §8 and next step 3](../X165/REVIEW.md#8-why-the-all-rank-result-really-has-a-uniform-finite-order) ·
[X154 flat](../X154/flat.md), [flat_orbit](../X154/flat_orbit.md), [flat_frame](../X154/flat_frame.md),
[flat_dispersion](../X154/flat_dispersion.md), [flat_modes](../X154/flat_modes.md), [zero_hessian](../X154/zero_hessian.md) ·
[continuation §§1–2](../X154/continuation.md#1-the-two-variations) ·
[the brief's scripts](brief/) · `rules/COMMON.md`, `rules/LANE.md`.

Started 2026-12-13 16:07 workstation time. Finish by 2026-12-13 21:07.
