STATUS 06:19 | now: DONE conditional proofs at cbf4ace | since last: eight axiom checks and X306 guard pilot passed | next: ORCH integrate X292, X304, X305, X306
See result.md. For X306 use the latest interfaces.md and edge_guards.py on this branch. R10/A²+(Y+14)R8/(5A) cancels h in the exceptional A≠0 cases. For X307 import TransverseLargeTiltEnd and use h.pure_x hj q hw nw pole hu ht ha hb hs.
20 LargeTilt.exclude and 13 Path.pure_x each take the common signed rigidity, origin and endpoint inputs plus their own Prepared theorem. The fully proved conditional applications are LargeTilt.conditional and PureX.conditional. AlgLargeTiltInputs, AlgLargeTiltTest and TransverseLargeTiltEnd isolate the five named placeholders for X292, X304, X305 and X306.
ORCH yes, g=0 in 13 is allowed. All three of e,f,g in ZeroLaws.corrections are arbitrary complex constants including zero. The d=0 proofs use no nonvanishing assumptions on any of them.
X304 and X305 inputs are in interfaces.md with latest zero precision at 9c7b21c. X292 modules from ORCH are available. The shared spectral argument takes maximal log degree divided by weight to get a nonconstant Euler arc even in dimension greater than two. X292's log vanishing theorem does not apply directly since the b,s tangent directions can move without moving any available multiplicative coordinates.
For d≠0 the H2 fixed point y=−12/d gives a shortcut through A=[t²]v, B=[t³]s, C=[t⁶](u−v), W=[t⁶]w (signed, normal variables). See edge.py and edge_tail.py. X306's input gives the angular arc with W=−32 B². On this nonconstant arc ℓ and c have zero linear part since w is generically nonzero. The variational equations have full normal rank by AlgLargeTiltRank. For d=0 use X153 L's quadratic comparison, then kill the unrestricted quadratic terms by projecting onto weight nine. See normal.py. Deadline 09:52 EST.

Endpoint linear algebra shortcut. See `swarm/sw run X293 swarm/X293/linear.py`.
Use t=(j*b-1)/2, A=a+1, r=1+dy/12, Z=A−r, H=4A−3r, S=1−j*s−t,
P=u+j*v, M=u−j*v, W=w+32t², Y=−12/d. In the first neighbourhood
of the angular arc the operator E=2δ has E(t)=−3t−S, E(P)=(4t−2)P,
E(M)=(−4t−6)M. On the pressure row, successively apply
(E+6), E, (E−3), (E−1). The coefficients of W, S, Z, H vanish
in that order. The surviving P,M polynomials have leading terms
±65536 t⁷. One more E gives leading terms +262144 t⁸ on both.
Thus P=M=0 generically and the previous rows force H,Z,S,W=0.
For c and ℓ use ℓ w²=e y³ PM and (√e y c)²=(ℓ w)² in the domain.
All normal directions vanish after saturation, contradicting Nakayama.
This replaces the determinant evaluations and works for all profiles.

05:50 Angular endpoint now compiled on both universal inputs. H1 both
signed changes and common axis have passed. The Rees-algebra initial
point now built. Remaining d=0 approach (see spectrum.py) follows.

* Work with E=−2δ, N=normal(w), µ=ℓy, U=yu and V=yv. At y=1 on H2
  choose the complex point χ by Second.specialize. The Rees coefficients
  qᵢ:Nⁱ→ℂ of Initial.exists_dir are linear, multiplicative and nonzero on N.
  The relation c²=µ(u²+v²) kills q₁(c). All higher projections of terms in
  offₙ=c*N^(n−1)+ℓ*N^n + N^(n+1) vanish too, using stability of c,ℓ,N.
* Write A=a+u+3U/10−t−3k/10, t,k as in ZeroLaws. E A−A = L+error
  with L = 11Ua/10−6Uu/5+Vb/10+4a²−6au+2bv. 16R = −360A−12w+R₂+R₃+R₄
  up to errors. The test (E−1)(16R) implies w and A lie in N² since
  Ew=10w mod N³ once w∈N². Use these two equations separately in each
  projection so no explicit Lie derivatives of the 101-term row are needed.
* Observable response at weight m for any linear form qᵢ by induction:
  pure qᵢ(E^k x)=m^k*z, or the response of E x−λ x is (m−λ)z with λ≠m.
  Closed under scale, E and addition by pushing E−λ onto the other witness.
  If x=0 then z=0. Waves x p for p ∈ ℂ[X] is the additive span of pure
  modes c X^k (all elements in Nⁱ); multiply two pure waves by Leibniz and
  induction on derivative order. Then Waves x p gives response p.coeff m.
* First waves u,v at weight2, U,V at 6, a=−u−3U/10, b=−v+J+T, s=−J−5T/2,
  where J=(5(b+v)+2s)/3 at 4 and T=−2(s+b+v)/3 at 7. Off₁ terms invisible.
  Evaluate R₂ and L by Waves and ordinary ring identities. Weights 14,12,8
  give q₁(T)=0, 220h(u²+v²)=129u², 35J²+47u²+20v²=0. Thus u≠0 and
  u²+v²≠0 (q₁ values). Hence w=0 by the pole law. Weight 10 gives Jv=0.
* Cubic test uses only the top weight 18. Use a Band for terms in Nⁱ with
  Waves polynomial of degree ≤6i and known leading coefficient. Products via
  Lead.mul. To get weight18 on products of two slots, define additive span of
  first-order atoms x∈N with Ex−λx in N² uniformly in ℓ (λ≤7), first Band
  leading a and second Band for Ex−λx leading (12−λ)b. Products xy have
  response a_x*b_y+b_x*a_y by applying E−(λx+λy), then Band multiplication.
  For atoms either λ=6 or a=0. Uniformity for b,s: decompose spin drift z
  into eigenprofiles of rates −2,2,6 from offSlots basic. Remove them from
  J,T by subtracting zλ/(λ−4) or zλ/(λ−7). These off slots give zero both
  leading coefficients. Products with c or µ thus give zero at 18 even if
  not in N³. R₄ vanishes. R₃ and L,R₂ from spectrum.py show
  18700h(u²+v²)=4407u²+9735v², impossible in either Jv branch.
* Uniform leading pairs of u,v,U,V,a,b,s from spectrum.py are respectively
  (0,0),(0,0),(u,−u²/10),(v,−uv/10),(−3u/10,9u²/275),(0,−3uv/400),
  (0,3uv/80). The source is X153 L but only these few pure frequencies
  are needed and all variables here are unsigned.
