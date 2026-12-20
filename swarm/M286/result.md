# M286 result: independent check of M280's shortcut for J2 (shear)

**Verdict.** M280's proof of J2 ([B4.5_shear.md](../M280/proofs/B4.5_shear.md)) is **sound**. It uses no
Cauchy–Kovalevskaya step and no model shell. I re-derived it by hand from the equations on.
* **No mathematical gap.**
* **One Lean-level gap, now closed:** the transfer silently identifies two parametrizations of the
  meridian. My Lemma FV replaces that identification.
* **Several simplifications** make the proof Lean-ready without one-sided calculus or improper
  integrals.

The Lean-ready version, lemma by lemma, is [J2_leanready.md](J2_leanready.md). A J2 proof lane can
start from it.

Evidence level: hand derivation, internally checked. **My check script [j2_check.py](j2_check.py) is
written and desk-checked but was not run.** `swarm/sw run M286 swarm/M286/j2_check.py` was denied
twice by the session's permission mode. I did not retry, following LANE.md. Please run it, about a
minute on two cores. Its part B is a test no earlier lane has run:
* the Grad–Shafranov 3-jet of ψ on the family meridian, in normal coordinates;
* whether $X^2$-flux jets are constant exactly when $a_1$ satisfies (B′);
* whether $X\kappa$ is constant and equal to $K_1$ of (B).

This tests Steps A–B without the first integral κ. Its part C computes the return angle directly on the
level curves, by finite differences, without the transport formula $X\,dl=-\ell k\,dl$. It compares the
result with (C$_\Phi$) at $\Phi_0\ne1$, $\Phi_1\ne0$.

## One entry per item of the brief

| Item | Verdict | Where |
|---|---|---|
| Steps A–B: the three profile equations by pointwise algebra on $S_0$ | **sound as it stands.** Expanded: the commutator by $[X,B]\Psi=0$ (M280's explicit $[X,bT]=(X\log b+\ell k)bT$ is Lean's `Meridian.bracket_XT`); "constant on $S_0$" in the chart $X_{t_0}$; zero 1-jet of Ξ via $D\mathcal X$ bijective. The (B) coefficients agree with M280's in sign; unit (B) is $(-2,1,-1)\times$ M181's ODEs | J2_leanready §§2–3 |
| `HasFluxStrengthJet` gives the zero 2-jet Step A uses (brief's question 3) | **yes**, lemma L0. The $t$-jets $\varphi_j$ convert to a flux polynomial with $\Phi_2=(\varphi_2-\Phi_1\tau'')/\tau'^2$ (a $\tau''$ term, harmless since only $P_1$ enters), and $r=F-\Phi(\Psi)$ has $r=Dr=D^2r=0$ on $S_0$ | §1 |
| Smoothness of κ and Θ up to $S_0$; one-sided derivatives (brief's question 1) | **settled**, Lemma Cl: Ψ, F, r, κ and the reference are smooth on two-sided sets, and identities on the open known side pass to $S_0$ with all derivatives. No one-sided calculus is needed. Θ is defined by the two-sided chart (C.0) | §0.4, §4 C.0 |
| Step C and C$_\Phi$: $\Theta'(0)=A'(0)I_1+A_0(a_0P_0-2K_0)I_2$ (unit) | **sound as it stands.** (F1)–(F3), the transport $X\,dl=-\ell k\,dl$ and the algebra re-derived. Remark: (N) follows from the 1-jet on $S_0$ alone | §4 |
| Signs and orientation: J1's (N), Step C's transport, the marking (brief's question 2) | **consistent.** One $k=\langle\nabla_TT,N_\perp\rangle$ with $N_\perp=\nabla\Psi/G$ in (N), in the transport ($\nabla_TN_\perp=-kT$) and in Lean's `Meridian` ($T=E\times N$ is the direction of $B_{\rm pol}$, $b>0$). The marking enters only through $\varsigma=\operatorname{sign}\tau_0$ | §0.3, §7.3 |
| Step C′: reduction to unit strength by algebra | **sound as it stands.** Also stated as an orientation lemma on 7-tuples ($P_0\mapsto-P_0$ and $A_0\mapsto-A_0$ flip (C)) | §5 |
| Lemma T | **sound as it stands.** For Lean, restated in the variable $t$ with an **explicit boundary term**. $2\rho(\xi-\xi_0)(x-a_0)$ is a quadratic in $x$ vanishing at $x_\pm$, so it is $\kappa_\eta(x-x_-)(x-x_+)$ with a constant $\kappa_\eta$. The boundary function is then $Q_g\propto\sin t$, smooth on $[0,\pi]$. No improper integral, no estimate near the roots | §6.4 |
| D4 (i) closure preserved, (ii) (C) = derivative of $\Theta_{\rm fam}$ | **sound as it stands.** Both done in $t$; (i) is $\int_0^\pi\partial_t[\sqrt c/G^2]\,dt=0$ | §6.5 |
| D0, D1, D3, D5 (accepted shell algebra) | **used under the hypotheses they were proved under** (unit strength, $P>0$, simple roots, closure, θ₁ on unit (B)), which C′ and the orientation lemma supply. Re-derived; the shape map by the inverse function theorem on the explicit (V), with $\det D\mathcal V=(-P^6/128)\cdot(\pm\mathrm{Vandermonde})\cdot(-2m^2)\ne0$ | §6.1–6.3, 6.6 |
| The transfer rows → $\Theta'(0^-)$ | **sound mathematics, one Lean-level gap, closed.** M280's Step 4 compares the advance along a Y-line (family parametrization) with Θ of Step C (X-flow parametrization). For $t<t_0$ this needs reparametrization invariance of $\oint\omega\,dl$, which is used silently and is not in Mathlib (150–300 lines). **Repair: Lemma FV** (first variation of $\int\hat\omega(\Gamma)|\partial_\vartheta\Gamma|$ for a family of closed curves on levels of ψ). It gives $\varsigma2\pi q_B'(t_0)=w(t_0)\oint_{S_0}(X\omega-\ell k\omega)\,dl$ directly in the family parametrization, merges Step C with the transfer, and makes the X-flow chart unnecessary for J2 itself | §7.3–7.5 |
| The consequences of B4.5 §2 ($q_B'\ne0$; $\lvert\Theta'\rvert\ge\theta_-$ on $[0,\epsilon_0]$; irrational leaves dense) | **sound.** Checked that S.1, S.2, E1c, O.4/E2a and E2b use J2 only through these (grep of the M280 proofs) | §7.6 |
| Nothing else on B4's route uses the model shell or CK | **confirmed.** CK appears only in B4.4 §1 item 2 and in the referee's order-two "new fact": the realization of a zero-shear order-two join, a side claim off the route. B4.4b/c follow M181 (Propositions A, B: "nothing is assumed about … shear"). They use analyticity in magnetic time (6102a54e), which Lean already has as 31 `MagneticTimeAnalytic` (B4.4 §5 table); that is not CK. E2b's "X155 (22)" is the algebraic $j_u$ identity | — |

## What this says about the structure

* J2 is a statement about the **2-jet of Ψ on one closed meridian** (graded: proved, by the hand
  derivation above together with M280 and its referee). The order-three hypothesis enters exactly once,
  in A.2 ($D^2r=0$), and produces $K_1$ and (B). Everything after is one-variable calculus on
  $[0,\pi]$ plus pointwise algebra.
* The Lean-friendly formulation keeps **all objects two-sided smooth** and evaluates on $S_0$ by
  closure (Lemma Cl). The orbit mean is needed only to apply the `Meridian` lemmas on an open set.
* Lemma T and Lemma FV are the same mechanism. The first transports an integral over the moving cubic;
  the second, an integral over a moving closed curve. Both reduce a derivative to an $S_0$-integral
  plus an exact derivative with zero integral. That is why no model shell is needed.

## What failed, and its scope

* **Running my checks:** the permission mode denied `swarm/sw run` (twice, both times with an
  `SW_TIMEOUT=` prefix; the working directory was `swarm/M286` at the time). A later Write was denied
  while the working directory was `lean-pressure` and allowed after returning to the repository root.
  So the permission rules seem to depend on the command form and the working directory. **Process
  note for the user:** lanes are told to use `SW_TIMEOUT=` (COMMON.md), but that form may not match
  the allowlist.
* Nothing in the mathematics failed.

## Unfinished runs, pending requests

* `swarm/sw run M286 swarm/M286/j2_check.py`, not run. Expected: exit 0 and "ALL OK", about a minute.
  Part A: about 30 exact identities. Part B: the order-2 and order-3 jet tests at
  $(e,m,\Phi_0,\Phi_1)=(0.3,1,1.7,0.6),(0.5,2.5,0.8,-1.3),(0.85,1.2,1,0)$, four $(a_1,p'',a'')$ each.
  Part C: direct Θ′ against (C$_\Phi$) at 1e-18, and against $\lambda_0D\Theta_{\rm fam}\theta_1$ at $a_1^*$.
  **What a failure would mean:** in part A, a mistake in my re-derivation or in the script. In
  B2 (order 3 iff (B′)), either a script bug or a real problem with Steps A–B. The brief's first
  test and M280's identities make the latter unlikely, but B2 is the one test no one has run. In
  part C, a mismatch would point at Step C's signs; the referee's GS check makes this unlikely. The
  script is untested and may need small fixes (sympy forms of derivatives).
* No cluster requests.

## Minor notes

* [B4.4 §1](../M280/proofs/B4.4.md#1-verdict-on-part-3) item 2 writes $\psi_{NN}=\psi_\rho/\rho-xp'-AA'-\kappa G$.
  With J1's $k$ ($\nabla_TT=kN_\perp$, $N_\perp=\nabla\psi/G$) it is $+kG$: in normal coordinates,
  $\Delta_2\psi=\psi_{nn}-k\psi_n$ at $n=0$. The referee's gs_shear.py uses $+kG$. So B4.4's κ is $-k$. This
  is off the route and harmless; state the convention if the text is reused.
* M280's "(the determinant is $a_0P_0/2-K_0\Phi_0$)" in Step B is the determinant of the linear system
  for $(K_1,a_1)$ given $P_1$; it is right.

## Ideas not pursued, next steps

1. **Run j2_check.py** (a minute). If B2 passes, Steps A–B have a second, κ-free confirmation.
2. **J2 Lean lane** from J2_leanready.md in the order of its §9. Library work: Chebyshev's
   covariance inequality (D0, about 30 lines); Lemma FV (about 100 lines, with `dN_T`); the continuous
   lift of the azimuth along a curve (about 50 lines, via $\operatorname{Im}\int h'/h$). With Lemma FV the
   reparametrization lemma is not needed.
3. Lemma T and Lemma FV may shorten other places that argue through the analytic model shell (the
   referee says the same about Lemma T). M181's "Smooth flat perturbations" uses CK by design (it
   builds examples), so it is not a candidate.
