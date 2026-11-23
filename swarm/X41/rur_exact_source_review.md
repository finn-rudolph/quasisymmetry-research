Last updated 2026-11-22 23:13 by X41 (Codex), structural assistant

# Read-only review of the exact RUR source evaluator

Scope: review of `rur_exact_source.py`, its coordinate conventions, and the retained reconstruction producers. No large verification run was launched by this reviewer. The parent is executing the exact source checks separately. No logical flaw was found in the evaluator; this review does not replace successful completion of all four exact polynomial identities.

The source variables are `(zinv,a2v,a3v,h0,g0)`. Its fifth equation is exactly `zinv*g0-1`. The first four equations have fixed simultaneous-sign parity. With t=g², X=a2/g, Y=a3/g and H=h/g, a source monomial has factor g^(total degree); after dividing the common g^parity, its t exponent is floor(total degree/2). This is exactly the evaluator's key conversion. For fixed X,Y,H exponents and parity, the converted t exponent determines the original g exponent uniquely, so the asserted lack of collisions is justified. The condition P(0)!=0 supplies g!=0 and hence the omitted inverse variable after adjoining either square root of t.

The reconstructed NX,NY,NH are the numerators `(Pmonic')*X`, `(Pmonic')*Y`, `(Pmonic')*H`, in ascending coefficient order. If Pprimitive=L*Pmonic and NX=N/d, then X=L*N/(d*Pprimitive'). The code cancels gcd(L,d), takes a common remaining integer denominator, and constructs images Xi and denominator D with Xi/D equal to that expression. The L factor is therefore necessary and is included correctly. Squarefreeness makes Pprimitive' a unit in Q[t]/P, and multiplying by a nonzero integer preserves this.

For a transformed source f(t,X,Y,H), let n be its largest total degree in X,Y,H. The Horner evaluator computes

    D^n f(t,Ximg/D,Yimg/D,Himg/D).

A monomial introduced at H exponent j has multiplier D^(n−j−x−y), then acquires exactly Himg^j in the later Horner steps. All exponents are nonnegative by the definition of n. Grouping by (x,y,j) merely collects its t-polynomial coefficient. Thus clearing denominators before substitution is algebraically exact.

The resulting polynomial has integer coefficients. If it vanishes modulo the primitive integer polynomial P over Q, Gauss's lemma makes the quotient integral. Independently checking `P*quotient==value` after `divmod` protects the conclusion from any assumptions about nonmonic integer division behavior. The existing toy test also rejects a perturbed coordinate.

For a complete source certificate, all four row checks must succeed, with the stated input hashes and P/D unit assertions. Those identities construct the806 t-roots and their two sign lifts. They do not establish that these are all characteristic-zero solutions or all components. Optional metadata hardening would assert each loaded coordinate's `name` and coefficient-list length explicitly; the current producers already store the consistent NX,NY,NH ordering and806 coefficients.
