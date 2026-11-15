# Independent mathematical audit of the X25 compact Solov'ev theorem

Auditor: X25 global-corollary subagent. Scope: analytic identities,
topology, application of the rank certificate, propagation and parameter
genericity in `solovev_theorem.md`. The root agent owns the independent
fresh Jacobian arithmetic audit. No Python or floating-point computation
was used for this mathematical audit.

**Verdict: accepted**, with the minor wording clarification below. The
theorem constructs actual compact nested tori and a nonexceptional seed;
it does not claim that the whole family or every tokamak is regular.

1. For psi=a(R^2-R0^2)^2+cR^2z^2, direct calculation gives
   Delta_*psi=(8a+2c)R^2. The displayed B has div B=0,
   curl B=(8a+2c)partial_phi and B cross partial_phi=grad psi.
   Therefore its pressure sign, C=-(8a+2c)I, D=0 and J.B=(8a+2c)I
   are correct. I!=0 and positive a,c exclude the zero-parallel-current
   class, and B stays nonzero because its toroidal component never vanishes.

2. For 0<s<aR0^4 the quadratic t=R^2 interval has strictly positive
   endpoints. The graphs of z^2 in the theorem meet only at those two
   endpoints; their joins are regular since psi_R!=0 there. Elsewhere
   psi_z!=0. They form one simple smooth oval bounding a disk in R>0.
   Revolving it yields an embedded torus; revolving the disk yields a
   solid torus. The unique interior critical point (R0,0) has Hessian
   diag(8aR0^2,2cR0^2)>0 and nonzero B. This is a genuine regular
   circular magnetic axis and actual nested surfaces, independently
   of any finite-jet calculation.

3. At a=1,c=2,R0=I=1 and (R,z)=(1,1/2), direct hand differentiation
   gives F=6, F_R=22, F_z=24, F_RR=158, F_Rz=96, F_zz=80.
   With B_R=2,B_z=-1, one obtains G=20, G_R=72,G_z=104 and
   (grad F cross grad G)_phi=24*72-22*104=-560. Also
   grad p=(-12,0,-24), C=-12. Thus every stated guard is exact.
   G!=0 also certifies variation of field strength along the compact
   psi=1/2 surface, not an isodynamic degeneration.

4. Given either saved nonzero673-square minor of the rational J9,
   X18's independently proved58-dimensional exact symmetric-tail
   manifold supplies the necessary characteristic-zero upper bound.
   Hence the combination proves rank_Q J9=673; it does not infer an
   upper bound from modular arithmetic. This is precisely X18's
   regularity criterion with731 variables.

5. The parametric center R=R0,z=R0 sqrt(a/(2c)) is analytic on
   a,c,R0>0 and satisfies psi=aR0^4/2. Every relevant coefficient,
   guard and chosen minor is analytic in the four parameters.
   For each sign of I choose a minor nonzero at the corresponding
   certified/reflected example. The product of that minor with G
   and the scalar azimuthal component of grad F cross grad G is a
   nonzero analytic function on the connected parameter component.
   Its nonzero locus is open dense, proving exactly the claimed
   genericity within this four-parameter family.

   The meridional reflection (x,y,z)->(x,-y,z), applied to B as a
   vector field, changes I to -I while leaving a,c,R0 unchanged;
   no additional reversal of B is necessary. It preserves MHS:
   curl transforms with the determinant sign, and the second cross
   product supplies the second such sign. The induced maps on
   centered Cartesian jet variables and equation rows are diagonal
   signs (including C->-C,D->-D). Thus rank is unchanged; in fact
   corresponding selected minors differ at most by sign. Wording
   such as "reflected negative-I example" avoids ambiguity in the
   phrase "reflected/reversed-field example".

6. All coefficients of the centered J9 and normalized-strain row
   are analytic throughout connected {R>0}, because F>0 and C=-12.
   The adjugate argument in `global_corollary.md` therefore excludes
   non-Killing local analytic AND formal V(B) germs at every center
   there, including the magnetic axis and zeros of the U guards.
   X20's lift at the target uses K.K>0, not a division by those
   guards. The continued object is a finite coefficient identity;
   no analytic continuation of the unknown mode is assumed.

7. Global rotation for a perturbed analytic equilibrium additionally
   requires its own compact regular pressure surface (or a bounded
   invariant domain). Finite-jet closeness cannot establish its global
   topology. That hypothesis is explicitly present in the theorem.
   The local witness produces one affine Killing generator, whose
   bracket with B and action on p continue analytically across the
   whole connected domain. Compactness then eliminates translation
   and nonzero screw pitch. The resulting axis may move.

The unresolved distinction between universal rank failure and existence
of an actual analytic non-Killing V(B) field remains correctly explicit
in `global_corollary.md`. Neither this certificate nor the propagation
argument proves the converse. Likewise, pure toroidal vacuum fields
can have arbitrary nested invariant tori but have G=0; any general
vacuum-torus exclusion must retain its nontrivial-poloidal-flux / U
hypothesis.
