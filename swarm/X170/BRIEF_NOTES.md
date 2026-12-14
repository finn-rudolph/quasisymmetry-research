# X170 · Brief writer's notes

**Closest earlier work.** All four earlier lanes are smooth. None treats an analytic filling with shear at the QS
torus.
* **X144** constructs exact transverse QH examples with zero shear. It proves a necessary shear identity at integer
  $\iota$ (07660800) and builds approximate sheared QH whose force error is flat on the torus (0abde6c6). Files:
  `shear.md`, `formal-shear.md`, `flat.md`.
* **X148** gives zero-shear QA and QH examples with $\nabla p\ne0$, and a shear series formal to all orders in the
  shear (7b714b57, `shear.md`).
* **X150** studies the forced rational crossings at fixed shear near a bent cylinder. It finds fits at any finite
  order and exclusions for small-bend sequences, but no exact example (`result.md`, `REVIEW.md`).
* **X167** gives a smooth sheared QA *interval* that is rotational, with the symmetry lost in a zero-shear band.
* **M180** shows that in analytic fillings shells are rotational and QS tori are finite in number.

**What is new.**
* The analytic class. Corrections flat on the torus are unavailable, and isolation is automatic once there is
  shear.
* The resonant branch with shear. No lane has treated it.
* An explicit requirement that any obstruction be non-local.

Compared with X150 (smooth transverse QH, perturbative near one cylinder), this lane asks for either direction in
the analytic class.

## First test · CLAIM, internally checked

(a) **Argument from accepted results** (about an hour of reading). X144 verdict 10 gives smooth filled nonsymmetric
fields with:
* an exact $(4,5m)$ trace on the torus;
* $p'=\gamma<0$ and $\iota'=\gamma/C\ne0$;
* force residual flat on the torus.

So no condition on finite jets at the torus excludes shear on the transverse branch. Jets are the same for smooth
and analytic fields. X148's all-order formal series in the shear says the same for deformations of its bases. Any
proof of $\iota'=0$ must therefore use the rational tori that accumulate at the torus at fixed shear, the axis, or
global data. Any construction must meet those conditions exactly. This rules out the cheapest obstruction route
(local jet algebra at $S_0$) before the lane spends time on it.

(b) **Resonant branch, exact sympy** ([script](brief/resonant_shear.py), [log](brief/resonant_shear.txt)). Use
straight-field-line coordinates and generic trigonometric data, with $(M,N)=(1,0),(1,1),(2,1),(3,2)$. The integral
of $\partial_sG/B^\varphi$ along each closed line equals $2\pi M^2\iota'(s_0)F_0'(\alpha)$. So a sheared resonant
torus has $G$ vanishing to exactly first order in $s$, and X140's single-torus test ($G$ through degree two) never
applies. Together with bde114cd (resonance with $\nabla p\ne0$ forces constant strength), the resonant branch
requires $p'(s_0)=0$, and no theorem covers it. The run took a few seconds under `SW_MEM_GB=1` on cores 4–7 and
exited 0 ("ALL OK"). The identity itself is a one-line computation. The script only guards against sign and
normalisation slips.

(c) **Census from the graph.** Apart from X167's shell, every QS torus constructed so far has all lines closed. So
does every class with functional freedom used so far. Every known analytic sheared nonsymmetric family has finitely
many parameters and no QS torus in the charts studied. Shear and an exact QS torus have therefore been realised
together only in X167's shell, where the field is rotational near the QS tori. They have never been realised together
at a torus near which the field is nonrotational, smooth or analytic.

**Likely failure point.** The rational tori that accumulate at the QS torus at fixed nonzero shear.
* With $\nabla p\ne0$ they carry Hamada-type and higher solvability conditions. At constant pressure they carry
  island-free conditions.
* In analytic fields these conditions are invisible to jets at the torus and lie beyond all orders in the shear.
  They cannot be repaired locally.
* A construction is therefore a Grad-type problem in the analytic class with an extra infinite set of QS conditions.
  X150's admissible shear may shrink with the fitted order, which is the expected symptom.
* An obstruction needs a mechanism no lane has found. Every local route is excluded by (a).

A full answer within 5 h is unlikely; I estimate well under one in five. A branch theorem, a non-local exclusion on
one family, or an exact reduction to the conditions at the rational tori is realistic.

**Recommendation: launch**, as a high-risk lane with the 1.5 h decision point written into the brief.
* **Why.** It is the shear half of the R24 aim. The first test narrows the search space considerably:
  * no jet arguments;
  * resonant torus requires $p'(s_0)=0$;
  * isolation automatic;
  * vacuum existence left to M188.

  A clear negative report would also be useful: it would locate the obstruction at the accumulating rational tori.
* **Changes from the problem as given.**
  * The three reductions are stated as facts, so the lane does not rederive them.
  * The non-locality requirement is explicit.
  * The vacuum existence search is pointed to M188, to avoid duplication.
  * A smooth nonanalytic isolated example is declared off target unless it leads to the analytic case.
* **Alternative.** If the orchestrator prefers a narrower lane with better odds, restrict X170 to the resonant
  branch at $p'(s_0)=0$. It is concrete and untouched, and X140's resonance tools apply. That trades breadth for a
  likelier theorem.

**Note for the orchestrator.** Point (a) also bears on X169. X144 verdict 10 shows that conditions on finite jets at
a QS torus never see shear. Arguments about two isolated tori should check that they do not rely on a jet-level
shear condition.
