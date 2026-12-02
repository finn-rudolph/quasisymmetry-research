Last updated 2026-12-02 by the panelist fable (Claude Fable 5.2)

# Strategy panel, round 14: proposal of fable

Evidence words: **[checked]** = I ran it today (Sec. 5); **[read]** = from a refereed file or a graph fact;
**[expect]** = my judgement, not checked.

## 1. Diagnosis

**One statement, two finite forms, the same hole.** Everything the project has proved or wants is the rigidity
statement "a quasisymmetric vacuum germ is Killing". It has two finite forms. On the jet route it is (AX): stage-10
jets at a crossing, three parameters and a large jet space. On the axis it is (R4) [da2ce361]: nine states, seven
constants and W. Both are decided generically and on thin families, and in both the remaining set is not tied to any
field. If CERT21D passes, Theorem 1 holds for every field with one crossing outside a set of crossing data of
dimension at most 2 that has no known equation ([30948700], notes) [read]. That is a theorem with an exceptional set,
and more lines do not shrink it.

**The critic is right, and the objection also hits the R14 test.** Job S keeps W free but fixes the five symmetric
constants at random. A non-Killing component of the level-4 variety is cut out by infinitely many equations, so
nothing makes it dominate the constants; by the count it should be thin, over special constants. A random constant
point tests only the least likely kind of counterexample. X64's referee says this himself ("generic (R4) ... off an
unknown exceptional set") [read].

Three points I add to the critique.

1. **(N) cannot be a sign theorem.** On the periodic cylinder R^2 x S^1 it is false: a helically symmetric vacuum
   field with an elliptic helical axis, taken modulo one pitch, is an exact QS vacuum field with a closed elliptic
   axis (the elliptic helices of M126 Thm 5 and Cor. 3.1; X64's control datum has h_F = -4/5) [read; the quotient
   remark is mine]. The cylinder has the same local geometry as R^3. So a proof of (N) must see that the axis closes
   in R^3, and every sign theorem of round 13 does it the same way: through (LM) or X65's closure moments, at the
   corner where they force W -> 0. Away from that corner the only known reason for h_F >= 0 is "u is Killing, and a
   closed Killing orbit is a circle". The target behind (N) is rigidity; the sign is the last line.
2. **Rigidity is a high-order fact.** Non-symmetric jets exist up to order 9 (guide, Sec. 1 item 4), level 2 is a
   free curve and levels <= 3 depend on an arbitrary function (M126 Thm 3, 4) [read]. So no identity of second order
   (Bochner, a maximum principle for psi, averaging) can prove it; X65's insufficiency theorem shows this for the
   scalar ones [read]. "Geometry first" then has two honest forms: a global argument that uses closure, which so far
   gives only the W -> 0 corner, or a structural argument about an overdetermined system. X62 was the second kind.
3. **What X62 did was an argument at infinity.** Its dimension theorem takes a place at infinity of the function
   field of one orbit and shows that the derivation disagrees with the ODE there (`swarm/X62/REVIEW.md`, Tools)
   [read]. It needs no bound and no generic constant, because the algebraic closure of a non-stationary orbit is
   never compact. The critic's sentence "even an indirect passage from the limit still needs a uniform bound" is true
   for limits of solutions. It is not true for the asymptotics of one solution in the complex domain. This is the
   one tool in the project that reaches every solution at every constant, and it has been used only in a limit
   system.

## 2. Proposals, ranked

### P1. Rigidity at infinity: (R4) for all constants and all W by X62's method

**Question.** Let Z be the Zariski closure, over C, of a non-stationary orbit of M126's level-4 flow X [7f4c1a9f] in
X64's phase-quotient coordinates, at fixed constants and fixed W != 0. Z is X-invariant, lies in
V = {X^k Xi_4 = 0, k >= 1}, and has positive dimension, so it reaches the boundary of the chart (infinity, K = 0 or
Q = 0). In which asymptotic regimes can it do so, and can Xi_4 stay constant in any of them?

**Why it matters.** If no regime is possible, V is finite at each (constants, W). Its points are then equilibria of
the quotient flow, which are the Killing germs (X64 review v3). That is (R4) over C for every constant and every W,
hence (N), (N_sigma) and the conclusions of Theorems 1, G and G* without their finite inputs (M126 Cor. 3.1 and
Thm 6 for Q = 0) [read for the implications]. It is the smallest statement in the project that implies them.

**Mechanism.** Compactness in place of elimination. The Killing points sit in the bounded part of phase space (12
points at X64's sample). A non-Killing solution cannot stay there: continued to complex s it has a singularity, or
it grows as Im s -> +-infinity. Near such a place the solution follows a dominant balance of X, a weighted-homogeneous
leading system, and "Xi_4 is constant" is infinitely many conditions on a Puiseux family with at most six free
constants. In algebraic terms: for each weight w in the tropical variety of Z, the initial variety in_w(Z) is
invariant under the leading field in_w(X) and lies in the zero set of the leading parts of the X^k Xi_4. The
constants enter the leading systems only through finitely many coefficients, so the result comes with its own
exceptional set as explicit equations in the constants. The leading systems are limit systems with a meaning: axis
straightening (K -> 0), quadrupole-free (Q -> 0, Thm 6), and, I expect, M126's scaling (S), the degenerate-axis
system. Under pure dilation at fixed constants the rescaled a_F and a_G tend to 0, which is the sector X62 closed,
but the rescaled eta does not stay bounded, so the identification has to be computed [expect].

**The critic's test.**
- Full success: every QS vacuum germ with W != 0 on the axis is Killing. A counterexample to the original problem
  can then live only with pressure, on axes with W = 0 (Theorem B), or in weak quasisymmetry. For pressure we would
  have a method of the same shape.
- Partial success: a finite list of regimes, each with its leading system and the conditions on the constants under
  which it survives. Then a non-Killing level-4 germ must be asymptotic to one of them. That is a statement about
  the place where a counterexample lives, valid for all constants, which no lane so far has given.
- A regime on which Xi_4 stays constant to all computed orders is a formal non-Killing family: the first concrete
  candidate, to be tested at level 5 and for real points.

**First lane (4 h, Fable or astra, workstation).** Input: `swarm/X64/lane/r4_mod.py` (ACCEPTED export), the flow
formulas of `swarm/X64/lane/result.md` l. 13-25, X62's tool.
1. One hour, gate: choose coordinates adapted to the two torus actions (frame rotation, dilation with weighted
   constants). List the dominant balances of X with the constants and W symbolic. If there are more than about
   twelve principal balances, stop; the list is the result.
2. For each balance: the resonances and the Puiseux family; impose Xi_4 = const order by order. Record which
   constants each step divides by.
3. Match the leading systems with the known limits (scaling (S), `statements/degenerate_axis.md`, Thm 6).
Success teaches which regimes are dead for all constants. Failure of the gate teaches that level 4 has too many ends
in these variables, and names them.

**Main risk.** It becomes a case list. My check (Sec. 5) shows that leading orders alone do not finish: of 240
sampled directions, 106 are excluded by the leading parts of N_1..N_8 and 112 are consistent at leading order. The
simplest consistent one is kappa -> 0 with |Q|^2 -> a constant: the leading parts of N_1..N_4 are binomials with the
same root [checked]. Such regimes need the dynamical step (invariance under in_w(X), then next orders), as in X62.
The gate is there to stop the lane before patchwork.

### P2. Search the whole space once: a census with the constants and W as unknowns

**Question.** In the stellarator-symmetric problem, the set of symmetry points of all level-<=4 solutions is
V_sigma inside Fix x {symmetric constants}: 4 + 5 coordinates (X64 review, Feasibility), 8 after the dilation (my
count). Over F_p, for p = 13, 17, 19, 23: is every point of V_sigma(F_p) Killing?

**Why it matters.** (R4_sigma) for all symmetric constants implies (N_sigma) directly, with no Lemma F and no (AX).
It is a far smaller finite statement than (AX), and this census is the only cheap test of it that has no exceptional
set of constants or of W by construction.

**Mechanism.** Enumerate all p^8 points (8e8, 7e9, 1.7e10, 7.8e10); filter by N_2, N_4, ... on grids as in X64's
`rational_r4.py`, which did 5.5e9 points in 205 s at fixed constants; evaluate further conditions at the survivors
until the random-model count is far below 1; classify survivors by the Killing formulas. Cost with the constants on
the grid: hours on the workstation [expect, not measured].

**The critic's test.** If only Killing points appear at four primes: a counterexample would have to lie on a
component without rational points at all four, which is unlikely for a component of positive dimension and roughly a
coin flip per prime for isolated rigid germs (X64 review, "How weak the census is"), or in bad characteristic. That
is a quantified statement about every constant and every W. It is evidence (CLAIM), not proof. A non-Killing
survivor is a candidate: lift it, then test level 5.

**First lane (2-3 h, Claude in the repository).** Build the symmetric system with symbolic constants from
`swarm/X64/review/sym_fix.py`; positive control: the symmetric Killing points (length 20 at the referee's sample);
run p = 13 and 17, then 19 and 23 if time allows.

**Job S.** It is packaged (M128), so one run is worth its cost. Read it correctly: "only Killing points" excludes a
non-Killing component that dominates the five constants, nothing thinner. No second constant point.

**Main risk.** It proves nothing, and the non-symmetric problem (15 dimensions) is out of its reach. Only P1 reaches
that.

### P3. The pressure hierarchy to its first overdetermined level

**Question.** In M126's form (axis data, levels, constants of the profile functions): with pressure, which level is
the first overdetermined one, how many constants does it carry, and does Lemma 4.2 (higher multipoles algebraic)
survive?

**Why it matters.** The original problem has pressure. With pressure, closed non-planar axes pass third order
[e9ddaa30] and the two explicit families fail only at fifth [1c5c866f] [read]. So the place where a counterexample to
the original problem is most likely has no reduced form yet, and no vacuum method can be tested for transfer.

**Mechanism.** The same derivation as M126 Sec. 4-5 with J = -u - D B; M126's referee names the missing step (Tools,
first item).

**The critic's test.** Success proves nothing about existence. It gives the analogue of [7f4c1a9f] for the place the
vacuum theorems do not touch, and says whether P1 and P2 apply there.

**First lane (4 h, astra, independent).** Derive levels up to the first overdetermined one, check on the Solov'ev
field and on M23's two families, state the reduced problem. **Risk:** the first overdetermined level is 6 or higher
and the reduced system is too large to state usefully; the lane then reports the count and stops.

## 3. What to stop or deprioritise

- **More certificates on lines, planes and cones for (AX)(i)** (PLINE, PUNIV, cone_M60, FAMILIES resubmission). They
  cannot change the answer to the critic's test. Finish CERT21D and its two-checker run; then state Theorem 1 in the
  container form with its exceptional set, and stop.
- **Sign theorems at levels 2 and 3** (the X60 and X65 pattern, and other choices of form in X63's criterion). By
  Sec. 1 point 1 they live where W -> 0, and each is a neighbourhood that shrinks at the circle.
- **Eliminations at fixed constants or fixed W** beyond the one packaged Job S.
- **The degenerate-axis system as a limit route** (it needs the bound-free scaling step). Keep it only as a face at
  infinity inside P1, where no bound is needed.
- **The held lane "cokernel at infinity"**, (AX0), (AX_p) at stage 10, Theorem B's inputs: they improve certificates
  for statements whose exceptional sets are the problem.

## 4. The target

- **Central conjecture: rigidity at level 4 for all constants, over C** ((R4) in its strong form). It implies (N),
  (N_sigma) and Theorem 1's conclusion, it is local along the axis, and it uses positivity only in "a closed Killing
  orbit is a circle". If P1 produces a formal non-Killing family, the target becomes level 5 on that family, not the
  extension of a four-level trajectory to a field.
- **Fallback result:** Theorem 1 with an explicit exceptional set, after CERT21D. Worth writing down as it is.
- **The original problem:** not yet. P3 is the entry ticket; aim there once a vacuum method works for all constants.

## 5. Evidence

**Read.** `rounds/R14/critic.md`, `PROBLEM_STATEMENT.md`, `rounds/R13/RESULTS.md`, `reports/geometric.tex`, the
guide's Sec. 1-2, the graph index and the facts 30948700, da2ce361, 7f4c1a9f; `result.md` and `REVIEW.md` of X64 and
X65; the reviews of M126, X62 and X63 (summaries, open questions, next steps). Not read: `RESULTS_REVIEW.md` in
full, M127, X59-X61 in detail, the other panelists' files.

**Checked** (two runs of a few minutes, cores 12-15, under 2 GB, read-only use of `swarm/X64/lane/r4_mod.py`).
X64's constants (seed 64), p = 65537, coordinates (t, a, c, d, u, v, j), numerators N_k of X^k Xi_4. The scripts and
outputs are session files outside the repository, lost at a reboot unless the orchestrator copies them:
- `rounds/R14/strategy/fable_check/trop_scan.py`
- `rounds/R14/strategy/fable_check/scan_K10_box1.txt`
- `rounds/R14/strategy/fable_check/trop_init.py`
- `rounds/R14/strategy/fable_check/init_K8.txt`

Results:
- Supports: of the 2186 primitive weight vectors in {-1, 0, 1}^7, 1925 leave every N_k, k <= 10, with at least two
  leading terms. N_1 removes 126, N_2 another 135, N_3..N_10 none. So the regimes at infinity are fixed by X and Xi_4
  and do not multiply with the prolongation order; supports alone exclude almost nothing.
- Leading systems: for 240 of these directions (every eighth, ordered by size) I asked Singular whether the leading
  parts of N_1..N_8 generate the unit ideal on the torus: 106 yes (direction excluded), 112 no (consistent at leading
  order), 22 undecided in 4 s. Example of "no": weight -1 on t and +1 on u; the leading parts of N_1..N_4 are
  alpha_k cd + beta_k with one common root cd = 38853.
- These are box directions in one coordinate system at one constant point mod p. They show that the method has
  content and that leading orders do not finish it. They are not a classification.

**Expect.** That the regimes are few in good coordinates; that scaling (S) is one of them; the census cost in P2;
that a non-Killing component, if there is one, is thin over the constants.
