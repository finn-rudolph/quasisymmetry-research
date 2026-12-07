# M162 brief notes: the meaning of g = omega_F - 4 (S3-7)

Brief writer: Claude Opus 5.5, 7 Dec 2026, cores 4-7, 1 GB. Scripts and outputs: `swarm/M162/brief/`. All results
below are exact (sympy or flint over Q) and **internally checked**. None is refereed.

## Closest earlier work

- **S3** (`rounds/R18/strategy/strategy.tex` §3.1 item 3, `weights.txt` §5): in the chart's velocity grading the only
  constant at the top is omega_F, which enters through D_u's a^2 coefficient.
- **X88/M148 (K3) and M159 REVIEW verdict 1:** the velocity-top layer is t^nu cd f(a,u,v,eta,G).
- **M151 Result A** [4c382de0]: omega_F = 3 + (B20 + 3B2c)/etabar^2.
- **X89** open question 2 (faces at q). **M159 REVIEW** addendum A3-A5: nothing short is known for the omega_G and
  omega_F fields; at q no comparison was made.
- No earlier text observed that g + 4 = h_GG and k = h_GGG (the identities themselves are M126's/M145's (3)).

## What is new

1. **g and k are pure-G coefficients of h at the axis.** h_GG = 4 + g and h_GGG = k, so
   h(1,G) - 2G^2 = (g/2)G^2 + (k/6)G^3 + O(G^4).
2. **The model h = 2G^2/F.** Given (D) and h(F,0) = 0, it is equivalent to (F d_F + 2G d_G)L = 4, i.e.
   w = F^4 psi(G/F^2).
   - Along every field line it makes log|B| affine in Boozer time and 1/|B|^2 affine in B-flow time.
   - For any profile, on |B| = B0: (log|B|)_tautau = g (log|B|)_tau^2 + (2k/3)(log|B|)_tau^3 + ...
   - It is **not** a scaling class. Scaling-invariant profiles h = cG^2/F, w ~ F^(2c) realize every omega_F = 2c.
     This corrects S3's guess.
3. **Boozer form.**
   - g = (beta20 + 3 beta2c)/etabar^2, with beta = log|B|.
   - k = -3(B2s(B20 - 9B2c) + 4 etabar B33s)/(etabar^4 lambda). It does not involve iota's shear.
   - k = 0 for every stellarator-symmetric field.
4. **The 4 in C3 is geometric.** At Q = 0, [Z Zb]H_2 = 4|ga|^2 + (13/2)h_F|K|^2. Its |ga|^2 part is that of 2G_1^2,
   and -omega_F|ga|^2 is the profile's (1/2)h_GG G_1^2.
5. **(V), the velocity layers, raw rows with w0 fixed.**
   - Top layer: profile-free except C3's (4 - omega_F)|ga|^2.
   - Next layer: only omega_F, k, omega_G, l_GG, plus C3's h_F omega_G. l_FG occurs only through k.
   - So every occurrence of omega_F = 4 (X88's G, M148's Y and kappa, M146's kappa, the R16 survivor) has one
     source: C3's top coefficient (2*2 - h_GG)|ga|^2.

## First test

The task's test asked for the g^2 coefficient of C3 and its values on known families.

**What was run.**
- `brief/meaning.py` (seconds, `meaning.txt`, ALL OK). Five checks:
  - recursion (3);
  - the class h = 2G^2/F and the scaling weights;
  - the field-line identities;
  - a Boozer computation of h through third order and w through second order, fitted from H and from W
    independently; it reproduces M151 Result A and gives k;
  - C3's Q-free part from the file, with a hand h(F,G)_2.
- `brief/raw_top2.py` (`raw_top2.txt`, about 10 s): the velocity layers of C3 and the twelve level-4/5 raw rows,
  with K gb - Kb g = delta imposed.

**What it showed.**
- The |ga|^2 coefficient of C3 is K Kb (4 - omega_F) = K Kb (2*2 - h_GG).
- Helical fields do not single out g = 0. This is a reading, not computed: in the Garren-Boozer count B2c is a free
  input at second order, also for a helical axis, so omega_F takes every value there.
- In Boozer terms g is the beta_tau^2 coefficient above.

**Not done.**
- H_2 was not built in M145's engine. Item 4's split relies on the C3 file plus a hand h(F,G)_2.
- (V) was checked on the raw files only, not on the chart rows.
- Nothing was tested at q or at p_u, p_v.

## Likely failure point

The likely failure point is the lane's problem 2 (why q sees only (g, k)), for three reasons:
- The family at q is not flat, so any comparison must be relative to a (g,k)-model with the same non-flatness.
- The faces sit at weight 40, so a coordinate change has to be carried through high order.
- At the flat points p_u, p_v, M159 already found the omega_G and omega_F fields long (>= 5 monomial fields).

Expected outcome: a CLAIM-level statement (mod p, with control) or a clean negative. Problem 1 (the meaning) is
nearly done and cannot fail beyond a referee's correction.

## Recommendation

**Launch, reshaped; 3 h is enough.**

**How it serves the aim.** It gives X89-a a conceptual sentence for its case split, and it explains with one
coefficient the omega_F = 4 that R17 RESULTS Sec. 3 item 2 called unexplained. Problem 2 is the only route to "why
only (g, k)" at q. A negative answer there is also useful: the face independence is then a computed fact, and X89-a
says so.

**What the brief changed against the problem as given, and why.**
- (1) and (2) of the task are mostly answered by the first test, so the lane checks and writes them instead of
  searching. Moving them into "known" saves the lane's first hour.
- S3's "scaling-covariant" guess is refuted (item 2). The brief replaces it by the field-line class h = 2G^2/F.
- The stellarator-symmetry reading of k = 0 is added: it makes X89's k = 0 branch natural.
- (V) replaces "the a^2 term of C3" as the single source of omega_F - 4. It also sharpens task (4): the constants
  that must drop out at q are exactly omega_G, l_GG and h_F.
- Task (3) (fields at p_u, p_v) is demoted to optional. M159 already exhausted the cheap natural fields; it is worth
  revisiting only if problem 2 finds a natural field.
- "Derive P, Q by hand" is excluded: their coefficients have up to 25 digits.

**Note for the orchestrator.** S3's reading "omega_F - 4 has one source ... the level-3 row C3" (strategy.tex §3.1
item 3) is confirmed in the stronger form (V). Its phrase "the g^2 coefficient" should read "the |ga|^2 = ga gb
coefficient". In raw variables C3 has a g0 gb0 term, not g0^2. They agree at the velocity top, because
K gb = Kb g + delta.
