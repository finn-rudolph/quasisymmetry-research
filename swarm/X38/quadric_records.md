Last updated 2026-11-21 19:11 by X38 (Codex, structural review subagent)

# The certificate conic against the existing geometric records

Scope: the comparisons below use repository reading and hand algebra, with
sources read at18:06; the final computational outcome is added explicitly here.
Source line numbers refer to those versions. New algebra below is exact but
unrefereed. Modular conclusions retain the evidence grade CLAIM.

Final outcome: the whole guarded conic is[1] at nominal stage11 at BOTH primes;
see result.md and runs/conic11_heavy_P.*. The plane is consequently decided
at that stage and those primes. Independent point identities pass. At the
actual P1 residual point the checked lift uses exactly the original local
1206-column learned support (runs/conic_point_support.txt). Thus the FULL
support can express1 on that fibre even though the chosen denominators vanish.
This alone would not establish a regular certificate near the point or on the
whole conic; the whole-conic result comes from the separate original-equation run.

## What is established on h=3

**CLAIM, exact at p=2147483647 and 2147483629.** Write A,B,C for the stripped
certificates in orders degasc, degasc_rev, degasc_r7. The conic

    F: 48gs=(g-24)(g+42)

is a component of A=C=0, but B does NOT vanish identically on it. The two
logs `swarm/X38/runs/conic_check_2147483647.txt:5`--8 and
`swarm/X38/runs/conic_check_2147483629.txt:5`--8 show zero substitutions for
A,C and a nonzero degree-2650 cleared substitution for B. In detail,

    g^1087 B(g,(g-24)(g+42)/(48g)) = c g^332(g-6) Qoff(g),
    c != 0,   deg Qoff=2317,

where Qoff is squarefree and coprime to g(g-24)(g+42); the exact assertions are
`swarm/X38/residual_analysis.py:191`--210. Thus there are precisely 2317
distinct geometric common points off g=0,6,-12,s=0, all on F. There is also
the stripped-curve boundary point (-48,0), which is off F. Completeness follows
from the simple-resultant-valuation argument in
`swarm/X38/residual_theory.md:150`--203, not from merely finding a curve through
some sampled points. These are failures of this finite certificate cover;
they have not been identified with actual stage-10 or stage-11 jets.

**Exact scope caution.** The proposed equation

    16hgs=(g-8h)(g+14h)                                      (S)

specializes to F, but the equally possible equation

    48gs=(g-8h)(g+14h)                                      (S')

has the same h=3 specialization. S has total degree three in (h,g,s); S' is
a homogeneous quadric. Both give conics after fixing nonzero h. Neither
extension is established by the h=3 calculation. The full core has no known
scaling reduction: see `swarm/M46/theorem.md:95`--96 and
`swarm/M64/result.md:306`--321. Thus even pairwise vanishing on an all-h surface
is presently unestablished; whole-surface common vanishing of all three
certificates is already incompatible with the measured B restriction at h=3.

## Comparison to the recorded loci

The h,g,s conventions agree across these records, rather than being a new
parameter substitution: `swarm/X39/plane_audit.md:5`--9; M64's line/jet
dictionary is `swarm/M64/result.md:62`--84, ACCEPTED at stages 5--11 in
`swarm/M64/REVIEW.md:66`--85.

- **M31: sample CLAIM.** Stage-9 degree 536 drops on h=s, 4h+5g=0,
  g=2h and 2h+s=0 in the sampled census
  (`swarm/M31/theorem.md:181`--193). This is not a complete discriminant.
  F is none of those lines on h=3. It is irreducible: as a polynomial linear
  in s its coefficients are -48g and g^2+18g-1008, which are coprime over Q
  and at the two primes. Gauss's lemma applies. Hence none of the named
  lines is a component of F.

- **M46: accepted boundary geometry.** C2 is a rational cuspidal cubic in
  weighted jet coordinates, independent of s; C4 is an isolated boundary
  orbit with q=g-2h denominators and collision C4=C3 on g-2h+2s=0
  (`swarm/M46/theorem.md:81`--100; ACCEPTED in
  `swarm/M46/REVIEW.md:36`--39). These are objects above parameter space,
  not parameter conics. The rank-minor factors include h-s, 2h+s, g+16h,
  g-2h and g-2h+2s (`swarm/M46/theorem.md:143`--153; ACCEPTED in
  `swarm/M46/REVIEW.md:51`--53). The additional X38 proofs identify a
  C2 projection change at g=-4h and a C4 chart change at g=2h
  (`swarm/X38/theorem.md:11`--63; unrefereed exact arguments). None proves
  that F is a boundary discriminant or that a certificate pole comes from
  an escaping affine jet.

- **X39: accepted frozen-transfer statements.** With P=5h+4s and
  v=g-4h+4s, x/xx transfer loses one functional exactly when Pv!=0;
  yy loses one exactly when P!=0. These concern the frozen low-jet tower,
  not a nonlinear jet existence locus (`swarm/X39/REVIEW.md:73`--81).
  The exact identity v=2a'(0) supplies the line-tangency interpretation
  (`swarm/X39/REVIEW.md:40`--50). The referee explicitly does NOT accept
  the proposed 5/9 drift ratio as an explanation of P
  (`swarm/X39/REVIEW.md:160`--166,190--194). Neither plane equals F.

- **M64: accepted dictionary, limited relation.** Its actual block entries
  include g+8m(h+s) and g+8m(2h+s), with monomial minors
  (`swarm/M64/result.md:113`--124). On s=0 the early single rows expose
  g+8h and g+16h (`swarm/M64/result.md:198`--208). These are distinct
  from F's s=0 intercepts g=24,-42. There is one precise shared expression:
  the accepted row syzygy

      12 D[0,3,0]=(g-8h) D[0,0,1]

  (`swarm/M64/REVIEW.md:108`--113). Its factor g-8h is one factor of the
  proposed S right side. A proportionality of redundant rows does not make
  its coefficient-zero plane an intrinsic parameter stratum. Furthermore
  the 2317 points avoid that intercept at h=3. No g+14h factor or complete
  S/S' relation was identified in the reviewed M31/M46/X39/M64 formulas;
  this is a search observation, not a theorem excluding a hidden relation.

## Exact fixed-plane intersections, not identifications

For clarity use K=g^2+18g-48gs-1008=0 on h=3. Direct substitution gives:

| Prior locus | Restriction of K or conic intersection |
|---|---|
| h=s | g^2-126g-1008=0 |
| 4h+5g=0 | (g,s)=(-12/5,363/40) |
| g=2h | (g,s)=(6,-3) |
| 2h+s=0 | g^2+306g-1008=0 |
| g=-4h | (g,s)=(-12,15/8) |
| g=-16h | (g,s)=(-48,-3/16), distinct from (-48,0) |
| g-2h+2s=0 (C4=C3) | 25g^2-126g-1008=0 |
| 5h+4s=0 | g^2+198g-1008=0 |
| g-4h+4s=0 | 13g^2-126g-1008=0 |

These identities show proper intersections; they do not assert that those
intersection points are among Qoff's roots. No such additional gcd check was
performed for this review.

**Structural conclusion (CLAIM / heuristic as distinguished).** The exact
two-prime phenomenon is a low-degree common component of a PAIR of chosen
certificates, cut to 2317 points by a third certificate. That explains this
cover's residual directly, including why the mixture C+2B cannot erase
F intersect B (`swarm/X38/residual_theory.md:188`--198). Its coincidence with
an intrinsic stage-9 discriminant, a boundary-rank locus, or X39's frozen
transfer locus remains open. The dictionary gives no such identification.
