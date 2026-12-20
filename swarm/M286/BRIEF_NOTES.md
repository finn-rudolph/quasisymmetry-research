# M286 brief notes

**Closest earlier work.**
- M280 wrote the shortcut ([proofs/B4.5_shear.md](../M280/proofs/B4.5_shear.md); result items 2
  and 4, [expansions §9](../M280/proofs/B4.5_expansions.md#9-what-a-follow-up-mathematics-lane-must-still-expand)).
  Its checks are internal: exact identities (shear_algebra.py), formula against a finite-difference
  return angle at 5 shapes (shear_check.py), the chain of Step D at 25 shapes (shear_scan.py).
- The accepted route: M181 shells (reduction, closed family, return angle) and M186 shell check
  (closure and shear). There the identification of the field's $\Theta'$ with the derivative along
  the profile ODE goes through an analytic model shell (Cauchy–Kovalevskaya), and closure is preserved
  through a contour integral.
- M280's own referee is running (Opus, cores 2-3) on the whole lane. M286 overlaps it on purpose
  (agreed with the user): a deeper, Lean-oriented check of this one file.

**What is new.** Nothing about what is true (J2 is accepted). New is the route: Steps A–B
(pointwise derivation of the profile equations), Step C/C$_\Phi$ (shear formula for the actual
field), Step C′ (algebraic reduction), Lemma T with D4 (replacing the contour integral and the model
shell), and M280's write-up of the transfer from the rows.

**First test.** [brief/first_test.py](brief/first_test.py), [brief/first_test.txt](brief/first_test.txt),
written without M280's scripts, about 1 min on cores 18-19: all identities of Steps B, C,
C$_\Phi$, C′(a)–(c), Lemma T step 1, D4(i), D4(ii) and D5 hold (sympy, exact); along
$\theta_0+\psi\theta_1$ at $e=0.3,0.5,0.85$, $|dI/d\psi|\le2.4\cdot10^{-14}$ and
$d\Theta_{\rm fam}/d\psi=$ (C) to relative $10^{-14}$ (mpmath, 30 digits, central differences).
I also read Steps A–C and Lemma T by hand and found no gap. Two simplifications a lane may use:
in Step A, $[X,B]\psi=0$, so on invariant functions $[X,B]$ is a multiple of $B$ without the explicit
commutator; in Lemma T, $\eta g c^{-1/2}$ is a smooth function of $t$ on $[0,\pi]$ ($\eta\propto1\mp\cos t$
at the ends), so steps 3–4 can be done in $t$ with no improper integral.

**Likely failure point.** Not the algebra. If anything, (1) regularity and one-sidedness: smoothness
of $\Theta$ and of $\kappa$ up to $S_0$ (settled if one works with the rotation average $\psi$ and the
reference field of B4.5 §1, which are smooth across $S_0$); (2) sign and orientation conventions
between J1's (N), Step C's transport $X\,dl=-\ell k\,dl$ and the transfer's marking ($\varsigma$, $j$);
(3) whether the flat-frontier definition (`HasFluxStrengthJet` in split.md) really gives $r$ with zero
2-jet in the form Step A uses. None of these looks like a real obstruction.

**Recommendation.** Launch. It is the step that removes Cauchy–Kovalevskaya from the Lean route of
B4 (M181's finite-order propositions assume no shear, so B4.4 does not need the shell), and four
parts of B4.5 wait on J2. Changes against the problem as given: the scope includes Steps A–C and the
transfer, not only Lemma T, D4 and C′, because they are new in the same file and J2's Lean lane needs
all of them; and a quick check that no other part of B4 uses the model shell. Four hours is generous;
the lane may finish in two.
