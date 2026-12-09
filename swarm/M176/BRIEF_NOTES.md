# M176 brief notes (brief writer, 9 Dec, from 17:44)

**Closest earlier work.**
- M153 (`swarm/M153/scoping.tex` §5 item 1, l. 781-800; NOTES l. 47): named the two steps (L-SURF, L-FUCHS) and
  proposed both restatements: [b400eeac] by a formal leaf and clause C; 5(b3) by a composition of places (X78
  `logarithmic_unbounded.md` l. 72-74, CLAIM). Neither was written.
- M154 (`swarm/M154/subwall.md`, [e7997b82], ACCEPTED exact): replaced 5(b3) at moving centre, all h_F (its l. 21-25;
  M154 REVIEW, Relation to the graph: "it replaces, at moving centre, the sub-square-root part of [0d12eb98] 5(b)").
  M154 `result.md` §2.4: entry II (the transverse case) needs only 2x_0² = h_F at a type-(ii) germ; the leaf step
  accepted in outline (M154 REVIEW verdict 6).
- X75 REVIEW addendum 2026-12-05: the analytic [b400eeac] proof read and ACCEPTED, with a note on its formal version.
- Round 18's strategy (S3) l. 85 already routed the surfaces through [e7997b82] in place of 5(b)'s sub-square-root
  interval.

**What is new.** Half of the problem is already solved: 5(b3) is not on (N)'s route. For (N), [1acb4528] and so
[0d12eb98] are used only at moving centre (M153 REVIEW l. 65-69), where [e7997b82] (algebraic: a 3x3 determinant)
replaces the Fuchs step. S4 (§1.3, §4.1, §4.6) and `plan.md` K4 carried "5(b3) still to restate" over from M153,
which predates M154's merge; `plan.md`'s closure misses [e7997b82] because the graph links it to [0d12eb98] only by
a note. What remains new: [b400eeac] written in place form with a complete proof, and the K4 statement sheet in the
Lean objects that exist today (M170's `TStarPrimes`, M174's `Places`, running).

**First test** (about 15 min of reading and one run, cores 2-3, under 1 GB).
1. Scan of the surface sources on (N)'s route (X84 `slope_projection.md`, `algebraic_centre.md`; X83 `wall.md`; X78
   `regular_center.md`, `logarithmic_unbounded.md` l. 1-37; M154 `subwall.md`; X73 `one_slope.md`; M164 `G_proof.md`;
   X75 `regular_position_prime.md`) for models, compactness, analytic or holomorphic objects, continuation,
   embeddings in C. Hits: only [b400eeac] (via X84 l. 7) and X78 l. 51-68 (5(b3), off the route). X75
   `regular_position_prime.md` says "a prime on a smooth model", but its hypotheses and proof are in the valuation
   ring and residue field; the smooth-point and "holomorphic root" sentences are in its threefold corollary, not on
   the surface route. X84 `algebraic_centre.md` l. 80 "embeds" is a field embedding into a residue field (algebraic).
2. `swarm/M176/brief/type_ii_check.py` (output `type_ii_check.txt`, sha256 8e15abf5…bd15d; 0.5 s): M154 §2.4's
   identity regenerated from `swarm/M146/attach/rows/` (the source of the frozen Lean data; `rows_chart.txt` sha256
   481d57c7…723d, `field.txt` 6d5aaf15…602a), not from M152's unhashed cache, with M152's series engine and only R_1
   evaluated. Result: [p^−4]R_1 = −60 v_1; at v_1 = 0, 2[p^0]Dv − [p^−3]R_1/12 + [p^0]Da = 2x_0² − h_F, free of δ
   and every other constant. So entry II at the generic (t, x)-prime is closed by the four-row data once the leaf
   (formal or analytic) is shown to be a type-(ii) germ with x_0 = X. Internally checked (same engine as M154's).
3. M174 (K2, running): its `CurveNoPoleII`, `PlaceCurve` are stated for places of trdeg-1 primes. A formal leaf of a
   surface is not a place of a curve, so the restated [b400eeac] will need the type-(ii) statements in germ form (a
   differential map into Laurent series over C or over the residue field). This is the one coordination point.

**Likely failure point.** Not the algebra of the formal leaf (the Taylor map of the saturated derivation is a ring
homomorphism O → κ[[τ]] by Leibniz, injective because π maps to τ times a unit). The delicate step is the transfer of
the type-(ii) normal form (pole classification or fan, then X75's arclength lemma without its last paragraph) to a
germ that need not lie on an algebraic curve and may have constants κ ⊋ C. The X75 referee read those steps as local;
nobody has written them for such a germ. Second risk, for the sheet only: K2's statements may be curve-only.

**Recommendation.** Launch, with the narrowed scope: 5(b3) is a check of the brief writer's reading (30 min at most),
[b400eeac] is the real work, and the K4 statement sheet is the deliverable that lets K4 start. It serves the round's
aim directly: without it K4 cannot be briefed. 3 h is enough; the cluster should not be needed. Changes against the
problem as given: (a) 5(b3) is reported as already designed away (by [e7997b82]) instead of restated; (b) [b400eeac]
is asked at least in the form (N) uses (entry II at the generic (t, x)-prime), general only if cheap; (c) the K4
statement sheet and the corrected node list (add [e7997b82]; [1acb4528] and [0d12eb98] at moving centre only; C8 and
5(a) out) are added, because "a form that can be formalized" means the statements K4 will write; (d) the lane flags
at once what K2 (M174, running) must state in germ form.

**For the orchestrator now.** M174 is writing the curve leaves today in curve form only. If K4 is to use them for
[b400eeac], a germ form of at least the type-(ii) statements (and of whatever supplies the type-(ii) normal form) is
needed: a C-algebra map ψ: ChartRing → k((p)) with ψ(J k) = 0 and ψ ∘ D = V · d/dp ∘ ψ, V ≠ 0, ord ψ(t) > 0. The
curve form then follows from `PlaceCurve`. Worth a line in M174's INBOX before it ends, or a K2 follow-up.
