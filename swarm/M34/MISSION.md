# M34: Lemma F at a crossing with W = 0 (the degenerate axis)

Claude lane (Fable, maximum effort). Protocol: `swarm/README.md`, all sections, with your ID M34. Your cores are 10-12
(`swarm/sw run M34 ...` pins them; Singular / msolve / julia from the shell with `taskset -c 10-12` and a `timeout`;
msolve never under `ulimit -v`, use an RSS watchdog like `swarm/M27/msrun.sh`). Memory: at most 2 GB per process (four
lanes share a 15 GB machine). Large computations go to the MIT cluster: a standalone job in `swarm/M34/cluster/` with a
README (commands from a clean checkout of branch swarm, expected answers, what each outcome means) and an ASK line on the
bulletin; the orchestrator submits it. The cluster is in maintenance until about 21:00 US Eastern on 17 Nov.

Parallel lanes in this round (read their bulletin lines; post at once anything that changes another lane's work):
M31 ((AX) exactly over Q), M32 ((AX) parts (i), (ii-a) by structure), M35 (the pressure line system and its Lemma F).

## Read

`reports/guide.tex` (the whole guide; Sections 5.5 (Lemma F), 5.6 (the degenerate axis), Appendix C and Question 3 of
Section 7 are your problem); `swarm/M27/theorem.md` in full (Lemma F, its proof by comparison with the symmetric family,
the scripts `fx1`-`fx7`, `lemmaF_check.sh`); `swarm/M25/theorem.md` (the line system and where it divides by W);
`swarm/M26/stellarator_vacuum.tex` (Theorem B = `thm:B`, the section "The case grad G = 0 along the line", Lemma rank,
the statements (S0), (R*)); `swarm/M22/theorem.md` (Proposition 6: at the crossing g = 2k(h - r), Q = diag(h - t, r - h),
and the rank of Q is constant along the axis, so W(x0) = 0 forces det Q = 0 on the whole axis); `swarm/M24/theorem.md`
(Theorem 2, Lemma S, Propositions R1, R2); `swarm/X29/result.md` and its (chi, u) exporter (also copied as
`swarm/M27/xu_point_s0.py`); `swarm/ORCH/referee_round3.md` sections M22, M24, M25, M26, M27.

## The question

Theorem 1 of the guide (elliptic axis) needs one pointwise statement (AX) at the crossing x0 of the axis with the
symmetry line, thanks to Lemma F, which needs k g != 0 at x0 (F' != 0, W != 0). The degenerate-axis theorem (guide
Theorem 5.10, M26 Theorem B) allows W(x0) = 0 and pays with FIVE finite statements (P_G), (U), (S), (S0), (R*), with
four parameters and isolated-point evidence. Lemma F fails there for two reasons: all its leading coefficients carry
g(x0), and in the chi-only form the pivot that slaves the higher Taylor functions c_{q+4} is proportional to g k (a + i),
so the line system itself degenerates where W = 0.

**Goal: an analogue of Lemma F at a crossing where g has a zero, and the pointwise statement it needs** (call it (AX0)),
so that the degenerate-axis theorem rests on one pointwise statement, as the elliptic one does.

## Steps (suggested)

1. **Set up the line system without dividing by W.** Work in the (chi, u) form (X29 / M22 exporter, M26's jets) where
   u is an unknown and nothing is divided by W, or derive a desingularised version of M25's system (multiply through by
   the pivot, or use different line functions). State exactly which equations hold on the line near x0 when g(x0) = 0.
2. **Simple zero first.** Assume g(x0) = 0, g'(x0) != 0, a(x0) = 0, k(x0) != 0 (note: a(x0) = 0 and g(x0) = 0 together
   mean r = h in the normal form). Compare a solution with the symmetric family with the same a(x) (and whatever else
   must match), expand the difference in X = x - x0, and compute the leading linear equations order by order, as in
   M27 Sec. 2 (exact, with the order j and all higher coefficients symbolic). Are the indicial factors again universal?
   At which order j can the induction start, and what does the pointwise statement (AX0) at x0 have to deliver?
3. **Then the other cases.** A zero of g of higher order at x0; g identically zero near x0 (then M24 / M26's Lemma S
   and (R*), (S0) take over: say exactly what remains). The goal is a theorem of the form "(AX0) [+ the existing exact
   facts] => the degenerate-axis theorem", with a dependency list.
4. **Test (AX0)** on slices mod p at two primes (stage 9-11; generators as in M27 `ax_sweep.sh` / `ax9_post.py`, adapted),
   and exactly over Q where cheap. Count parameters: how many does (AX0) have?

If the indicial analysis shows a genuine resonance (a parameter value where the exponents collide), that is where a
non-symmetric solution could branch off the symmetric family at a degenerate axis: examine it, and if it gives a real
non-symmetric jet that passes high stages, post it at once.

Whatever is decided only mod p is a CLAIM; a hand proof with exact machine inputs (as for Lemma F) is needed for LEMMA.
Final: `swarm/M34/result.md` (each claim with its evidence level), `swarm/M34/theorem.md` (statements and proofs, with a
regression script like `swarm/M27/lemmaF_check.sh`), `swarm/M34/NOTES.md` (status line at top). Jets are not fields: say
so where it matters.
