# M156 brief notes (brief writer, 7 Dec)

**Closest earlier work.**
- **M147** wrote the composition (N) <= (T) at h_F != 0 as a 7-page text, `swarm/M147/composition.tex`. Its referee
  ACCEPTED it, listed three text fixes (Errors 1-3), and made "(T) at h_F = 0 => (D)" an accepted implication. The
  text uses analyticity in about ten places (listed in the brief), and its inputs are stated for analytic germs.
- **M153** (formalization scoping), finding 3: the prime from a maximal subarc ideal, global constancy from ODE
  uniqueness at the zero P* of D, and psi-free ellipticity (`swarm/M153/scoping.tex` Sec. 5 item 4). Its referee
  accepted this in outline, verdict 6. Two things were missing: the C^k restatement of (C1)-(C3), (C5), (C6), and the
  value of k (open question 1). M153 guessed k of about 8-10.
- **M145** (`swarm/M145/hierarchy.md`, ACCEPTED exact): Theorem (H) derives levels 2-5 from the PDE for any harmonic
  chi with formal profile series, at finite fibre degree. This is already the jet form of (C1), (C2) and of (C3)'s
  rows. Neither M153 nor its referee used it for the C^k question.

**What is new.** Writing M153's restatement into the composition, and the C^k interface of the inputs with an
explicit k. No new mathematics about equilibria: a harmonic field is analytic anyway. The value is a top layer whose
only regularity input is Weyl's lemma, and a fixed statement for M153's milestone M1.

**First test** (`brief/jet_orders.py`, `brief/jet_orders.txt`, seconds; internally checked):
- **Measured.** The highest Q-derivative in the rows is Q'' in C3, Q''' in W11, Q^(4) in H03..H30, Q^(5) in W12, W21
  and H22, and Q^(6) in H04, H13, H31, H40. The profile constants go up to h_FFFF and third derivatives of
  L = log(w/w_0). K and g appear without derivatives.
- **What it gives for k** (hand count, unchecked):
  - B in C^k gives Q in C^(k-1) and h, w in C^(k-2).
  - The eight rows read classically need k = 7.
  - The four genuine rows (M145 (H') and its Corollary) need k = 6.
  - h in C^4 needs k >= 6.
  - On arcs with Q != 0, P' = D(P) with P in C^1 makes P, Q, K, g smooth (bootstrap, no analyticity), so k = 6
    likely suffices there for all eight rows.
  - So k is 6 or 7, not 8-10.
- **Reading spot check** of (C5) and (C6):
  - X75 and X73's pole table argue at places of the orbit closure's function field. Their holomorphic expansions are
    on the complex curve, not on the real data.
  - The constant-curvature theorem and `zero_quadrupole.md` argue on subarcs ("x moves", "k moves") and by Zariski
    density.
  - I found no use of analyticity of the real solution.
- **(C7) cannot be made C^k.** M126 Lemma 6.1(ii) determines chi from all its multipoles. This is expected: (N) does
  not use (C7).

**Likely failure point.**
- **The explicit count of k through M145's induction.** The step c_n' = D c_n^* differentiates the identity
  c_n = c_n^*. Here c_4^* contains Q''', and H_4 contains c_4''', which is where Q^(6) comes from. A wrong count would
  give a wrong k, not a gap: a larger k still works.
- **The breadth of (C5)'s proof chain.** It is X75 plus X73's pole table plus constant curvature. Two hours allow
  checking how each uses the orbit, not re-reading every step. The brief says not to re-referee.
- **Mathematical risk is low.** M153's referee re-derived (a) and (b).

**Recommendation: launch.** It is cheap (2 h, 2 cores), the user agreed to it, and it closes M153's open question 1.
Its payoff is the human text and a later formalization. With no Lean this round, that payoff is deferred.

Changes against the problem as given:
1. **M145's Theorem (H)/(H') named as the C^k source for (C1)-(C3).** It is ACCEPTED and already in jet form, so
   "restating the inputs" for (C1)-(C3) is mostly a regularity count.
2. **k is 6 or 7, from the first test.** M153 had guessed about 10. The brief asks for a reproducible count.
3. **M147 REVIEW Errors 1-3 carried into the new version**, stated as content:
   - (C3)'s grade, now M145;
   - [38754102] on the whole arc;
   - definiteness at one point, with a C^1 witness.
4. **Theorem 1(iii) explicitly kept analytic,** or moved to a remark.
5. **Optional ideal form of (C4)/(C5),** from M153 REVIEW Tools. It avoids the Nullstellensatz and dim = trdeg.
