# M156: the composition (N) <= (T) without analyticity, with a C^k interface of its inputs

Round 17 candidate M153-a (`rounds/R17/LANES.md`), agreed with the user. The round's aim is a proof of (N)
[2f15dd88] that is understandable, simpler and ready to formalize. M147 wrote the top layer of that proof as one text,
`swarm/M147/composition.tex` (ACCEPTED). That text uses analyticity in about ten places, and its inputs (C1)-(C3),
(C5), (C6) are stated for analytic germs. M153 (`swarm/M153/scoping.tex` Sec. 5 item 4) proposed a top layer without
analyticity and without the tube primitive psi. Its referee accepted it in outline and asked for it to be written
into the composition, with the C^k interface of the inputs and an explicit k.

## The problem

**1. A new version of the composition, `swarm/M156/composition.tex`.** Do not edit M147's file.
- Theorem 1 and Corollary 2 of M147 for pairs of class C^k with an explicit k: B in C^k on a neighbourhood of Gamma,
  u in C^1 (on {W != 0}, u = grad F x grad G / W inherits the regularity of B).
- The top layer uses **no analyticity**: none of B, u, Gamma, P or Q; no analytic continuation; no theorem that
  solutions of analytic ODEs are analytic; no tube primitive psi. Allowed: C^k calculus, the inverse function theorem,
  uniqueness of C^1 solutions of an ODE with locally Lipschitz right-hand side, the Frenet frame of a closed C^3 curve
  with kappa > 0, Noetherianity of Lambda, and (if you keep the variety form of (C4)) the Nullstellensatz.
- (N) as stated in the graph (C^2 fields) as a corollary, through one cited classical input: a C^2 (indeed C^1) field
  with curl B = 0, div B = 0 is C^infinity (Weyl's lemma). Mark it as the only regularity input.
- Theorem 1(iii) (u Killing) needs analyticity: M126 Lemma 6.1(ii) determines chi from all its multipoles. Keep it for
  analytic pairs (harmonic implies analytic, cited) or move it to a remark. (N) does not use it.

**2. The C^k interface of the inputs.** Restate (C1)-(C3), (C5), (C6) for C^k data, with the value of k. For each,
say why its proof gives the C^k statement: which steps use which jets, and that nothing beyond finite jets (or the
function field of the orbit closure) is used. If a proof uses more, say exactly where, and what would repair it.
(C4) is algebraic. Keep it, or state it (and (C5), if its proof allows) in ideal form: no D-stable prime
I of Lambda containing the rows, with D != 0 on Frac(Lambda/I) and trdeg >= 2 (resp. = 1). The ideal form avoids
the Nullstellensatz and dim = trdeg. Any restated input that is not literally what its source proves is a new claim:
label it so.

**3. Three corrections to M147's text**, which the new version should carry:
- (C3)'s grade sentence (M147 l. 110-112) overstated the level-4/5 rows [c0286807]. They are now derived from the PDE
  by M145's Theorem (H), ACCEPTED (exact) with two engines. Cite that.
- §7 says the proof of Prop. 8 "gives [38754102]". M147's proof gives constant data on a subarc only. With
  M153's step (b) below, it gives the whole arc without analyticity. State which.
- Definiteness at one point of Gamma suffices: kappa > 0 on all of Gamma comes from the u-flow (closedness only), so
  Z_p != 0 and W(p) != 0 at that point. A C^1 witness u suffices. [aaa52484] claims this extension through X53 v4.

## What is known

**Where M147 uses analyticity or psi** (line numbers in `swarm/M147/composition.tex`):
- the C^2 hypothesis and psi (l. 42-56);
- Prop. 3(a) "B harmonic, hence analytic; Gamma an analytic curve" (l. 179); Prop. 3(b) u analytic (l. 173, 190-191);
  Prop. 3(c) W(p) = -Hess psi_p(Z_p, Z_p) (l. 198-205);
- Prop. 5(a) h, w analytic (l. 221); 5(b), 5(c) through psi (l. 240-248); 5(d) "a QS germ" (l. 250);
- Lemma 7, P analytic (l. 285);
- Prop. 8: "Q analytic, so Q != 0 on a subarc"; I prime because analytic functions on an interval form a domain
  (l. 308-312);
- Prop. 9: analytic arclength parametrization and Frenet frame, "constant on A, hence on Gamma" (l. 347-349);
- §6: Q~ analytic on Gamma; the strain of u by analytic continuation (l. 365-370);
- the inputs: "QS germ" (l. 85; analytic by definition) and "analytic data" in (C3) (l. 112).

**M153's restatement** (scoping Sec. 5 item 4, l. 820-845). Accepted in outline by its referee, who re-derived (a)
and (b) line by line and checked the psi-free form in both uses of ellipticity (`swarm/M153/REVIEW.md` verdict 6):
- (a) *The prime without analyticity.* For subarcs J of an arc with Q != 0, let I_J = {f in Lambda : f o P = 0 on J}.
  Lambda is Noetherian, so some I_J is maximal among them. Then I_J' = I_J for every subarc J' of J, and I_J is prime:
  if fg in I_J and f o P(s_0) != 0, then g o P = 0 near s_0. D-stability needs only P in C^1 and P' = D(P). If trdeg
  Frac(Lambda/I_J) = 0, every coordinate of P takes finitely many values on J, so P is constant there.
- (b) *Global constancy without continuation.* If P = P* on a subarc, then D(P*) = 0. The set of s in Gamma with
  Q(s) != 0 and P = P* near s is open; it is closed because |Q| = |c*| > 0 passes to limits and D is locally Lipschitz
  near P* (t*c*d* != 0), so uniqueness applies. P is defined on all of {Q != 0}, being invariant under constant frame
  rotations. So either Q != 0 on all of Gamma and P = P* there, or Q = 0 on all of Gamma, and (C6) on overlapping
  arcs gives constant (t, a).
- *psi-free ellipticity.* alpha = (B x u).dx is a closed C^1 one-form vanishing on Gamma. At p in Gamma the form
  (v, w) -> <D_v(B x u)(p), w> is symmetric and equals Hess psi_p for any local primitive. Ellipticity is its
  definiteness on Pi_p. M147's Prop. 3(c) (G = alpha(Z)) and Prop. 5(b), (c) (D alpha_p = diag(h_F, -1)/w_0 pulled
  back) go through with alpha in place of d psi.

**The inputs in jet form.**
- (C1), (C2) and the derivation part of (C3) are M145's Theorem (H), (H') (`swarm/M145/hierarchy.md`), ACCEPTED
  (exact). (H) is stated for any harmonic chi along an arc with formal profile series h, w, and its proof works at
  finite fibre degree (§1-4). Its Corollary (ACCEPTED) carries the four genuine rows H03, W12, W21, H22 to all eight
  rows in C(S) for D-invariant S; the same argument works in Frac(Lambda/I) for a D-stable prime I.
- The field D and the Laurent property of (C3) are algebraic: X88 `proof.md` §1, M147 `brief/first_test.py`.
- (C5) [c398917b] (X75 `result.md`): on the compact normalization of the orbit closure a nonconstant k has a pole;
  X73's pole table (`swarm/X73/curvature_ends.md`) and X75's three exclusions are statements about places of that
  function field (the holomorphic expansions in X75 `arclength.md` are at places of the complex curve). Then the
  constant-curvature theorem [90f798f4] (`swarm/X73/constant_curvature.md`) argues on a subarc where u != 0 and on
  the algebraic function field. The brief writer's reading found no use of analyticity of the real data. Check it.
- (C6) [8af2d63b] (`swarm/X73/zero_quadrupole.md`): "suppose k moves"; the orbit (k, r) is then Zariski dense in
  the conic r^2 = h k^2 + E k + delta^2/4 or in one of its lines. On a subarc with k' != 0 this needs no analyticity.

**First test (this brief, internally checked):** `swarm/M156/brief/jet_orders.py`, transcript `jet_orders.txt`
(seconds). It reads the row files M145 matches (`swarm/X64/lane/polys/C3.txt`, `swarm/X73/brief/res_L45.json`) and
prints the highest derivative of Q, Qb in each row:

| rows | highest Q-jet | constants |
|---|---|---|
| C3 | Q'' | h_F, h_FF, omega_F, omega_G |
| W11 | Q''' | up to l_GG |
| H03, H12, H21, H30 | Q^(4) | up to h_FFF |
| W12, W21, H22 (genuine) | Q^(5) | up to h_FFFF, m_GGG |
| H04, H13, H31, H40 | Q^(6) | up to h_FFFF, m_GGG |

K, g enter without derivatives (their derivatives are replaced by (L2)). Regularity for B in C^k (brief writer's
count, to be checked): gamma in C^(k+1); the Bishop frame in C^k; K in C^(k-1); the j-th fibre Taylor coefficient of
chi in C^(k+1-j), so Q in C^(k-1); F in C^k, G in C^(k-1), H, W in C^(k-2); the flow box (chi, F, G) in C^(k-1); so
h, w in C^(k-2).
- Read classically, the eight rows need Q in C^6, so **k = 7**. h in C^4 (h_FFFF, and the degree-4 Taylor polynomial in
  R_4) needs k >= 6.
- With the genuine rows and M145's Corollary, Q in C^5 suffices: k = 6.
- Observation (unchecked): on an arc with Q != 0, C3 and W11 (Q''' at most) give P' = D(P) with P in C^1. Then P is
  C^infinity, by induction on P' = D o P, and so are Q, K, g. So the Q-orders do not bind there, and **k = 6** may
  suffice for all eight rows. The binding counts would be the fibre degree 4 of R_4 and h in C^4.
- M153 had guessed k of about 8-10.

## What is wanted

Files in `swarm/M156/`:
- `composition.tex` (build it with `latexmk -pdf` to check; `*.pdf` is gitignored, so say that the PDF is a build
  product).
- A written count for k, reproducible: a short script, or `brief/jet_orders.py` extended, if the count uses the
  files.
- `result.md`: the value of k and its count; each restated input with its justification and grade; the list of
  analyticity uses removed and those kept (Theorem 1(iii)); proposed graph text (an evidence note for [2f15dd88] and
  [aaa52484]; a C^k scope note for [38754102]); anything in M147 or M153 the text corrects.
- `NOTES.md`, as `rules/LANE.md` asks.

**If it works.** (N) holds for C^k pairs, with k explicit, by a top layer that uses no analyticity. C^2 needs only
Weyl's lemma on top. This fixes the statement of M153's first formalization milestone M1 (the top layer with (C1)-(C6)
as axioms), and answers M153's open question 1 (which k; whether the inputs use more than finite jets). It changes no
mathematics about equilibria: harmonic fields are analytic anyway. A counterexample to (N) could still live only where
it could before, in an error inside (C1)-(C6), plus the new C^k bookkeeping and the cited Weyl lemma.

**If it fails.** Some input uses analyticity of the solution data beyond finite jets: name the step. A formal proof
then needs harmonic analyticity or analytic ODE theory there, or that input needs a new proof.

The route and the shape of the text are yours. The text may get shorter: for instance, (b) may make the
separate Q = 0 / Q != 0 case split of Prop. 8 and the subarc bookkeeping of Prop. 9 unnecessary. Do not re-referee
the inputs; check only what the C^k restatement needs. No Lean this round (the user, 7 Dec).

## Setup

- In the repository. Claude Opus, effort xhigh. A reading and writing lane.
- Time limit 2 h, from 2026-12-07 08:48 (orchestrator, at launch).
- Cores 12-13 (`swarm/.state/M156.cores`); memory 1 GB. Run everything through `swarm/sw run M156 ...`.
- The cluster is available. It is not expected to be needed.

## Reading

- `rules/LANE.md`, `rules/COMMON.md`.
- `swarm/M147/composition.tex`, all of it (the base text).
- `swarm/M153/scoping.tex` Sec. 5 item 4 (l. 820-845).
- `swarm/M145/hierarchy.md`: Theorem (H), (H'), §1-4, Lemma B, the Corollary in §5.
- `swarm/X88/proof.md` §1 (the field from C3 and W11).
- (C5): `swarm/X75/result.md` (main result and table), `swarm/X73/curvature_ends.md` (theorem statement),
  `swarm/X73/constant_curvature.md`. (C6): `swarm/X73/zero_quadrupole.md`.
- (C7): `swarm/M126/lane/result.md` Lemma 6.1 (l. 519-550).
- Graph: [2f15dd88], [aaa52484], [a282cf5c], [c398917b], [90f798f4], [8af2d63b], [38754102]
  (`swarm/sw facts show <id>`).
