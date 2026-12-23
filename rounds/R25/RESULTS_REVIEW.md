# Round 25 close · Review of the record and the graph

23 December 2026 · Record referee (Claude Opus 5.5)

**The record is accepted with eight corrections, one of them serious.** The graph merge is accepted after the
corrections below. Two new facts had statements that were too wide, one of them false as written. Nothing found
stands in the way of the close.

I read the verdicts and graph sections of every changed mathematical review, and the errors and open questions of most,
and compared every new and changed fact with the review it quotes. For the reviews of Lean statements, proofs and builds
(X315–X318, X324–X338, M330, M332) I read the verdict and what they say about the graph, and checked the companions'
names against the register. All accept, with no mathematical gap. A program matched every quoted verdict against its
review. I did not redo any proof.

## Corrections for the record's author

Lines refer to [RESULTS.md](RESULTS.md) as submitted, SHA-256
`15b6a9238a2fe6b7e12135156802d14d33def9aba0bace8c34037d90baa14e39`.

1. **Lines 165–167, serious.** The lemma is about fields that already have a Euclidean symmetry. Without that
   hypothesis the statement is an [open question](../../knowledge/graph/bc3a05d3.md). Replace the first two sentences
   ([M275](../../swarm/M275/REVIEW.md#important), Important 1):

   > An accepted local lemma concerned a field with a Euclidean symmetry and a second symmetry field $\mathbf u$ that is
   > not Euclidean. It said that $|\mathbf B|^2$ and its derivative along the field are then dependent. This
   > [needs the hypothesis](../../swarm/M275/REVIEW.md#important) $\mathbf B\cdot\mathbf u\ne0$, and fails without it even
   > in vacuum.

2. **Lines 124–125.** "They do not come from equilibria" is false on two curves inside the family, where the next radial
   equation is solvable ([M278](../../swarm/M278/REVIEW.md#errors-and-overstatements), first item). Write:

   > Outside two curves in this family, and for the closed example, they do not come from equilibria, because the next
   > radial equation has no periodic solution.

3. **Lines 131–132.** The reduction of (K) also needs an algebraicity theorem that was only read, not rerun, with shear
   ([M293](../../swarm/M293/REVIEW.md#verdicts), verdicts 13 and 14). Write "It is reduced to a short list of local
   computations and one algebraicity theorem not yet rechecked with shear (accepted in outline)."

4. **Lines 161–163.** The equivalence is for non-resonant surfaces
   ([M301](../../swarm/M301/REVIEW.md#relation-to-the-graph)). Resonant ones were settled before
   ([90812a34](../../knowledge/graph/90812a34.md)). Add "for non-resonant quasisymmetric surfaces" after "all lines
   closed".

5. **Lines 175–180.** The statement that no lane gives a direct reason is the author's synthesis and must say so. It is
   true only in a narrow sense: X312 comes close to a reason. Replace "No lane gives a direct reason." by:

   > The nearest thing to a reason is in [X312](../../swarm/X312/REVIEW.md#the-common-metric): two metric invariants are
   > constant on the solutions without transported modes, and that gives the family. So far their constancy is derived
   > only through the classification of the singular points. (This comparison is the record's, not a review's.)

6. **Lines 181–187.** True for all four lanes, but also the author's synthesis. M281 has further limits (large $n$, finite
   amplitude). Replace "Four lanes stop where" by "In our reading, four lanes leave open the case where".

7. **Line 72.** [JOBS](JOBS.md) (12-23 07:33) records the replay module by module as submitted, not as running. Write "a
   replay module by module is submitted", unless a later row says that it started.

8. **Lines 170–171.** Two results do change where open questions stand and are missing. Add before "Not reviewed":

   > **Vacuum and sums.** In vacuum a periodic third-order solution with varying curvature
   > [exists](../../swarm/M277/REVIEW.md#important) (ACCEPTED), which answers one of our open questions negatively. It
   > [has no deformation](../../swarm/M300/REVIEW.md#verdicts) (ACCEPTED), and its axis does not close. For Question 4,
   > every known quasisymmetric sum of two fields with different symmetries
   > [is itself symmetric](../../swarm/M290/REVIEW.md#relation-to-the-graph) (exact).

Everything else agrees with its source: the theorem and its scope, the account of the new end and of the shear formula,
commits, jobs, axioms, module counts, the table, the failed attempts and all grades. The reviews that the author read
only in part (X316–X318, X325, M287, M297, M298) contain nothing that contradicts the record. No external kernel has
given a verdict.

## Corrections made in the graph

1. **The pairing of a rotational filling, new id [96c92eb3](../../knowledge/graph/96c92eb3.md)** (was af678fb6). The
   statement took the profile $f$ with compact support in the open interval of labels. Then the field would vanish on the
   axis. X312 requires $f(0)\ne0$. The note in [776ed0e6](../../knowledge/graph/776ed0e6.md) had the same error.
2. **The strength on one torus, new id [58200248](../../knowledge/graph/58200248.md)** (was cc620009). The clause on
   isometries holds at constant pressure. With varying pressure X314 (Q2) leaves an exceptional case, which is the open
   question [3d9f2c1d](../../knowledge/graph/3d9f2c1d.md).
3. **[358b7994](../../knowledge/graph/358b7994.md).** The range 0.0375–0.3 belongs to the radius. The relative first
   harmonic runs from about 0.0045 to 0.034 (M291).
4. **[bd1da033](../../knowledge/graph/bd1da033.md)** has a new title that begins "If (K) holds" and says what is missing.
5. **[3fb4f315](../../knowledge/graph/3fb4f315.md), new.** The axis part of the M180 referee's proposal, accepted in outline
   by M301. The entry in [d26e56f8](../../knowledge/graph/d26e56f8.md) keeps only the other part as a CLAIM.
6. **[71397e8e](../../knowledge/graph/71397e8e.md).** Its old ACCEPTED evidence now says that it covers only
   $\mathbf B\cdot\mathbf u\ne0$.
7. **[cb833b77](../../knowledge/graph/cb833b77.md).** "No step needs Cauchy–Kovalevskaya" holds for the proof as written in
   M280's files (M286, verdict 16).
8. **[ac1f2a5c](../../knowledge/graph/ac1f2a5c.md)** names the parts of the ACCEPTED verdicts that are numerical.
9. **Wording:** return condition in 4d7e1b87, tilt equation in 0ccde518, census primes in 83053b3a, open steps in da4aaa62,
   Lean companions in 32de7932 and 368a40a3, repeated sentences in beddb862 and da4aaa62.

In [KNOWN_THEOREMS](../../statements/KNOWN_THEOREMS.md) I corrected open questions 4 to 6. Question 6 contradicted the closed
order-four example listed above it, because it did not ask for the next radial equation. In
[OPEN_QUESTIONS](../../OPEN_QUESTIONS.md) 2.a the lines must be congruent as curves parametrized by
$\int|\mathbf B|\,d\ell$, not only as sets.

## Four judgement calls of the merge

1. **71397e8e stays superseded.** The graph replaces a statement that lost a hypothesis by the corrected one and marks the
   old one superseded, as with 5423d701 and 88a3983a. The checker does not allow a fact to supersede a refuted one. What
   misled was the unrestricted ACCEPTED evidence, now restricted.
2. **e8042d77: the M299 review supports the three steps.** Verdicts 4, 6 and 10 are ACCEPTED, with the rows derived again
   from a second exporter, and the review proposes this change. The entry states the limits (Laurent germs for two
   steps, fractional corrections for the third) and leaves the rest of the table a CLAIM.
3. **d26e56f8: yes, the entry had to change.** The M301 referee says that the axis part can be recorded as accepted in
   outline. It concerns labels that are not flat, which the question excludes. So it is a fact of its own and does not
   make the question partly answered.
4. **bd1da033: "proved" is right for an implication, but the title hid the condition.** References show only title and
   status. The new title carries (K), and the entry lists what remains.

## The list for the close

All corrections in the orchestrator's list ("For the round's close") are applied. Outside this review's reach,
[the dictionary](../../statements/qs_filling_rigidity.dictionary.md), line 53, still cites 71397e8e and should cite
[ce977e39](../../knowledge/graph/ce977e39.md).
