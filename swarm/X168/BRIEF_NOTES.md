# X168 brief notes

**Closest earlier work.**
* [X154](../X154/REVIEW.md) proved local rotation at every zero-Hessian circular core (ACCEPTED). For the flat
  case it uses the fitted-orbit estimate (39), a support selection and a degree-$10\,000$ frequency relation
  (60)–(71). The stationary contradiction (73)–(78) closes it.
* [X165](../X165/singular.md) made this finite with no numerical bound (ACCEPTED, [review §8](../X165/REVIEW.md#8-why-the-all-rank-result-really-has-a-uniform-finite-order)).
  Its referee names this step as the biggest saving (next step 3).
* [M181](../M181/REVIEW.md) meets a similar high-frequency obstruction at infinite-order isodynamic joins.
* M139/X80 (strain and Saint-Venant arguments on *flat-metric* tubes) are analytic and definite. "Flat" means
  something else there, and they do not apply.

**What is new.** Nothing in the problem itself. It asks for an explicit solution-independent count and a
conceptual core step. One new input: the strain equation $(\mathcal L_Kg)(B,\cdot)=-n\,d\Psi$ was not used in
X154's high-frequency step. I checked that X154's flat_frame, flat_dispersion and flat_modes never invoke it.

**First test.** Exact sympy computations in [brief/](brief/), run through `swarm/sw run X168`, all checks pass.
* [strain_test.py](brief/strain_test.py) → [txt](brief/strain_test.txt), finished inside its 580 s limit. sha256 `966c43f3…`/`7854b709…`.
* [vertical_test.py](brief/vertical_test.py) → [txt](brief/vertical_test.txt), finished inside its 300 s limit. sha256 `ed206ff2…`/`f7a22c5b…`.

An earlier version with a full $3\times3$ symbolic determinant hit the 900 s limit before printing anything.
That run gave no result and was replaced by the $2\times2$ elimination.

What the checks show (CLAIM, internally checked):
* The identity $[B,W]=S(B,\cdot)^\sharp-\nabla\theta-J\times W$ holds on random polynomial fields. So
  $V=[R,B]=-\nabla\theta+W\times J-n\nabla\Psi$ and $D\theta=W\cdot\nabla H$.
* In the toroidal model, $|n|\ge2$ is excluded by a verified two-derivative identity with gap
  $2n^2(n^2-1)/\rho^3$. The kernels are as stated in the brief.
* In a vacuum model with a radial poloidal part, the compatibility determinant for $k\ne0$ has imaginary part
  $-4\varepsilon nk^2(1+\varepsilon^2)(1-\varepsilon^2)\rho^2$. Its $\varepsilon\to0$ limit is the toroidal
  relation $k^2\rho^2=n^2(n^2-1)$.
* At $k=0$ the field-aligned vertical streams are exact local solutions for every $n$.
* With a vertical poloidal part the relation is real, with turning points. At imaginary $k$ its only small values
  need $\varepsilon\gamma n=O(1)$; the explicit root is verified.

The reading of these results is heuristic. The step costs nothing at bounded $n$. All the difficulty lies at
$|n|\gtrsim1/s$, and there pointwise rigidity from the strain system depends on the local geometry. One reason
the vacuum reduction is exact: for a mode $n\ne0$ the induced field change $[B_0,W]/(in)$ is curl-free and
solenoidal automatically, and $\mathcal L_K F=S(B,B)$.

**Likely failure point.** The frequencies $|n|\sim1/s$ at selected points with $g=0$ and $d=o(s)$. Flat primitives
typically have $|\nabla\Psi|\ll|\nabla^2\Psi|$ near the core. There:
* the radial-part mechanism has relative strength of order $d\,n\to0$;
* the vertical geometry has real turning points;
* field-aligned streams exist wherever the poloidal field is radial.

So a purely pointwise low-order estimate may not exist, and the lane may still need spatial variation, as in
(76)–(78), or winding on irrational tori. Two further costs:
* Any replacement still uses (39) at some power $a$, at about $2a$ induction levels. That price must be counted.
* The global theorem keeps $r=520$ from the $A=0$ joins unless that is also lowered.

**Recommendation.** Launch. The user asked for this R23 follow-up, and it serves the round's aim of simplifying the
R22 proof. Success sharpens only regularity and understanding. It does not shrink the exceptional sets that
matter for the existence question: shells, weak QS, skipped isodynamic tori, $C^1$. I changed the problem as
given in four ways:
* fixed the target as an explicit uniform count for actual local rotation, since circles are already at $r=64$;
* recorded that a split by the first nonzero term is not uniform;
* added the strain identity and the model results as known inputs;
* named the decisive early question (pointwise rigidity versus quasimodes at $|n|\sim1/s$) and the acceptable
  partial outcomes.
