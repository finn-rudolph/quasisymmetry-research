# M189 · referee verdict on the first test

Reviewed: [BRIEF_NOTES.md](BRIEF_NOTES.md) §§1–5, [brief/p5_analytic.py](brief/p5_analytic.py) and its
[output](brief/p5_analytic.txt), against [X154 circle.md](../X154/circle.md), [X154 REVIEW §1](../X154/REVIEW.md#L59),
[M180 proof §4](../M180/proof.md#L206), [S6 §res](../../rounds/R22/strategy/strategy.tex#L648) and the graph entries
named below. This is a lane's own review, so every grade here is "internally checked", not independent.

## Verdict

**The analytic last step, §3(c): correct. ACCEPT as a CLAIM after three repairs, none of which changes the
conclusion.** Given a circular axis and a real-analytic field, one rotation preserves the field and every supplied
torus, in all ranks, with resonance, flat labels and constant pressure. I re-derived every line. The repaired proof
is written in full in [proof.md](proof.md) and needs only [5a3f3149](../../knowledge/graph/5a3f3149.md) and
[b018fce0](../../knowledge/graph/b018fce0.md) as outside inputs.

**The assessment of circularity, §3(a)–(b): correct in its narrow form, overstated as written.** The exact check
(b) is right but nearly empty. Statement (a) holds for proofs made of local jet identities on an axis arc. It is
undecided once closure of the axis is used, and it is not a statement about all methods.

**One claim of §2 is wrong in its conclusion: "Groups 3 and 4 (141 pages): no effect".** The notes observe that a
nonzero defect forces every field line of $U$ to close, and then dismiss it. Read the other way it says: if one
field line of an analytic filling is not closed, the defect vanishes identically, the remainder $H$ is zero, and
the whole transport analysis (X162 links 7–11; overview group 4 except X87's two files, about 77 pages) is not
needed ([proof.md §5.2](proof.md)). The level-six test of group 3 is indeed unaffected.

**No circular use of Question 1.** Details in the last section.

## §3(c), step by step

| Step | Verdict |
|---|---|
| 1, resonant case | **Correct, one wording error, and simpler than written.** "$B$ is bounded on $U$" is false in general ($U$ is open); what is used is continuity of $B$ at a point of $\ell'\cap U$. Better: if $a=0$ on an open interval then $G=B\cdot\nabla F$ vanishes on an open set, hence on $U$, and then $a=0$ on *every* torus (otherwise $B$ and $K$ span a torus on which $F$ would be constant). So [b018fce0](../../knowledge/graph/b018fce0.md) applies to the whole filling at once. No continuation, no boundedness argument and **no circle hypothesis** are needed in this branch: the circle is a conclusion. |
| 2, field symmetry | **Correct.** $K-R$ flat on $\Gamma$ gives $[R,B]=-[K-R,B]$ flat on $\Gamma$, and $[R,B]$ is analytic on the connected $U$. The pressure line is right (use $\Gamma$ as the closed $R$-orbit). The input "X154 item 1" is sound: I rebuilt its equations (81)–(83) from the Lie derivative of the metric and checked them exactly in three ways ([checks/](checks/): the identities, the same with generic higher-order terms, and the whole induction step as one linear system; all PASS). Its density assumption on $d\Psi\ne0$ is not needed: $\mathcal L_K B^\flat=-h\,d\Psi$ and $Bh=0$ hold on all of $U$. |
| 3, every given torus | **Correct with two gaps to fill.** (i) The appeal to M180 item 6 is legitimate but heavy and avoidable. Direct replacement: if $dF\wedge dG\equiv0$, then near $\Gamma$ (where $dF\ne0$) $F$ along any field line solves a scalar autonomous equation, so it is constant or strictly monotone; field lines on a torus are recurrent, so it is constant; thus $G\equiv0$, which is the resonant branch. (ii) "$K$ is nowhere zero, so $\ell\cap U=\emptyset$" needs one line: $R=fK$ and $\operatorname{div}R=\operatorname{div}K=0$ give $Kf=0$, so a zero of $R$ would put a whole closed $K$-orbit inside the line $\ell$. The period argument for $f=\pm1$ and the linking argument for $(M,N)=\pm(1,0)$ are right. |
| "What this separates" | **Correct, and the density hypothesis can be dropped.** As stated, the one-torus form needs $\{dF\wedge dG\ne0\}$ dense *in that torus*. In fact $dF\wedge dG\not\equiv0$ on the domain suffices: a piece of the torus inside the zero set lies over a curve in the $(\rho,z)$ half-plane and is therefore a piece of a surface of revolution ([proof.md, Corollary D](proof.md)). The remark that a symmetric closed-line field can carry non-symmetric invariant tori is plausible and matches the caveat in [M180 REVIEW](../M180/REVIEW.md#L106); no example is given and nothing depends on it. |

**Length.** "About one page" undercounts. The step still needs the formal-rotation lemma (X154 circle.md, two
pages) and the resonant lemma (S6 §res, a page and a half). The honest count is four to five pages replacing 46,
with X154 items 2–7, X155 and [22ddbfcd](../../knowledge/graph/22ddbfcd.md) no longer needed.

## §3(a)–(b): what the P5 calculation does and does not show

**The script.** Reproduced: exit 0, output identical to the stored record. It verifies that
$K=A+\sqrt{A^2-1}\cos 2n(s-s_0)$ solves two ordinary differential equations and is positive and nonconstant for
$A>1$. That this curvature is real analytic is evident from the formula. The script does **not** check a P5 row, a
completion of the jets, or closure. The statement "real-analytic non-circular axis data pass all of P5" rests
entirely on the accepted classification [3a5e47e5](../../knowledge/graph/3a5e47e5.md) and on the M185 families, not
on this run. The word "closable" should read "not excluded from closing": closure of these arcs is the open question
[b99627ae](../../knowledge/graph/b99627ae.md).

**Three statements that the notes merge.**

1. **Local analytic arcs. True.** The level-five rows on an arc of the axis do not force constant curvature, and the
   surviving arcs have analytic data. This is close to a tautology: the rows are identities among finitely many
   transverse Taylor coefficients, and an analytic field supplies the same coefficients as a smooth one. So a proof
   that consists of jet identities on an arc needs level six in either class.
2. **Global closure. Undecided.** Whether a moving P5 arc can close into an embedded curve is open. A proof at level
   five that uses closure is therefore not excluded, for smooth or analytic fields alike. Analyticity gives no
   evident help with it, since the P5 geometry is explicit.
3. **All possible methods. Not established, and the supporting sentence is wrong as a principle.** "A proof that
   avoids jets would also work for smooth fields" fails for the last step itself and for M180's shell theorem, whose
   smooth analogue is false ([5a842a33](../../knowledge/graph/5a842a33.md)). Analyticity supplies tools with no
   smooth counterpart: the identity theorem away from the axis, an analytic return map, and Łojasiewicz bounds.
   [proof.md §5](proof.md#5-what-analyticity-gives-toward-circularity) lists what these give. They remove
   branches (resonant bands, flat primitive, flat remainder) and confine the transport cases to fields with all
   lines closed. I found no reduction of the level-six test with zero remainder. That is a report of a search, not
   an impossibility claim.

**§2 of the notes.** "With analytic $B$, a nonzero defect forces one rational transform on the whole filling" is
right ([M180 Lemma 3.2](../M180/proof.md#L163) gives the continuation). The inference "that gives no contradiction,
so no effect" loses the useful half: the transport cases are confined to fields all of whose lines close with
$\iota-N\in\mathbb Z\cup\frac12\mathbb Z\cup\frac13\mathbb Z$. "Group 2: it removes only the flat-residual
subcase" is right in substance, with one addition: in ranks zero and one the defect is identically zero for analytic
fields (proof.md §5.2(c)), which removes the flat error terms those proofs carry.

## Dependencies and circularity

| Use | What it rests on | Circular? |
|---|---|---|
| X154 item 1 ([circle.md](../X154/circle.md)) | The action lemma [5a3f3149](../../knowledge/graph/5a3f3149.md) and the Cartan identity behind [a2d18233](../../knowledge/graph/a2d18233.md). Its opening paragraph also cites Q5 §3b and §5c for the resonant case, i.e. [b018fce0](../../knowledge/graph/b018fce0.md) and smooth propagation [22ddbfcd](../../knowledge/graph/22ddbfcd.md). | **No.** None of these depends on [9bf982ee](../../knowledge/graph/9bf982ee.md). The analytic proof takes the resonant case separately, so 22ddbfcd is not used at all. |
| Graph entry [809fb40f](../../knowledge/graph/809fb40f.md) | It bundles X154 items 1 and 2–7. Its dependencies 22ddbfcd and 6102a54e belong to items 2–7. | **No**, but cite item 1 or proof.md Lemma F, not the entry, to keep the smooth continuation out. |
| M180 item 6 | [M180 proof §4](../M180/proof.md#L206): Lemma 4.1, a winding argument on a disk, Lemma 3.2 and 5a3f3149. | **No.** §4 never invokes 9bf982ee. But M180's Theorem A and the entry [da88e81d](../../knowledge/graph/da88e81d.md) do, at proof.md lines 144, 286, 502 and 519. Citing "M180" loosely would be circular; citing §4 is not. Theorems A and B of the repaired proof do not use M180 at all. Its §5.2 uses only [M180 Lemma 3.2](../M180/proof.md#L163), a self-contained statement about analytic return maps. |
| [71397e8e](../../knowledge/graph/71397e8e.md) (X7 Lemma 2) | Used only for "two fields in $\ker dF\cap\ker dG$ are parallel", which is immediate. | **No.** Not needed as a citation. |
| Circularity of the axis | [X162 links 2–11](../X162/REVIEW.md#L17), unchanged, including the closure argument $\tau=0$. | This is the hypothesis of the last step, not a use of the conclusion. X162 links 12 and 13 (X154 items 1–7, X155, Q5 §§5c–d) are what the analytic step replaces; of these it keeps only X154 item 1, re-proved as Lemma F. |

## Recommendation of the notes

Agreed in part. The last step is worth adopting as the analytic form of the overview's §5. The claim that nothing
else is gained is too strong. The resonant branch needs no circle at all, the primitive cannot be flat, in the
definite case the action is itself analytic near the axis, and group 4 is needed only when every field line closes.
Rough length of the analytic theorem: about 126 pages when some line is not closed, about 205 when all close,
against 246. None of this shortens group 3, the level-six test with zero remainder.
