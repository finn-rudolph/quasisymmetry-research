# M159 brief notes: the radial model (S3-2)

Brief writer: Claude Opus 5.5, 7 Dec 2026, cores 4-7, 1 GB. Corrected after the referee's review of the first test
(`swarm/M159/REVIEW.md`), with the follow-up tests its Next steps 1-2 asked for. **No `BRIEF.md`:** the
recommendation is to fold the readings into X89-a (end of this file).

## Closest earlier work

- **X89, N = 0** [866bc8b6], ACCEPTED (`swarm/X89/proof.md` §3-5; `REVIEW.md` open questions 1-2). It has two
  universal symbolic steps:
  - the four-jet ranks at the conic branch points p_u, p_v;
  - the faces at the collision point q.
- **S3**, `rounds/R18/strategy/strategy.tex` §3.1 and route 2.
- **X88's boundary** [beca9ab9].
- **M148**, (K3) and its isolated directions with Y = 4G/3.
- **M160** (running): N = 0 with fewer rows. It recomputes the same four-jets.

## What is new

Nothing is proved. The problem explains, and possibly shrinks, an accepted proof. No counterexample territory is
involved.

## First test and follow-ups

Scripts and outputs are in `swarm/M159/brief/`. The referee's independent checks are in `swarm/M159/review/`.
Rows: X89's 24 generators (`gen_rows.py`, sha256 as in `swarm/X89/verify.txt`). Mod-p results are at one or two
random points, two primes in the referee's runs. A rank deficiency found mod p is a generic statement, so the
non-memberships and the dimension drops are effectively exact (REVIEW verdict 2). Rank equalities stay CLAIM.

1. **S3's observations: ACCEPTED, exact** (REVIEW verdict 1).
   - Depth 0 is profile-free and depth 1 is empty. The constants first appear at depths hF, omG 2; omF 3; lGG 4;
     hFF, lFG 5; lFF, mGGG 6; mFGG 7; hFFF, mFFG 8; mFFF 9; hFFFF 11.
   - The velocity-top layer equals t^nu c d f(a,u,v,eta,G), and a^(2j) divides its G^j part.
2. **S3's test (four-jets at p_u, p_v profile-free by degree alone): no** (`radial_jets.txt`; verdict 2).
   - In rows 0-14 and 18-23 the positive-depth part P+ has a term h·1 of local order 1. In rows 15-17 its order is 2.
   - The order-2 terms include h·a, h·s, h·eta, G a^2 and h^2.
   - The monomial part of the state limit's I0 + m^5 is (h^3, h^2 m, h m^3).
   - P+ lies outside I0 + m^5 in 24/24 rows.
   - Adding h-layer 0, 1 or 2 of P+ alone changes the dims; layer 3 alone does not.
   - Exception: every term of depth >= 7 has its local monomial in (h^3, h^2 m, h m^3) (exact). So the deep layers do
     go by degree.
3. **The mechanism is a coordinate flow, not a coincidence** (REVIEW verdict 3, CLAIM at two primes).
   - The full and state-limit four-jets have the same m-adic Hilbert function [1, 4, 8, 12, 17].
   - Depths 2, 3, 4 and 5 are each first-order trivial modulo the 25-dimensional orbit tangent of h-preserving,
     point-fixing coordinate changes.
   - An explicit flow psi_2..psi_6 carries the radial family to I0 + m^5 through z^6. The depth-6 layer is the
     second-order Taylor term of the depth-3 flow.
   - The orbit dimension is 25 at both ends.
   - My earlier reading ("only the colength stays fixed; a cancellation among eight constants") was wrong.
4. **The first-order fields, exactly over Q** (`fields_v.txt`, `natural_fields.txt`). Positions (1,3,5), (1,2,3),
   (2,3,7), both centres. First-order triviality of depths 2 and 3 holds exactly at these rational points. In a
   canonical normal form modulo the stabiliser (earliest independent fields in a fixed order; two orders tried):
   - **h_F:** a single, position-independent term, -(1/2) h^2 d_eta at p_v and +(1/2) h^2 d_eta at p_u. This is the
     translation eta -> eta -+ (h_F/2) h^2, i.e. the affine eta shifted by -+h_F/2.
   - **omega_G, g = omega_F - 4, and the depth-3 part at omega_F = 4:** 22-25 terms each in either order, with
     position-dependent rational coefficients of 15-25 digits.
   - None of them lies in the span of 14 natural fields: the affine velocity translations; the point-fixing linear
     maps of (a,u,v); eta -> eta + quadratic; eta scaling.
   - So the profile acts at p_u, p_v by coordinate changes. Only h_F's is recognisable so far.
5. **At q the orbit method does not apply** (`flow_q.txt`, `q_split.txt`; chart a = 1, five-jets, n = 5).
   - The family is not flat at q. The state limit has dims [9, 2, 4, 6]; the actual rows at g = k = 0 have
     [3, 2, 3, 3]; for g != 0, q is not on V(I) at all (the two boundary points separate).
   - So no coordinate change carries the state limit's local algebra at q to the generic one.
   - A relative flow is obstructed at order z^2, by h_F alone and by omega_G alone, and by the pure-number depth-3
     layer at g = 0. Point-moving fields do not help.
   - This reflects the non-flatness X89 analyses at q (closed-fibre length 7, generic rank 0 or 1). It does not
     decide open question 2.
   - Deciding open question 2 needs a relative comparison of two non-flat families with equal (g, k), which was not
     done.
6. **The dictionary** (REVIEW verdict 4).
   - The Newton slopes at q are depth(k)/4 = 5/4 and depth(g)/2 = 3/2. This is a reading, not an explanation of why
     the faces see only k or g.
   - M148's Y = 4G/3 = X89's U, and M148's isolated directions (d), (e) are X89's two boundary points at a = 1. They
     collide at q iff g = 0.
   - M148's a = 0 types are p_v, p_u and the conic crossing.
   - G is not removable by any coordinate change: two reduced points versus one double point.
7. **Observation (C), accepted in outline** (REVIEW verdict 5).
   - X89's finite family over A = C[[C-C0, D-D0, z]] excludes non-dominant threefolds over a position surface that
     reaches t = infinity in a good direction.
   - The residual (monomial (1,1,1)-top part, or the bad locus) holds the hard cases. A remark, not a lane.

## Likely failure point (for a write-up lane restricted to p_u, p_v, q)

- At p_u, p_v the explanation is "the profile acts by an h-preserving coordinate change" (CLAIM).
  - A uniform proof needs the fields for omega_G and omega_F in closed form in (C, D) and the profiles, or a symbolic
    orbit-dimension equality.
  - Only h_F's field is short. The others are 22-25-term normal forms with large coefficients and no natural
    meaning found.
  - X89's echelon it would replace has only 35 columns. So "shrink" is not served, and "explain" is served by one
    sentence plus a CLAIM.
- At q the method does not apply (non-flat), so open question 2 stays as it is.

## Recommendation

**Fold the readings into X89-a; no separate S3-2 write-up lane.** X89-a is the readable N = 0 text: three lemmas and
a certificate table. Its text should add:
- (i) the one grading;
- (ii) at p_u, p_v: the jets are carried to the state limit by a coordinate flow (CLAIM, REVIEW verdict 3); h_F acts
  by the eta-translation -+h_F/2; depths >= 7 go by degree;
- (iii) the slopes at q as depth(k)/4 and depth(g)/2;
- (iv) the q-pair dictionary with M148.

Timing: write X89-a after M160 (which may change the rows and certificates), or as part of M160's write-up.

Two research questions remain, for a later lane or for S3-7 (the meaning of g):
- what are the coordinate changes of omega_G and omega_F at p_u, p_v (for instance fields induced by the
  velocity-leading part of D);
- the relative comparison at q.

M148-a (B) stands unchanged. Observation (C) stays a remark under [5d4db2d5].
