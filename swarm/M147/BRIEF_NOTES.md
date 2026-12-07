# M147 brief notes (brief writer, 6 Dec)

**Closest earlier work.**
- **M142** (Theorem 1 chain audit): composed "(T) at h_F != 0 => (N)" in nine steps (`swarm/M142/result.md`). Its
  referee graded every step ACCEPTED, re-derived steps 1, 2 and 9, and listed corrections (`swarm/M142/REVIEW.md`).
  This gave [aaa52484]. It is pointer-heavy and spread over two files; there is no readable text.
- **M143, M144** (reading checks): definiteness enters only through W != 0 and the sign of h_F. Closed axes with
  W h_F != 0 are Killing circles with h_F > 0 (M144 REVIEW verdict 3). Arcs give screw motions at both signs
  (M143 REVIEW verdict 2).
- **S2's proof map** proposed the prunings (`rounds/R17/N_proof_map/`, Sec. 5 item 2).

**What is new.** A self-contained text of the composition, and decisions on three prunings. The mathematics does
not change. The stronger statement and the corrections come from earlier lanes.

**First test** (`brief/first_test.py`, `brief/first_test.txt`, under 2 s, internally checked):
- **Pruning (a): the guard is not needed in the composition.** X88's raw-row engine reran identically, and the new
  assertion holds: the field D and the eight rows are Laurent polynomials in t, c, d, with no other denominator.
  So the closure of a germ orbit on K Kb Q Qb != 0 satisfies the rows with no slope guard. The composition needs
  neither the guard nor the recovery of s6. The remaining question is whether (T) needs them internally, where
  the root of X83 and [0e11e0c0] are phrased with "Phi constant".
- **Endgame and stronger form: one line.** M142's interface check (`review/interfaces.py`) ran for the first time.
  The flux sign holds, and so does omega a' + 2 omega tau/kappa^2 = omega^2 |z|^2 - h_F with Im z = 1/kappa^2. On a
  closed axis (a' = 0, tau = 0) this gives h_F > 0, so the stronger form's endgame costs one line.
- **Pruning (b): separable at file level** (reading). X75 `alt1.md` splits off h_F != 0 at its first line;
  `alt2.md` and `alt3.md` keep h_F free.

**Likely failure point.**
- **Accounting for [d5aef20e] inside (T).** Removing s6 from the composition is safe. Removing [d5aef20e] from
  (N)'s dependency set is safe only if no surface node uses Phi (the recovered constants) beyond the rows. The lane
  should settle this from the node roots. If it cannot within the time limit, it should state the question, not
  re-referee.
- **Length and time.** M142's steps are about 1550 dense words. A readable version with definitions is about
  3000-3500 words, so 5-6 pages. Two hours suffice for that, but not for side reading.

**Recommendation: launch.** It is cheap, the user asked for it, and S2-6 (formalization) needs it. Changes against
the problem as given:
1. **Model.** Claude Opus, not Fable (the user's change).
2. **Pruning (a) split in two.** The composition part is settled by the first test. The open part is moved to
   (T)'s interface, with a stop rule.
3. **D and the rows from the raw rows.** The text may define them by X88 Sec. 1. X88 REVIEW verdict 7 has a
   coefficientwise second derivation matching M126/X64, so [7f4c1a9f] can leave the composition. This also
   corrects S2's soft spot "[7f4c1a9f] has a single symbolic engine". Relevant to M145.
4. **No dilation or sign discussion.** The composition needs none, because (T) is stated at unnormalized complex
   constants.
5. **Stronger form recommended,** with what it leaves open named: (D) at h_F = 0, and W = 0.
6. **Pruning (b) is for the text only.** The graph keeps [c398917b]'s h_F = 0 branch, because M144 REVIEW
   verdict 5 uses it for (D).
