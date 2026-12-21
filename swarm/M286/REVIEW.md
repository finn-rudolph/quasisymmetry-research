# M286 · Referee review (Opus, 20 December 2026)

Lane: independent check of M280's route to the shear input J2 of B4.5, which avoids Cauchy–Kovalevskaya
([B4.5_shear.md](../M280/proofs/B4.5_shear.md)). The lane's files are [result.md](result.md),
[J2_leanready.md](J2_leanready.md), [j2_check.py](j2_check.py), run 1 [j2_check.txt](j2_check.txt) and run 2
[j2_check_2.txt](j2_check_2.txt). I read all of them, plus M280's shear and J1 files, B4.5 §§1–2, B4.1, the M280
REVIEW, and the Lean `Meridian` files (`ZeroJoinMeridian.lean`, `ZeroJoinMeridianCalculus.lean`).

**Verdict for the orchestrator: a J2 proof writer may start from [J2_leanready.md](J2_leanready.md).** I re-derived
every new step by hand, and every new identity I could test numerically holds. Two of the lane's new lemmas, Lemma T
in t-form with its explicit boundary term and Lemma FV, are confirmed by my own script, which is independent of
the lane's ([review/lemmaT_fv_check.py](review/lemmaT_fv_check.py)). I found no mathematical gap. The proof writer
should know four points; see "Important".

## Verdicts

Hypotheses throughout are B4.5 §1: `FrontierSetting`, the known side $\{s<t_0\}$, $w>0$ after the normalizations,
and `HasFluxStrengthJet B X t₀ 2`. J1 (ACCEPTED by M280's referee) is an input.

| # | Result (scope) | Grade | Evidence | What is missing |
|---|---|---|---|---|
| 1 | M280's proof of J2 is sound, with no mathematical gap. It uses no CK and no model shell. Steps A, B, C, C′, D0–D5, Lemma T, D4 and the transfer are all covered. | **ACCEPTED**. This agrees with M280's referee and adds a second, independent derivation. | The lane's hand re-derivation; my line-by-line reading of A.1–A.6, B.2 (coefficients expanded by hand), C.3 (expanded by hand), C′(a)–(c), the orientation map σ, Lemma T steps 1–5, D4(i, ii) and D5; run 2 and my rerun of it; my script | — |
| 2 | **L0.** `HasFluxStrengthJet B X t₀ 2` gives $r=F-\Phi(\Psi)$ with $r=Dr=D^2r=0$ on $S_0$. The constants are $\Phi_1=\varphi_1/w(t_0)$ and $\Phi_2=(\varphi_2-\Phi_1\tau''(t_0))/w(t_0)^2$. | **ACCEPTED** | Checked by hand: chain rule for $\Phi\circ\tau$; mixed partials of $\varrho(t,u)$; the local inverse of B4.1 L1 | — |
| 3 | **Lemma Cl.** If $g=h$ on $W\cap U_-$, then all their derivatives agree on $S_0$. No one-sided calculus is needed. | **ACCEPTED** | `Set.EqOn.of_subset_closure` (exists); $S_0\subseteq\overline{U_-}$ via $\mathcal X(t,u)\to\mathcal X(t_0,u)$ | — |
| 4 | **A.3–A.6.** "Constant on $S_0$" is taken in the chart $X_{t_0}$; the commutator comes from $[X,B]\Psi=0$; $\Xi$ has zero 1-jet because $D\mathcal X$ is bijective. Order three enters only in A.2. | **ACCEPTED** | By hand | Wording in A.4, see Errors 2 |
| 5 | **(B)** for general strength: three coefficients, and **(B′)**. | **ACCEPTED** | By hand, and j2_check Part A (exact). **New and independent of (B):** run 2, B2. A Grad–Shafranov 3-jet on the family meridian meets the order-three condition at $a_1^*$ of (B): spread $\le1.9\cdot10^{-38}$, against $0.36$–$165$ for the two controls off (B′), at 3 shapes in general strength. $p''+\Phi_2/2=P_1$ and $X\kappa=K_1$ of (B) agree to all printed digits, with spreads $\le1.1\cdot10^{-39}$ | — |
| 6 | **C.0–C.4, (C$_\Phi$).** Θ is defined by the two-sided chart; the transport is $\partial_\psi\lvert\partial_m\gamma\rvert=-\ell k\lvert\partial_m\gamma\rvert$; (F1)–(F3) hold; the formula for $\Theta'(0)$ in general strength. The formula uses flux jets of order $\le1$. | **ACCEPTED** | By hand: I expanded C.3 and the factor $[\cdots]/(G^4\sqrt c)$ of C.4. Run 2, C: the direct return angle on the level curves of the GS jet, by the exact coarea weight $H/\psi_n$, equals (C$_\Phi$) in 12 of 12 cases, rel $\le9.2\cdot10^{-23}$, including the sign. M280's `gs_shear.txt` is a separate GS check | C.4 in Lean, see Important 3 |
| 6a | Remark: (N) follows from the 1-jet of Ψ on $S_0$. | accepted (incidental) | By hand: $\nabla_BB\perp B,E$; $e$-component $P_0\Psi_z$; isolated turns | — |
| 7 | **C′** (reduction to unit strength by algebra) and the orientation lemma on 7-tuples. | **ACCEPTED** | By hand ($\tilde c=c/\Phi_0$; integrands equal term by term; $\sigma$ preserves each $q_i$); Part A exact | — |
| 8 | **Shape map 6.1** by the inverse function theorem: $\det D\mathcal V=(-P^6/128)(-2m^2)\cdot(\pm\text{Vandermonde})\ne0$. | **ACCEPTED** | My sympy check: the ratio is exactly 1, and the three roots are exact | — |
| 9 | **Lemma T in t-form.** $\partial_s[gw]=(\mathcal Tg)w-Q_g'$ on $[0,\pi]$, with the explicit $Q_g=-\kappa_\eta\sqrt m\,e\sin t\,g/(P_0\rho(x-a_0)\sqrt{u+v})$ and $\kappa_\eta=m_1/m+e_1/e+P_0$. It needs unit (B) and simple roots, not closure. | **ACCEPTED** | By hand (steps 1, 3, 4, 5 re-derived). My script, Part 1: pointwise to $\le4\cdot10^{-32}$; explicit $Q_g$ equal to $(\xi-\xi_0)gc^{-1/2}$ to $\le4\cdot10^{-31}$; $\mathcal I_g'(0)=\int(\mathcal Tg)w$. Each for three test functions $g$ (including a generic one), at one shape on the closure locus and one off it | — |
| 10 | **D4 (i), (ii)** in $t$. | **ACCEPTED** | By hand; my script: $DI\cdot\theta_1\le8\cdot10^{-32}$ at both shapes; (ii) to 15 digits. Run 2: $\lambda_0D\Theta_{\rm fam}\tilde\theta_1$ equals the direct $\Theta'(0)$ to rel $\le8.6\cdot10^{-24}$ | — |
| 11 | D0–D3 and D5 are used under the hypotheses they were proved under. | **ACCEPTED** | Checked: unit strength, $P_0>0$, $A_0>0$, roots $x_0<0<\tilde a_0<x_-$ (from J1.5), closure $\tilde I=I=0$, $\tilde\theta_1$ on unit (B) (C′(a)). I rechecked $\partial_e\log u\le1/(1+e)$ and the D3.2 substitution | — |
| 12 | **Transfer 7.1–7.3.** $\det(y,y')=(c_1c_2'-c_2c_1')/D^2$; $\det(y,y')=\tau_0^2q_B'$ with $\tau_0\ne0$; $\varsigma\Theta_\Gamma\in2\pi q_B+2\pi\mathbb Z$ on the known side. | **ACCEPTED** | By hand: L4 and L2; $\varphi'=A/(\tau_0F\rho^2)=\varsigma\,\omega\lvert\partial_\vartheta\Gamma\rvert$; injectivity of $\Gamma(t,\cdot)$ on a period in the basis $(\mathbf k',\mathbf k)$ | Continuous azimuth lift in Lean (about 50 lines) |
| 13 | **The Lean-level gap in M280's transfer (7.4).** M280's Step 4 compares the advance along a Y-line with Θ of Step C: two parametrizations of one closed curve. As mathematics it is standard; Lean has no reparametrization lemma for it. | **ACCEPTED** as an observation. It is a formalization cost, not a gap in the mathematics, and the lane says so | Reading of M280 transfer Steps 3–5 | — |
| 14 | **Lemma FV** (first variation of $\int\hat\omega(\Gamma)\lvert\partial_\vartheta\Gamma\rvert$ over closed curves on levels, any parametrization), and **7.5**: $\varsigma2\pi q_B'(t_0)=w(t_0)\oint_{S_0}(X\omega-\ell k\omega)\,dl$. | **ACCEPTED** | By hand: the tangential terms sum to $\operatorname{sign}\sigma\,\partial_\vartheta(\beta\hat\omega)$. My script, Part 2: a generic non-symmetric ψ; Γ on moving levels with $\max\lvert\beta\rvert=0.13$; two weights $\hat\omega$; $k$ computed from Lean's definition $\langle DT\,T,N\rangle$, $T=E\times N$. Rel $\le1.1\cdot10^{-24}$, and the control with $+\ell k$ fails | — |
| 15 | **Consequences of B4.5 §2:** $q_B'\ne0$ near $t_0$, independent of $\mathbf k'$; $\lvert\Theta'\rvert\ge\theta_-$ on $[-\epsilon_0,\epsilon_0]$; irrational leaves dense. | **ACCEPTED** | By hand. Both $S_0$-integrals (parametrizations $\Gamma(t_0,\cdot)$ and $\gamma_0$) reduce to (C$_\Phi$) through C.4 separately | — |
| 16 | **Side check:** nothing else on B4's route uses CK or the model shell. | **ACCEPTED** within the M280 proof files | My grep of `swarm/M280/proofs`, `split.md`, M181 and X186. CK appears in B4.4 §1 item 2 (the order-two realization, a side claim), in M181 `infinite.md` (shell existence) and in the 0eb11dc3 sources (Nishida, flat perturbations). None of these is on B4's proof route | — |
| 17 | Run 2 of j2_check.py: rc 0, ALL OK, 82 OK. | numerical (1e-23 to 1e-40) | I reran it on a copy: byte-identical, 16 s | — |
| 18 | Mathlib names in J2_leanready §8 exist. Gaps: Chebyshev's covariance inequality, the azimuth lift, Lemma FV. Sizes: FV about 100 lines, reparametrization 150–300. | names: **checked** (grep of the Mathlib checkout in `lean-pressure/.lake`); sizes: CLAIM (heuristic) | — | — |
| 19 | Minor: in B4.4 §1 item 2, κ is $-k$ of J1. $M280$'s determinant $a_0P_0/2-K_0\Phi_0$ is for the 2×2 system; the 3×3 one is $\Phi_0(2K_0\Phi_0-a_0P_0)$. | **ACCEPTED** | By hand: $\Delta_2\psi=\psi_{nn}-k\psi_n$ at $n=0$; the determinant expanded | — |

## Errors and overstatements

1. **Stale status.** [result.md](result.md) lines 5, 24, 101, 108 and 137–139, and [J2_leanready.md](J2_leanready.md)
   line 16, say run 2 is pending. Run 2 is in [j2_check_2.txt](j2_check_2.txt): rc 0, 82 OK, ALL OK. These are
   exactly the lane's predicted outcome. The correct statement:
   * B2 holds at full precision. The order-three spread at $a_1^*$ is $\le1.9\cdot10^{-38}$. $P_1$ and $K_1$ agree
     with (B) to all 15 printed digits, with spreads $\le1.1\cdot10^{-39}$.
   * D4(ii)+C′(c) holds to rel $\le8.6\cdot10^{-24}$.
2. **[J2_leanready.md](J2_leanready.md) A.4, lines 121–122.** "$[X,B]=\mu B+\nu R$ with $\mu,\nu$ smooth near
   $S_0$". The functions $\mu,\nu$ (the Gram projection) are smooth near $S_0$, but the identity holds only on
   $\overline{U_-}$. On the unknown side the levels of Ψ are not spanned by $B,R$. Only $U_-$ is used, so the proof
   is unaffected. A Lean statement must put the identity on $U_-$.
3. **[J2_leanready.md](J2_leanready.md) 7.6, line 426.** "By C.1, $\Theta'(0)$ is the same $S_0$-integral as in
   7.5". The integrand is the same, but the parametrization differs: $\gamma_0$ by arclength against
   $\Gamma(t_0,\cdot)$. Each one equals (C$_\Phi$) through its own application of C.4, so no reparametrization
   lemma is needed. The text should say that.
4. **L0 step 4.** `τ_loc` means the $t$-component of B4.1 L1's local inverse, not $\tau=\int w$. Rename it.

None of these changes a verdict.

## Relation to the graph

Nothing contradicts a fact. M280's REVIEW proposes two graph texts: an extension of
[0eb11dc3](../../knowledge/graph/0eb11dc3.md) (shear at finite order $\ge3$, with a CK-free proof), and a new fact
(shear can vanish at order exactly two). Neither is in the graph yet; 0eb11dc3 was last updated on 13 December. M286
is a second, independent derivation of the first. For the merge, add to that proposed text:

> **Evidence (M286, referee M286 REVIEW).** An independent hand re-derivation of the CK-free proof, at Lean-ready
> detail ([swarm/M286/J2_leanready.md](J2_leanready.md)). It adds:
> * L0: the family form `HasFluxStrengthJet B X t₀ 2` gives a flux polynomial $\Phi(\Psi)$ with zero 2-jet
>   remainder on $S_0$;
> * Lemma Cl: one-sided limits become closure;
> * Lemma T in the variable $t$ with an explicit boundary term $\propto\sin t$;
> * Lemma FV: the first variation of the advance over closed curves on levels, in any parametrization. It gives the
>   transfer $\varsigma2\pi q_B'(t_0)=w(t_0)\oint_{S_0}(X\omega-\ell k\omega)\,dl$ directly in the family's
>   parametrization.
>
> Numerical checks, independent of the derivation:
> * a Grad–Shafranov 3-jet on the closed meridian meets the order-three condition exactly when $a_1=a_1^*$ of (B′),
>   with $X\kappa=K_1$ of (B), to $10^{-38}$ ([swarm/M286/j2_check_2.txt](j2_check_2.txt));
> * the direct return angle on the GS level curves equals (C$_\Phi$) in general strength to $10^{-22}$;
> * the referee's checks of Lemma T and Lemma FV, to $10^{-24}$–$10^{-32}$ (`swarm/M286/review/lemmaT_fv_check.txt`,
>   not in git).
>
> Scope unchanged: transverse order $\ge3$ (flux jets of $|B|^2$ of order $\le2$), one-sided rotational field near
> $S_0$.

**Note for [cb833b77](../../knowledge/graph/cb833b77.md), not a new fact.** cb833b77 lists 0eb11dc3 among its uses.
At the flat frontier it was used for shear: infinite-order joining jets agree with the analytic shell. On the
formalization route this use is replaced by the CK-free J2. By the side check (row 16), B4 then needs no analytic shell
and no Nishida/CK input anywhere in the M280 proof files. That is a property of the proof route; the fact text does
not change.

`review/` is not committed (REFEREE.md). If the merge wants the referee's check as cited evidence, it should commit
`review/lemmaT_fv_check.py` and `.txt`.

## Open questions

1. **Do the order-two examples survive without CK?** M280's new fact (zero shear at order exactly two) rests on
   CK. It is not on B4's route, but it is the reason the finite-order case keeps M181. Could a finite-jet
   construction replace the analytic Cauchy problem? It would have to be a field on a one-sided collar that is
   exactly rotational, of order exactly two, with $\Theta'(0)=0$. A flat smooth extension of a jet, as in
   [314b5ac2](../../knowledge/graph/314b5ac2.md), would already do. With one, the order-two obstruction would hold in
   the smooth category without external input.
2. **Can the profile flow give a shorter proof of Claim D?** D4(i) holds at every shape with simple roots, not
   only on the closure locus. By hand it is an exact $t$-derivative with no closure used, and my check at
   $v=0.25\ne v(e)$ gives $DI\cdot\theta_1\le10^{-31}$. So $I$ is an exact first integral of the vector field
   $\theta\mapsto\theta_1(\theta)$ that unit (B) defines (where $a_0P_0\ne2K_0$). The closure locus is invariant
   under its flow, which is the shell family of M181/M186 read as an ODE. On the locus, D5 says that $e$ has no
   stationary point along the flow, and D3 says that $\Theta_{\rm fam}$ is monotone in $e$. Is there a direct proof
   that $\Theta_{\rm fam}$ is strictly monotone along this flow, for example by an identity for
   $\frac{d}{d\psi}\Theta_{\rm fam}$ in the variable $t$? It would replace D0–D3 and D5 in Lean, about a third of
   §6. (A suggestion; I did not try it.)

## What it answers

The brief asked four things.
* Confirm, repair or locate a gap in M280's CK-free J2: **confirmed**, with Lean-ready detail.
* Settle the analytic risks the brief writer named:
  * smoothness up to $S_0$ (Cl, C.0);
  * the sign conventions: one $k$ in (N), in the transport and in Lean's `Meridian` (my FV check used Lean's
    definitions);
  * the form of `HasFluxStrengthJet` (L0).

  **All settled.**
* Name the Mathlib lemmas and the gaps: **done**.
* Check that B4's route has no CK elsewhere: **done**.

The lane found one Lean-level hole in M280's transfer: two parametrizations are identified silently. It closed it
with Lemma FV, which also removes the X-flow chart from J2 itself.

**Premise.** The brief asked what the round needs. The aim of round R25 includes formalizing the X186 extension, and
J2 sits on B4.5's route. Four consumers read it: S.1, S.2, E1c and E2a/E2b. With CK in the accepted route, J2 would
have needed a CK formalization (Nirenberg–Nishida, in effect). That need is now gone. The lane overlaps with M280's
referee, who had accepted J2 before M286 started. The orchestrator redirected it to the open risks, and it worked on
those. Its new contribution is the Lean-ready form and Lemma FV. A second confirmation of the mathematics is a side
benefit.

**What follows, given the results.** J2, and with it S.1, S.2, E1c, E2a and E2b as far as they use shear, can be
formalized in pure one-variable calculus and pointwise algebra on $S_0$, plus J1. Nothing changes about what is
true. B4's open places are as before: B4.4b–c (M181's Propositions A and B at finite order) and the rows R.1–R.6
(M288 is running).

## Tools and techniques

* **Lemma FV.** It is a general first-variation formula for weighted length along a family of closed curves on
  moving levels, in an arbitrary parametrization. The tangential part of the variation is an exact
  $\vartheta$-derivative. It applies wherever an advance or a period is compared between a family's own angles and a
  geometric chart. Rotational-transform derivatives at other joins are one example; the meridian return maps of
  E1c/E2b are another. It belongs in `QS/Lib` beside `Meridian`.
* **The explicit boundary term in Lemma T.** $2\rho(\xi-\xi_0)(x-a_0)$ is a quadratic with roots $x_\pm$, so the
  boundary function is a multiple of $\sin t$. The same degree count works for any transport of an integral over a
  cubic with simple roots. It replaces endpoint estimates by FTC.
* **The engine of j2_check Parts B/C.** It builds a GS $n$-jet in normal coordinates $(n,t)$ about a given closed
  meridian, and computes the return angle through the exact coarea weight $H/\psi_n$ on level curves. It checks any
  claim about axisymmetric jets at a closed level without first integrals, and is independent of the frame algebra.
  It is reusable for M289 (shear at a single surface) and M295 (a closed-form field QS on one torus) wherever the
  surface is axisymmetric.

## Important

1. **Go-ahead.** A J2 Lean proof lane can start from J2_leanready.md in the order of its §9. It matches X317's draft
   statement `QS.IsodynamicJoinShear` (`review/blind/QS/Statements/IsodynamicJoinShear.lean` in the X317 worktree):
   `FrontierSetting`, the known side below, `HasFluxStrengthJet B X t₀ 2`, and the conclusion
   $c_1c_2'-c_2c_1'\ne0$ at $t_0$.
2. **The normalization is not in the statement.** That statement does not assume $w>0$. The proof needs the
   normalization of B4.5 §1(ii): replace $(M,N,\Phi_v,Z,e)$ by $(-M,-N,\Phi_{-v},-Z,-e)$, which leaves $c_i$
   unchanged. It also needs the restriction to a sub-interval with $w>0$. These are short lemmas, but they belong to
   either the J2 lane or B4.1's.
3. **C.4 in Lean.** In C.4 and 7.5 the change of variables to $x$ produces $\int_{x_-}^{x_+}\cdots/\sqrt{c}$, whose
   integrand is singular but integrable at both ends. It is simpler to substitute $x=m(1+e\cos t)$ on each arc
   straight from the curve parameter. Then the integrand is smooth on $[0,\pi]$, no integrability proof is needed,
   and §6 uses the same $t$.
4. **J1 comes first.** J2 depends on J1 (items 1–7, (N)). J1.6 (two turns, two reflected arcs, 600–1,000 lines) and
   J1.3's area formula are the heaviest J1 inputs. The J2 lane should take J1 as a companion statement, not wait
   for its proof.

## Next steps

1. **J2 proof lane** (repository, Lean), from J2_leanready.md §9, with J1 as a companion hypothesis.
2. **A small library lane for `QS/Lib`:**
   * Chebyshev's covariance inequality, about 30 lines;
   * the continuous azimuth lift along a curve off the axis, about 50 lines;
   * Lemma FV, about 100 lines.

   All three are generic. FV also serves C.1 (the case $\beta=0$).
3. **Open question 1 (optional, mathematics):** a smooth, CK-free version of M280's order-two zero-shear example.
   It is worth doing only if the order-two obstruction ever becomes a cited input of a theorem.
4. Lane housekeeping for the orchestrator: add one line to result.md and J2_leanready.md saying run 2 is ALL OK
   (Errors 1).

## Reproduction

| Command | Time | Result |
|---|---|---|
| `swarm/sw run M286 swarm/M286/review/j2_check_copy.py` (a copy of `j2_check.py`) | 16.3 s | rc 0, output byte-identical to [j2_check_2.txt](j2_check_2.txt) (`review/j2_check_rerun.txt`) |
| `swarm/sw run M286 swarm/M286/review/lemmaT_fv_check.py` | 8.5 s | rc 0, ALL OK, 35 OK lines (`review/lemmaT_fv_check.txt`): Lemma T pointwise, $Q_g$, $\mathcal I_g'$, D4(i, ii) at two shapes × three $g$; Lemma FV with two weights and a sign control; the Jacobian of 6.1 exact |

The referee script is independent of the lane's. It builds $\theta_1$ from unit (B) in closed form and the shape
from numerical roots of the cubic, and it differentiates through the roots by finite differences (mpmath, 40
digits). Lemma FV is tested on an arbitrary non-symmetric ψ with Lean's frame definitions, not on the J2 data.
