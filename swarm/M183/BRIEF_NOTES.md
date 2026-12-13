# M183 brief notes

**Closest earlier work**

- **X142** (R21) is the only lane aimed at 2.b. It worked near $\nabla\phi$ in vacuum with the two-trace linear
  problem. Tuned nested curves give first-order solutions, but a forced second-order trace obstructs them, and generic
  inner curves are rigid. Its open questions are mixed frequencies and exceptional parameters. Files:
  `swarm/X142/REVIEW.md`, `every-n.md`, `second.md`.
- **X141, X144 and X148** give one-torus existence by three mechanisms. All three have zero shear and closed lines, and
  each example is isolated. X148's referee asked about two radii in that construction.
- **X140** proves selection and finiteness for vacuum candidates. This reduces vacuum 2.b to a question about the
  field alone. It also produces the $T\equiv0$ exceptional annulus, which would give (C) with any finite number of
  tori but whose existence is open.
- **M180** proves analytic finiteness (A′). Its recommended next lane 3 was "two tori via $r\le2$". Its referee marks
  the rank bound from two tori as the unproved step.

**What is new**

- Independent helicities, (I), have never been studied.
- No lane has asked for a two-torus result away from near-symmetric vacuum.
- The brief adds three points from the first test:
  - a data-against-conditions count, which says two tori are overdetermined by one function of two variables in every
    regime;
  - the reflection lemma, which shows that the cheap way to close lines forces vacuum when pressure is constant;
  - the observation that (I) with distinct helicities cannot occur near axisymmetric fields with non-isodynamic
    reference tori.

**First test**

Argument and one exact check, about an hour: [brief/first_test.md](brief/first_test.md),
[reflection_check.py](brief/reflection_check.py) and [reflection_check.txt](brief/reflection_check.txt).

- The sign step of the lemma passes in sympy, on general parity fields and on X141-type potentials with $n=2,3,4$.
- The count is heuristic. It matches every outcome so far:
  - one torus is balanced, and examples exist;
  - the whole volume and the analytic shell are overdetermined, and rigidity was proved for both.
- It predicts that rigidity is the generic answer. A construction would need a structural mechanism, not tuning.
- The scope check shows:
  - M180 and any analytic-continuation argument cannot reach two isolated tori;
  - X140 does not produce candidates;
  - every known one-torus construction uses its whole free trace.

No numerical test is decisive outside a chosen route. A finite search finds only approximate tori.

**Likely failure point**

- A construction would have to beat an overdetermination of one function of two variables. No mechanism is known
  that makes the second torus nearly automatic. The weak-QS annulus is a stronger requirement than 2.b itself.
- A rigidity proof needs a global argument between two isolated tori, such as a maximum principle, an integral
  identity or a variational characterization. The project has no such tool for MHS yet. X142's linear solutions show
  that, near $\nabla\phi$, a purely linear sign argument cannot succeed.
- The most likely outcome is a partial theorem in a restricted class: vacuum with finite return, or near-symmetric
  bases with pressure. The other likely outcome is a precise description of the stopping point.

**Recommendation**

Launch. The user requested this lane, and a negative or partial answer is informative.

- I put the chance of settling either version at about 10%, and the chance of a refereeable partial theorem beyond
  X142 at about 30%.
- **How it serves R23's aim.** It places X161's rigidity in context. Question 1 and the analytic shell are rigid and
  one torus is flexible. 2.b locates the threshold between them.
- **Changes against the problem as given:**
  - **ORCH clarification.** Isolation is preferred. Any two distinct tori in the same filling count for the user.
    If the construction has a shell, separate that from isolated tori.
  - **The Boozer angles are tied to the one filling.** On closed-line tori at constant pressure they depend on the
    spacing.
  - **The two versions are separated.** Near-symmetric regimes see only (C).
  - **The known routes are listed with their stopping points**, so that the lane's own route is fresh rather than a
    repeat. No route is prescribed, as the user asked.
- **If not launched:**
  - The best replacement is X142's open question 1: whether the forced trace lies in the joint range, for mixed
    frequencies and at the exceptional parameters. This is a concrete test, but it is the old approach.
  - The existence of a non-azimuthal vacuum field with $T\equiv0$ and one transverse candidate [3c2a0e8c] would give
    (C) with arbitrarily many tori, and also the weak-QS example of real interest in PROBLEM_STATEMENT.md. It is much
    harder.
