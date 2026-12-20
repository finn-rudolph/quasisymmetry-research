# M286 result: independent check of M280's shortcut for J2 (shear)

This replaces [result_1.md](result_1.md), which was written before the check script ran. The verdicts are unchanged.
Run 1 of the script ([j2_check.txt](j2_check.txt)) adds numerical evidence. Every one of its failures is a bug in
the script, fixed now. One rerun is pending; the exact command is below.

**Verdict.** M280's proof of J2 ([B4.5_shear.md](../M280/proofs/B4.5_shear.md)) is **sound**. It uses no
Cauchy–Kovalevskaya step and no model shell. I re-derived it by hand from the equations on.
* **No mathematical gap.**
* **One Lean-level gap, now closed:** the transfer silently identifies two parametrizations of the
  meridian. My Lemma FV replaces that identification.
* **Several simplifications** make the proof Lean-ready without one-sided calculus or improper
  integrals.

The Lean-ready version, lemma by lemma, is [J2_leanready.md](J2_leanready.md). A J2 proof lane can start from it.

**Evidence level.**
* The proof is a hand derivation, internally checked.
* Run 1 confirms these numerically:
  * the exact identities of Part A (25 of 25);
  * the Grad–Shafranov 2-jet statement B1 (12 of 12);
  * Step C, as a direct return angle against (C$_\Phi$) in general strength (12 of 12, worst relative difference 9.2e-23).
* Run 1 confirms the order-three test B2 only to about 1e-16. That limit is the precision of $a_1^*$ in run 1, explained below.
* Run 2 (pending) should take B2 and D4(ii) to full precision.

## Run 1: what each FAIL means

[j2_check.txt](j2_check.txt) is from `SW_CORES=16-19 SW_MEM_GB=2 swarm/sw run M286 swarm/M286/j2_check.py`, exit code 3.
It has 55 OK lines and 30 FAIL lines. The count of 31 from grep includes the closing `FAILED: [...]` summary line.
Each of the three shapes $e=0.3,0.5,0.85$ has 10 FAIL lines, falling into two groups.

**None of the 30 failures is real.** All are script bugs, and both bugs are fixed in [j2_check.py](j2_check.py).

| FAIL lines | Count | Cause | Real? |
|---|---|---|---|
| B2 `[a1*]` and `[a1* (other p,a)]`: order 3, $p''+\Phi_2/2=P_1$, $X\kappa=K_1$ | 18 | **Bug 2.** $a_1^*,K_1,P_1$ were good to about 16 digits, and the tolerances assume 40 | no |
| C `D4(ii)+C′(c)` (rel 9.5e-17, 3.4e-17, 2.4e-16; tolerance 1e-18) | 3 | **Bug 2.** $\tilde\theta_1$ is built from the same 16-digit $K_1,P_1,a_1^*$ | no |
| B2 `[a1*+0.25]`: the same three tests | 9 | **Bug 1.** This case is a control off (B′), but it was routed through the "at $a_1^*$" tests | no |

**Bug 1 (control mislabelled).** The branch was chosen by `tag.startswith('a1*')`, and the control tag `'a1*+0.25'` also matches.
The control's data are what a control should give:
* the order-three spread is O(1): 1.84, 0.716 and 26.3;
* $X\kappa$ is not constant (spreads 0.158, 0.154, 1.02).

Off (B′) this is the expected failure of order three, so it confirms Steps A–B rather than contradicting them.
**Fix:** each case now carries an explicit flag `on_B`. The `[a1*+0.25]` control is tested by "off (B′): order-3 condition fails", like the `[a1=0]` control. That test passed in run 1 for `[a1=0]`.

**Bug 2 (precision of $a_1^*$).** `a1star_general` solved the linear system (B) for $(K_1,P_1,a_1)$ with `sp.solve` on sympy Floats.
By default, `sp.solve` recasts Floats as rationals, and only about 16 significant digits survived.
The orchestrator's reading ("double-precision $a_1^*$ against 40-digit tolerances") is correct. The run-1 output shows it quantitatively:
* **The order-three spread is linear in $a_1$.** Its slope is the same at both controls. At $e=0.3$, for example:
  * $7.35/|0-a_1^*|=7.36$;
  * $1.84/0.25=7.36$.

  For the three shapes the slopes are 7.36, 2.87 and 105.
* **The implied errors are at double precision.** Dividing the spreads at $a_1^*$ by these slopes gives $\delta a_1=4.7\cdot10^{-17}$, $7.6\cdot10^{-18}$ and $1.1\cdot10^{-16}$. Relative to $a_1^*$ (0.999, 0.126, 1.57), all three are $\approx 5$–$7\cdot10^{-17}$, the double-precision level.
* **The other two B2 tests fit the same $\delta a_1$.** At $e=0.3$, the slope of $X\kappa$ in $a_1$ from the control is $0.146/0.25=0.58$. Times $\delta a_1$, that predicts about 3e-17, and run 1 shows a spread of 3.0e-17. $P_1$ and $K_1$ agree to all 15 printed digits.
* **The spread depends on $a_1$ only.** At each shape the spreads for `[a1*]` and `[a1* (other p,a)]` are identical (3.49e-16, 2.18e-17, 1.14e-14). The two cases have the same $a_1$ and different $(p'',a'')$. $p''+\Phi_2/2$ is also the same to 15 digits for both $p''$ values, so it does not depend on $p''$, as L0 says.
* **The other tests were at full precision.** The GS residuals are about 1e-40, $|XF-\Phi_1|$ is about 1e-39, and direct against (C$_\Phi$) is ≤ 9e-23. So the loss is in $a_1^*$ alone.

**Fix:** (B) is linear in $(K_1,P_1,a_1)$. The script now builds the 3×3 system with `sp.linear_eq_to_matrix` and solves it at 40 digits with `mp.lu_solve`.
It prints and tests the residual: `(B) residual at (K1,P1,a1*) below 1e-35`. An assert stops the script if (B) contains an unexpected symbol.
The determinant is $\Phi_0(a_0P_0-2K_0\Phi_0)\ne0$ at the three shapes, so the system is regular.

The fixed script parses (`ast.parse`). Per the instruction, I have not run it.

## Command for the orchestrator (run 2)

```
SW_CORES=16-19 SW_MEM_GB=2 swarm/sw run M286 swarm/M286/j2_check.py > swarm/M286/j2_check_2.txt 2>&1; echo "rc=$?"
```

This writes to `j2_check_2.txt` and keeps run 1's `j2_check.txt`. The run takes about as long as run 1, well inside the default 900 s.

**Expected:** `rc=0`, `ALL OK` as the last line, no FAIL line, and **82 OK lines**:
* 25 in Part A;
* 3 residual tests of (B), one per shape;
* 12 B1;
* 24 B2: 2 cases on (B′) × 3 tests × 3 shapes, plus 2 controls × 3 shapes;
* 12 C direct;
* 3 D4(ii);
* 3 shear nonzero.

Run 1 had 85 test lines. Run 2 drops 9 by routing the `[a1*+0.25]` controls correctly, adds 3 back as control tests, and adds 3 residual tests.

Expected sizes:
* order-three spread at $a_1^*$, and $|P_1-\cdot|$, $|X\kappa-K_1|$: around 1e-35 (tolerances 1e-26 and 1e-25);
* `D4(ii)+C′(c)` rel: around 1e-23 or below (tolerance 1e-18), limited by the finite difference in the direct Θ′.

**What a failure in run 2 would mean:**
* **`(B) residual` fails:** a script problem in the solve, not mathematics.
* **The residual passes but order three at $a_1^*$ fails, with spread ≫ 1e-26:** a **real** problem with Steps A–B. It would mean (B′) does not give order three for the GS 2-jet.
* **Order three passes but $p''+\Phi_2/2\ne P_1$ or $X\kappa\ne K_1$:** a **real** problem with L0, or with Step A's identification $X\kappa=K_1$.
* **B2 passes but `D4(ii)+C′(c)` fails:** a **real** problem with D4(ii) or C′(c), the reduction of Θ′(0) to $\lambda_0\,D\Theta_{\rm fam}\tilde\theta_1$.
* **A control passes order three ($Q_{\rm sp}\le10^{-6}$):** the test does not discriminate. That is a script problem.

## One entry per item of the brief

| Item | Verdict | Where |
|---|---|---|
| Steps A–B: the three profile equations by pointwise algebra on $S_0$ | **Sound as it stands.** Expanded: the commutator by $[X,B]\Psi=0$ (M280's explicit $[X,bT]=(X\log b+\ell k)bT$ is Lean's `Meridian.bracket_XT`); "constant on $S_0$" in the chart $X_{t_0}$; zero 1-jet of Ξ via $D\mathcal X$ bijective. **Run 1:** Part A confirms the (B) coefficients equal M280's with sign +, that unit (B) is $(-2,1,-1)\times$ M181's ODEs, and that (B′) is M280's (B′). B1: the GS 2-jet gives $F=\Phi_0$ and $XF=\Phi_1$ on $S_0$ for every $a_1$, at 1e-39. B2: order three holds at $a_1^*$ to the precision of $a_1^*$ and fails at O(1) off (B′); this is the first κ-free check of Steps A–B. Full precision pending in run 2 | J2_leanready §§2–3 |
| `HasFluxStrengthJet` gives the zero 2-jet Step A uses (brief's question 3) | **Yes**, lemma L0. The $t$-jets $\varphi_j$ convert to a flux polynomial with $\Phi_2=(\varphi_2-\Phi_1\tau'')/\tau'^2$ (a $\tau''$ term, harmless since only $P_1$ enters), and $r=F-\Phi(\Psi)$ has $r=Dr=D^2r=0$ on $S_0$. **Run 1:** $p''+\Phi_2/2$ does not depend on $p''$ and equals $P_1$ of (B) to 15 digits | §1 |
| Smoothness of κ and Θ up to $S_0$; one-sided derivatives (brief's question 1) | **Settled**, Lemma Cl: Ψ, F, r, κ and the reference are smooth on two-sided sets, and identities on the open known side pass to $S_0$ with all derivatives. No one-sided calculus is needed. Θ is defined by the two-sided chart (C.0) | §0.4, §4 C.0 |
| Step C and C$_\Phi$: $\Theta'(0)=A'(0)I_1+A_0(a_0P_0-2K_0)I_2$ (unit) | **Sound as it stands.** (F1)–(F3), the transport $X\,dl=-\ell k\,dl$ and the algebra re-derived. Remark: (N) follows from the 1-jet on $S_0$ alone. **Run 1:** the return angle $\Theta(s)=\oint A\,H/(\rho\psi_n)\,dt$, computed directly on the level curves of the GS jet without the transport formula, has a derivative equal to (C$_\Phi$) in **general strength**: 12 of 12 cases, rel ≤ 9.2e-23, for $a_1$ on and off (B′). It is insensitive to the cubic jet term (≤ 6e-21), so only the 2-jet enters | §4 |
| Signs and orientation: J1's (N), Step C's transport, the marking (brief's question 2) | **Consistent.** One $k=\langle\nabla_TT,N_\perp\rangle$ with $N_\perp=\nabla\Psi/G$ in (N), in the transport ($\nabla_TN_\perp=-kT$) and in Lean's `Meridian` ($T=E\times N$ is the direction of $B_{\rm pol}$, $b>0$). The marking enters only through $\varsigma=\operatorname{sign}\tau_0$. **Run 1:** the direct Θ′ (metric $H=h(1-kn)$, $n$ along $\nabla\psi$) agrees with (C$_\Phi$) including sign, so the transport sign is confirmed independently | §0.3, §7.3 |
| Step C′: reduction to unit strength by algebra | **Sound as it stands.** Also stated as an orientation lemma on 7-tuples ($P_0\mapsto-P_0$ and $A_0\mapsto-A_0$ flip (C)). **Run 1:** C′(a)–(c) identities exact (Part A) | §5 |
| Lemma T | **Sound as it stands.** For Lean, restated in the variable $t$ with an **explicit boundary term**. $2\rho(\xi-\xi_0)(x-a_0)$ is a quadratic in $x$ vanishing at $x_\pm$, so it is $\kappa_\eta(x-x_-)(x-x_+)$ with a constant $\kappa_\eta$. The boundary function is then $Q_g\propto\sin t$, smooth on $[0,\pi]$. No improper integral, no estimate near the roots. **Run 1:** Lemma T (*) and its step 1 exact (Part A) | §6.4 |
| D4 (i) closure preserved, (ii) (C) = derivative of $\Theta_{\rm fam}$ | **Sound as it stands.** Both done in $t$; (i) is $\int_0^\pi\partial_t[\sqrt c/G^2]\,dt=0$. **Run 1:** both integrand identities exact (Part A). Numerically, direct Θ′(0) = $\lambda_0D\Theta_{\rm fam}\tilde\theta_1$ to rel ≤ 2.4e-16, the precision of $\tilde\theta_1$ in run 1 (bug 2); full precision pending in run 2 | §6.5 |
| D0, D1, D3, D5 (accepted shell algebra) | **Used under the hypotheses they were proved under** (unit strength, $P>0$, simple roots, closure, θ₁ on unit (B)), which C′ and the orientation lemma supply. Re-derived; the shape map by the inverse function theorem on the explicit (V), with $\det D\mathcal V=(-P^6/128)\cdot(\pm\mathrm{Vandermonde})\cdot(-2m^2)\ne0$. **Run 1:** D5 exact (Part A); D0, D1, D3 by hand only | §6.1–6.3, 6.6 |
| The transfer rows → $\Theta'(0^-)$ | **Sound mathematics, one Lean-level gap, closed.** M280's Step 4 compares the advance along a Y-line (family parametrization) with Θ of Step C (X-flow parametrization). For $t<t_0$ this needs reparametrization invariance of $\oint\omega\,dl$, which is used silently and is not in Mathlib (150–300 lines). **Repair: Lemma FV** (first variation of $\int\hat\omega(\Gamma)\lvert\partial_\vartheta\Gamma\rvert$ for a family of closed curves on levels of ψ). It gives $\varsigma2\pi q_B'(t_0)=w(t_0)\oint_{S_0}(X\omega-\ell k\omega)\,dl$ directly in the family parametrization, merges Step C with the transfer, and makes the X-flow chart unnecessary for J2 itself. By hand only | §7.3–7.5 |
| The consequences of B4.5 §2 ($q_B'\ne0$; $\lvert\Theta'\rvert\ge\theta_-$ on $[0,\epsilon_0]$; irrational leaves dense) | **Sound.** Checked that S.1, S.2, E1c, O.4/E2a and E2b use J2 only through these (grep of the M280 proofs). **Run 1:** Θ′(0) ≠ 0 at $a_1^*$ at all three shapes (−4.39, −2.83, −8.76) | §7.6 |
| Nothing else on B4's route uses the model shell or CK | **Confirmed.** CK appears only in B4.4 §1 item 2 and in the referee's order-two "new fact": the realization of a zero-shear order-two join, a side claim off the route. B4.4b/c follow M181 (Propositions A, B: "nothing is assumed about … shear"). They use analyticity in magnetic time (6102a54e), which Lean already has as 31 `MagneticTimeAnalytic` (B4.4 §5 table); that is not CK. E2b's "X155 (22)" is the algebraic $j_u$ identity | — |

Library names (Mathlib, verified to exist) and library gaps: J2_leanready §8.

## What this says about the structure

* J2 is a statement about the **2-jet of Ψ on one closed meridian**. Status: proved, by the hand derivation above
  together with M280 and its referee. Run 1 adds that the direct return angle of the GS 2-jet equals (C$_\Phi$).
* The order-three hypothesis enters exactly once, in A.2 ($D^2r=0$), and produces $K_1$ and (B). Everything after
  is one-variable calculus on $[0,\pi]$ plus pointwise algebra.
* The Lean-friendly formulation keeps **all objects two-sided smooth** and evaluates on $S_0$ by closure
  (Lemma Cl). The orbit mean is needed only to apply the `Meridian` lemmas on an open set.
* Lemma T and Lemma FV are the same mechanism. The first transports an integral over the moving cubic; the second,
  an integral over a moving closed curve. Both reduce a derivative to an $S_0$-integral plus an exact derivative
  with zero integral. That is why no model shell is needed.

## What failed, and its scope

* **Run 1 of j2_check.py: 30 FAIL lines, all script bugs** (table above): 9 from a mislabelled control and 21 from the
  16-digit solve of (B). Both are fixed. None says anything against the proof.
* **Running my checks myself:** the permission mode denied `swarm/sw run` twice in session 1. Both commands had an
  `SW_TIMEOUT=` prefix, and the working directory was `swarm/M286`. I did not retry. The orchestrator runs the
  script instead.
* Nothing in the mathematics failed.

## Unfinished runs, pending requests

* **Run 2, pending:** the command above, with output to `swarm/M286/j2_check_2.txt`. Expected: `ALL OK`, 82 OK
  lines and rc 0. If anything fails, the list above says what it means.
* No cluster requests.

## Minor notes

* [B4.4 §1](../M280/proofs/B4.4.md#1-verdict-on-part-3) item 2 writes $\psi_{NN}=\psi_\rho/\rho-xp'-AA'-\kappa G$.
  * With J1's $k$ ($\nabla_TT=kN_\perp$, $N_\perp=\nabla\psi/G$) it is $+kG$: in normal coordinates,
    $\Delta_2\psi=\psi_{nn}-k\psi_n$ at $n=0$.
  * The referee's gs_shear.py and my j2_check.py use $+kG$, so B4.4's κ is $-k$.
  * This is off the route and harmless. State the convention if the text is reused.
* M280 writes "(the determinant is $a_0P_0/2-K_0\Phi_0$)" in Step B. That is the determinant of the linear system
  for $(K_1,a_1)$ given $P_1$, and it is right. For the full system in $(K_1,P_1,a_1)$, the determinant is
  $\Phi_0(a_0P_0-2K_0\Phi_0)$.
* **Script lesson:** `sp.solve` on Float data silently drops to about 16 digits. Solve numeric linear systems in mpmath.

## Ideas not pursued, next steps

1. **Read run 2** (j2_check_2.txt). If it is ALL OK, Steps A–B and D4(ii) have full-precision numerical confirmation
   as well as the hand derivation.
2. **J2 Lean lane** from J2_leanready.md, in the order of its §9. Library work:
   * Chebyshev's covariance inequality (D0, about 30 lines);
   * Lemma FV (about 100 lines, with `dN_T`);
   * the continuous lift of the azimuth along a curve (about 50 lines, via $\operatorname{Im}\int h'/h$).

   With Lemma FV the reparametrization lemma is not needed.
3. Lemma T and Lemma FV may shorten other places that argue through the analytic model shell (the referee says the
   same about Lemma T). M181's "Smooth flat perturbations" uses CK by design (it builds examples), so it is not a
   candidate.
