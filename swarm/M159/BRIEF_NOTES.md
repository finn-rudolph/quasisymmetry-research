# M159 brief notes: the radial model (S3-2)

Brief writer: Claude Opus 5.5, 7 Dec 2026, cores 4-7, 1 GB. **No `BRIEF.md` was written:** the first test speaks
against the lane as posed (`rules/BRIEF_REPO.md`, first section). Alternatives are at the end.

## Closest earlier work

- **X89, N = 0** [866bc8b6], ACCEPTED (`swarm/X89/proof.md` §3-5, `REVIEW.md` open questions 1-2). It has two
  universal symbolic steps:
  - the four-jet ranks at the conic branch points p_u, p_v (an echelon over Q(t,c,d, 13 profiles), with dims 17, 10,
    16, 17);
  - the faces at the collision point q (only k, resp. only g, survives).
- **S3**, `rounds/R18/strategy/strategy.tex` §3.1 items 2-3 and route 2, unrefereed (`weights.py`, `weights.txt`).
  It reads the radial grading as a filtration in which every constant has positive depth. In the velocity-top layer
  the profile enters only through G a^2, with G = (omega_F - 4)/(16tcd).
- **X88's velocity boundary** [beca9ab9]: two G-free conics at a = 0, and at a = 1 the pair of points
  3(U+V) = 4G, UV = 0.
- **M148**: its isolated directions (U,V) = (Y,0), (0,Y), with Y = (omega_F - 4)/(12tcd).
- **M160** (brief being written now): recomputes X89's jets with subsets of the rows. Its first test gets the same
  dims 17, 10, 16, 17 with 7 rows.

## What is new

Nothing new is proved. The problem asks for explanations and a smaller proof of an accepted result. The question
"where could a counterexample still live" does not arise.

## First test

All scripts and outputs are in `swarm/M159/brief/`. The rows come from `gen_rows.py`: X89's 24 generators from the
X88 referee's engine `own.py`, with the same sha256 as `swarm/X89/verify.txt`. Regenerate them with
`swarm/sw run M159 swarm/M159/brief/gen_rows.py <dir>`. Part 1 is exact and symbolic. The rest is computed mod
2^61-1 at random rational points, one or two seeds each, so it is CLAIM-level and internally checked.

1. **S3's two claims hold on X89's 24 generators** (`radial_jets.txt`, Part 1). This is a second check with other
   rows and other code, but it is unrefereed.
   - Depth 0 is profile-free and depth 1 is empty.
   - The first depths are hF, omG: 2; omF: 3; lGG: 4; hFF, lFG: 5; lFF, mGGG: 6; mFGG: 7; hFFF, mFFG: 8; mFFF: 9;
     hFFFF: 11.
   - The h^0 layer contains no constant except omF. After omF = 4 + 16tcd G it is a polynomial in G. Its G^j part is
     divisible by a^(2j), and its G^0 part is exactly the depth-0 part.
2. **S3's test ("at p_u, p_v, do the profile terms leave the four-jet lengths unchanged by degree alone?"): no**
   (`radial_jets.txt`, Part 2).
   - In every row, the positive-depth part P+ has local order 1 at p_u and p_v. It contains h, h*a, h*s, h*eta in
     layer h^1, and G a^2 and h^2 at order 2.
   - The largest monomial ideal inside the state limit's jet ideal I0 + m^5 contains only h^3, h^2*m and h*m^3.
   - P+ lies outside I0 + m^5 in all 24 rows. So the four-jet ideal moves with the profile, and only its colength
     stays fixed.
   - Each h-layer of P+ added alone changes the dims: layer 0 gives 16, 10, 15, 16 and layer 1 gives 15, 10, 15, 15.
3. **The invariance is a cancellation between radial depths** (`radial_depth.txt`, two seeds;
   `radial_zeromodel.txt`). The test adds the depth-delta layers to the state limit, or the profile terms to the
   full zero-profile system:
   - delta = 2, 4 or 5 added alone keeps 17, 10, 16, 17.
   - delta = 3 added alone drops the dims to 15, 10, 14, 15. This also happens at the zero profile, with only the
     pure numbers. At omega_F = 4 it drops them to 16, 10, 16, 16.
   - delta = 6 added alone also drops the dims.
   - All depths up to 6 together restore 17, 10, 16, 17.
   - So omega_F enters non-linearly: its first order (depth 3) breaks the jet and its second order (depth 6) repairs
     it.
   - Every depth >= 7 layer lies in I0 + m^5 (`radial_absorb.txt`), so the deep constants are invisible here.
4. **The structure of the length-7 module hO at p_u, p_v** (`hmodule.txt`).
   - Its m-adic Hilbert function is (1, 3, 3) at the random, zero and omega_F = 4 profiles.
   - So I:h is three quadrics plus m^3 in (a, s, h). It is not curvilinear, so no single-arc argument gives the
     length 7.
5. **G is not a shear of the boundary** (`shear.txt`).
   - No eta -> eta - lam G a^2 removes G^1 from the h^0 layer.
   - Consistent with [beca9ab9], G is the separation of the two finite boundary points at a = 1,
     (U,V) = (4G/3, 0) and (0, 4G/3), which collide at q iff g = 0.

## Likely failure point (if launched as posed)

The likely failure point is X89 open question 1 (and with it the "shrink" goal at p_u, p_v).
- The four-jet lengths are profile-free only through a non-linear cancellation among depths 2-6.
- That involves the eight constants hF, omG, omF, lGG, hFF, lFG, lFF, mGGG and the depth-3 and depth-6 pure numbers.
- A hand proof would need a profile-dependent normal form at p_v about as large as the elimination it replaces.

Open question 2 at q is similar. The X89 referee found that each single minor D_1j carries other profiles on the
face, and only the combination D_* isolates g. The hope "the threefold half = a profile-free model plus g and k" is
false at the level of the local algebras at p_u, p_v.

## What the radial model does explain

These readings are worth putting into a readable N = 0 text:
1. **One grading.** X89's state limit is the radial top at the model profile.
2. **The slopes at q.** The Newton slopes 5/4 and 3/2 are depth(k)/4 and depth(g)/2 (k ~ h^4 and g ~ h^2 on the
   faces).
3. **One boundary pair.** M148's Y = 4G/3 = X89's U, so M148's isolated directions (d), (e) and X89's q are the same
   pair of boundary points. M148's a = 0 types have the (a:u:v) of p_v, p_u and the conic crossing.
4. **Depth >= 7 is invisible** in the jets at p_u, p_v.

## Recommendation

**Do not launch S3-2 as posed; no brief.** Its central mechanism (profile-freeness by degree) fails at the first
test, and what remains is already a candidate elsewhere.

- **A. X89-a, the readable N = 0 text** (three lemmas, the certificate table, readings 1-4 above). Two ways:
  - add it to M160's write-up if M160 proves N = 0 with fewer rows (the certificates would change anyway);
  - otherwise run it as a small Opus writing lane after M160 (about 2 h).
- **B. M148-a's conceptual part** (field-only exclusion of the a = 0 types, the parabola bundle) stays a separate
  candidate. The radial frame does not touch it: on a = 0, G a^2 vanishes to second order and the conics are G-free.
- **C. An observation, not yet a lane.** X89's finite family Z over A = C[[C-C0, D-D0, z]] also constrains
  non-dominant threefolds S.
  - If a position surface B reaches t = infinity in a direction (C0, D0) in (C*)^2 where X89's corrected closed fibre
    is finite, the fibre of S over a formal branch of B there is a curve inside a finite fibre of Z. That is
    impossible.
  - So dominance [5d4db2d5] reduces to the surfaces B whose (1,1,1)-top part is a monomial, or whose directions lie
    in the bad locus.
  - That residual contains the hard cases (for example cd ~ t^k with k != 2). There X89 found anisotropic
    degenerations to be non-finite, so by itself this does not shorten dominance.
  - First test if wanted: the bad-direction locus of the corrected closed fibre, and which of X78's and M148's cases
    fall into the residual.
- For S3-7 (the meaning of g): G is not a coordinate artefact of the boundary. It is the separation of the two
  finite boundary points at a = 1.
