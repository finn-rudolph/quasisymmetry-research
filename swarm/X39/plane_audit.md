Last updated 2026-11-21 15:10 by X39 (Codex)

# Plane audit: 5h+4s=0 and h=s

Scope: repository-only reading and hand algebra; no Python run, elimination, or
new claim about existence of stage-10 jets. Source line numbers below refer to
the files read on 2026-11-21. The notation h,g,s is M40's invariant crossing
normal form, and matches M31's h0,g0,s0; M64's coordinate dictionary is at
`swarm/M64/NOTES.md:15` (M31's spatial coordinates are M40's (x,z,-y)).

## 1. What earlier work actually says

1. **h=s is a known stage-9 degree-drop plane, not a CORE10 pivot guard.**
   M31's sampled degree table lists h0=s0 and 4h0+5g0=0 as degree drops by one,
   and g0=2h0 and 2h0+s0=0 as drops by two; the generic sampled degree is 536.
   The statement is explicitly a sample result, not a complete discriminant:
   `swarm/M31/theorem.md:179`, especially lines 185--193. M31 said these planes
   lacked an interpretation at `swarm/M31/result.md:64`.

2. **The h=s escape is now proved in a precise generic sense.**
   `swarm/M46/theorem.md:177` gives an escaping branch of the stage-9 core
   approaching the cusp z5 with

       sigma = (9g-4h)/(24 g h^4) (s-h)^2 + O((s-h)^3).

   The leading solution is an identity in h,g, and its simplicity is generic;
   the statement excludes a proper closed subset and notes the vanishing
   leading coefficient at 9g=4h (`swarm/M46/theorem.md:191`). The additional
   stage-10 rows remove the escaping branch at the displayed order, not by a
   theorem excluding every stage-10 jet on the whole plane. This was ACCEPTED
   by the referee (`swarm/M46/REVIEW.md:72`) and recorded as fact 322e3b60
   (`knowledge/graph/322e3b60.md:9`). Earlier M42 claims that this escape goes
   to O* are superseded; z5 is the correct limit.

3. **The boundary geometry also detects h-s.** The displayed nonzero minor
   at z5 contains (h0-s0)(2h0+s0)(16h0+g0); the C3 minor contains (h0-s0)^3
   (`swarm/M46/theorem.md:143`). C3 merges into z5 at h=s
   (`swarm/M46/theorem.md:198`). These are boundary/local-rank statements;
   zeros of one displayed minor need not equal the entire rank-drop locus.

4. **Neither h-s nor 5h+4s is a guard of the accepted generic CORE10
   elimination.** Its eighteen pivot factors are parameter monomials in h,g,s;
   this was reproduced with the independent exporter (M50/M62), as summarized
   in `knowledge/methods.md:51`--66. This means its formulas remain valid on
   these planes when hgs!=0. It does not mean the solution fibres, their
   compactification, or derivative transfer are nonspecial there. The known
   h=s degree drop already separates these notions.

5. **No earlier named 5h+4s plane was found.** Searches over `swarm/`,
   `knowledge/`, `reports/`, and `rounds/` in .md/.tex/.py/.sing files, allowing
   h/h0, s/s0, optional multiplication signs and swapped summands, found only
   X39's current work and the bulletin/lane entries referring to it. This is
   a search observation; expanded polynomials or other coordinate notation
   could hide the factor. It is not a proof that the plane is absent from
   every earlier exceptional set.

## 2. A geometric meaning of h=s: circular quadratic flux section

**Hand proof, unrefereed; direct algebra from accepted axis identities.**
At the invariant crossing, B0=u0=e_z and curvature=1. M40 gives

    T=-h, s1=P=0, s2=s, tau=g/2-h, W=2g

(`swarm/M40/theorem.md:16`--27). M32's axis identity is

    Q=Hess_perp psi
     = [[-T-tau-2s2, P+s1], [P+s1, T-tau]],

with grad psi=B cross u (`swarm/M32/theorem.md:25`--46). Therefore

    Q = diag(2(h-s)-g/2, -g/2),
    det Q = g^2/4 + g(s-h).                                      (G1)

Hence **h=s if and only if Q is scalar**, at such an invariant crossing. For
real g!=0, Q=-g I/2 is definite and its quadratic level sets are circles in
the Euclidean normal plane. This is a pointwise property of the quadratic
flux section; it says neither that the field is symmetric nor that finite
jets satisfying it extend to an actual field.

An equivalent linearization statement is

    Hess_perp chi = [[0,h],[h,0]],  S_perp = [[0,s],[s,0]],

so h=s means equality of the transverse Hessian of chi and witness strain.
Consequently the normal-to-normal block of grad(B-u) is purely skew:
`[[0,g/2],[-g/2,0]]`. The full three-dimensional derivative has other entries;
no Killing-field conclusion is asserted.

For an actual solution axis, M32's equation (e) gives

    (Q_nb)' = (P+s1)' = g s

at the crossing (`swarm/M32/theorem.md:36`, also `swarm/M40/theorem.md:73`).
Thus when h=s!=0 and g!=0 the circular quadratic section immediately develops
an off-diagonal component along the axis. Circularity at this point does not
define an invariant family of circular sections.

## 3. Both planes in M37's hyperbolic geometry

**Hand proof, unrefereed; exact substitution.** Use a different symbol zeta
for M37's complex conformal coordinate, to distinguish it from the Cartesian
axis variable. M37 defines

    zeta=P+s1+i(T-tau),  d=det Q,
    zeta'=2i Im(zeta)(s1+i s2),  R_d(zeta)=zeta^2+d

at `swarm/M37/theorem.md:23`--35 and 60--63. R_d is the natural hyperbolic
Killing field: a rotation about its fixed point if d>0, or a translation
along a geodesic if d<0. At an invariant crossing, (G1) gives

    zeta=-i g/2,  zeta'=g s,
    R_d(zeta)=g(s-h).                                           (G2)

It follows that

    h=s       <=> R_d(zeta)=0,
    5h+4s=0  <=> 9 zeta'=5 R_d(zeta)       (g!=0).               (G3)

Thus the transfer plane **5h+4s=0 means that the actual conformal-shape
velocity equals 5/9 of the natural hyperbolic drift at the crossing**. This
is a geometric characterization of the equation, not yet an explanation for
why the high-order transfer computation produces the particular ratio 5/9.
It is a condition at one crossing; no claim that this proportionality
persists along an axis is made.

For real h=s and g!=0, d=g^2/4 and zeta equals M37's elliptic center
`zeta_*=i sqrt(d) sign(Im zeta)=-ig/2`. This is rho=0 in M37's formula;
the equality case is circular cross-section (`swarm/M37/theorem.md:51`--54).
The nonzero velocity zeta'=gh when h=s!=0 explains why this circular section
can be instantaneous even though the natural drift itself vanishes there.

At hgs!=0 the two planes are disjoint: h=s and 5h+4s=0 force h=s=0. In
X39's canonical notation, on h=s,

    E=(s-h)(5h+4s)=0,  5h+4s=9h,  v=g-4h+4s=g,
    beta=3(5h+4s)v=27hg !=0.

So the h=s guard in the finite-module argument (`swarm/X39/structure.md:195`)
does **not** coincide with loss of the dx defect. On 5h+4s=0, E and beta both
vanish, and s-h=-9h/4 remains nonzero when hgs!=0. These are different special
cases despite sharing the factor E=0.

The mixed operator also has a direct flux-geometric expression. Write
v=g-4h+4s and use (G1) to obtain

    Q_flux=Hess_perp psi=diag(-v/2,-g/2),
    g d_xx+v d_yy = -2 cofactor(Q_flux):Hess_perp.                (G4)

Here the colon is contraction of the two 2 by 2 matrices, with the second
matrix acting on the scalar argument of the differential operator. This is
an exact identity: cofactor(Q_flux)=diag(-g/2,-v/2). In particular the mixed
operator is elliptic for real definite Q_flux (g v>0), and at h=s it is
g Delta_2. Then its squared symbol and the symbol of Delta_2^2 are dependent.
`finite_presentation.md` Section 6 proves that the canonical annihilator
cannot be finitely generated over just {Q,Delta_2^2,d_zz} on h=s: its
quadratic Hilbert growth exceeds the linear growth allowed by that
two-generator ring. Thus the isotropic locus causes an actual failure of
this particular frozen operator ring, while leaving M63's rank four intact.
The same section proves that adding d_yz does not restore finite generation:
the zeta^1 dual layer would have to be finitely generated over k[xi^2+eta^2],
but its homogeneous dimensions are unbounded.
The final section of `allstage_work.md` further excludes finite generation
over ANY preserving constant-coefficient operator algebra on h=s,hg!=0.

## 4. Relation to the line flow and to (ii-a)/(ii-b)

M27's E0 at k=1,a=0 is

    a'=g/2-2h+2s = (g-4h+4s)/2

(`swarm/M27/theorem.md:10`--16; also `swarm/M31/theorem.md:19`). Thus the
second factor of X39's dx defect has a direct line-flow meaning: x translation
is tangent to the axis-type locus a=0 to first order. The new 5h+4s factor
has the axis-geometric characterization (G3), rather than being this same
line-tangency condition. On h=s, a'=g/2!=0.

Both (ii-a) and (ii-b) impose s0=0. Restricting either h=s or 5h+4s=0 to
that plane gives h0=0. They therefore produce no new nonzero-h line in the
zero-strain parameter plane. In particular they are distinct from the named
8h0+g0=0 and 16h0+g0=0 loci:

- M52's (ii-a) pivot factors are h0,g0,8h0+g0
  (`knowledge/methods.md:61`, `swarm/M64/PRIOR_ART.md:39`).
- The exceptional stage-9 line for (ii-b) is 16h0+g0=0
  (`swarm/M31/theorem.md:95`--102 and 159--174). The completed stage-10
  (ii-b) statement is recorded separately by fact cefabb8d.
- At h0=0, g0!=0, both 8h0+g0 and 16h0+g0 remain nonzero. Old M31 sample
  language suggesting universal stage-9 validity at h0=0 must not be reused:
  later censuses found stage-9 exceptions, summarized at
  `knowledge/mathematics.md:108`--117.

M64's current work studies the top-column filtration and its monomial pivots,
not X39's derivative-transfer planes. Its prior test explains why setting s0=0
removes the a-column and exposes 8m h0+g0 factors, including 8h0+g0,
16h0+g0, and a possible 24h0+g0 (`swarm/M64/PRIOR_ART.md:87`--94;
`swarm/M64/MISSION.md:64`--70). Its NOTES give the line/jet basis dictionary
and coefficient ratios (`swarm/M64/NOTES.md:15`--32). No claim there identifies
5h+4s as a pivot or degree-drop plane.

## 5. What remains open

- Whether the geometry behind (G3), not just the coordinate substitution,
  derives the transfer coefficient 5/9 or a moving connection.
- Whether 5h+4s=0 is special for the nonlinear stage-9 cover or only for
  the frozen derivative-transfer module. Its absence from the recorded
  four-plane sample list does not decide this.
- Whether h=s circularity explains M46's cusp collision. Its relation to
  failure of the specified mixed-operator ring is now established in
  `finite_presentation.md`; the boundary collision needs a further argument.
- All-parameter (AX)(i) remains open. None of the observations above gives
  a stage-10 solution or a nonexistence certificate.
