# M301 brief notes

**Closest earlier work.**
- M180 (round 23): `da88e81d`, `90812a34`, `9f1389bc`. Its referee extension
  ([analytic.md, Accumulation](../M180/review/analytic.md#accumulation)) gets (E) at an axis limit only through a
  defining label of finite order; this left `d26e56f8` open (M180 REVIEW, open questions 1–2). Still CLAIM.
- M275's referee, [selections.md](../M275/review/selections.md): smooth one-torus-at-a-time consequences of shrinking
  selected tori (constant core strength, $m\ne0$, quadratic thinning at a curvature zero, $(1,\mathrm{SL})$ without
  curvature zeros, rank two suffices). CLAIM; the Opus addendum checking it is running (no `REVIEW_addendum.md` yet
  at writing).
- X140 [flat.md](../X140/flat.md): the vacuum analogue (fully flat label at a periodic core), `719ec79c` open.

**What is new.** Nobody has worked the all-closed, constant-pressure, flat-label axis case after M180. The step
from selections.md to `d26e56f8` (rank one, and (E) without a label) is untouched.

**First test** (argument only, about 15 min; no computation was run in this budget, so nothing on cores 18–19):
1. A planar analytic-set lemma removes the label from everything except (E): analytic quantities that vanish on
   infinitely many shrinking selected tori vanish identically. This gives $r\le2$ and $\beta\wedge d\beta=0$
   with no label.
2. (E) is a first-order transverse identity. On a selected torus it is equivalent to $K$-invariance of the leaf
   area form of the (now integrable) $\beta$-foliation, i.e. to $\sigma_\beta\propto\sigma_s$. On rational tori the
   contravariant Boozer condition ties $\sigma_s$ to the spacing of the given foliation, and when all lines are closed
   that spacing is free off the $T_i$. So the selection does not obviously determine it.
3. Rank one with all lines closed forces $DP=\pm I$, so $P=\mathrm{id}$ or an involution, and the curvature is
   $c(t)$ times one transported covector. A leading-order scaling suggests that a curvature zero needs needles
   pinched at the axis beyond $O(R^2)$.

All three are internally checked by me only. The brief marks them "verify before use".

**Likely failure point.** Question B. A sequence of rational tori in an all-closed field fixes nothing transverse
(the referee's own remark), and observation 2 makes this precise. A proof needs a mechanism that ties the given
foliation's spacing on the $T_i$ to the intrinsic analytic $\beta$-foliation. I see none in the known facts. The
honest outcome may be a local model in which the selection holds and $\sigma_\beta$ is not $K$-invariant. Question A
looks more tractable: there is a concrete normal form, and the obstruction would come from matching critical values.

**Recommendation.** Launch. It is outside the round's aim; the user allowed this until 13:00. It is the only route
in sight to close `d26e56f8`, and with it the last analytic constant-pressure case of `90812a34`. Even if it fails,
it should name the exact free transverse datum.

**What the brief changed.** It keeps the referee's two questions. It adds my three observations as a starting point,
flagged unverified. It reframes B from "extract (E) without a label" to "decide whether the leaf form of the
β-foliation is $K$-invariant on the $T_i$". It also adds where a counterexample would still live after success: $Z$,
vacuum, smooth fields.

**Rules.** None to flag.
