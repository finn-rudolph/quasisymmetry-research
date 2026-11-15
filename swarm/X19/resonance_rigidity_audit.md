# Independent audit: nonlinear rigidity at the k²=1/11 exception

Auditor: X19 secular-rigidity subagent. Evidence: written geometric and
arithmetic audit of `resonance_rigidity.md`, Theorem R, and of
`profiles_resonance_ranks.py` and its recorded
certificates, combined with the independently audited Theorem A in
`axis_profiles.md` and tail construction in `blowup_geometry.md`.

Conclusion: at the specified algebraic stage-11 seed

    chi=phi+k asinh(z/R), u=partial_phi,
    k²=1/11, (R,phi,z)=(3/5,0,4/5),

the corank-one divided-equation argument applies and proves Z11=N11
in an ambient neighborhood. The exact rank statements are over
Q(k)=Q(sqrt(11)), not inferred by assuming that several modular ranks
constitute an upper bound. The geometric upper bounds below are essential.

## 1. The necessary characteristic-zero family

Theorem A supplies an actual analytic mode with nonzero base strain on
this six-dimensional family of symmetric germs: move the center, move
the axis, and scale chi. X15 supplies the exact manifold N11 of zeros
with symmetric stage-9 projection, dimension47. The analytic mode is
transverse to its tangent, so at the seed

    rank J11 <= 1001-(47+1)=953.                      (1)

The tail proof B2 applies verbatim with one mode instead of three. First
subtract a tangent to the FULL symmetric family to give the mode zero
level-1 component. This keeps its nonzero strain. Then retain the five
level-10 stream-plus-A transfer-kernel directions and all sixteen
level-11 symbol directions. The transfer derivative stays in the stream
image, allowing corrections in levels10 and11. Thus there is an embedded
analytic family D inside N11 of dimension

    6+5+16=27,                                      (2)

at every point of which the Jacobian has an extra normal kernel vector.
The proof uses an actual embedded family and exact tail persistence;
there is no rank-only inference of its existence.

## 2. Algebraic-field interpretation of the certificates

The script constructs all data as pairs of rational coefficient vectors
representing a+k b. The seed is chi=phi+k t with fixed rotational K.
Its mode's Cartesian meridional part is rational, while its toroidal
part and potential variation are k times rational polynomials. Direct
conversion of Theorem A's spherical components gives the script's
meridional field

    v_R=-R^3 z/(5rho),
    v_z=R^2(5R^2+4z^2)/(5rho),

and coordinate angular speed k(4z^2-7R^2)/5. Its potential variation is
-k phi (2/5)(2z^2-R^2), as required. Thus the represented algebraic data
are the exact hand-proved seed and mode, not merely modular solutions.

At each of the split primes65521 and100003, the script chooses k_p
satisfying 11 k_p²=1. Reducing the algebraic coefficient ring by k->k_p
is a ring homomorphism after localizing away from the checked nonzero
denominators. A determinant nonzero after this reduction is nonzero in
Q(k). Each real embedding of Q(k) is injective, so it is also nonzero
at either real choice of k. There is no need to infer reality from a
finite-field root.

The saved Jacobian minors have size953 and nonzero determinants at both
primes. Combining their lower bound with (1) proves the exact algebraic
and real rank953. Hence dim ker J11=48, exactly TN11 plus this one mode.

## 3. Why the modular tangent basis legitimately lifts

The script first computes ker J modulo p, then takes the kernel of its
base-strain rows to form a modular basis T. It is important that this
basis is not assumed to be a literal reduction of an unspecified
characteristic-zero basis without justification.

In characteristic zero, all TN11 vectors have zero strain, whereas the
one extra mode has nonzero base strain. Therefore the kernel of the
stacked matrix [J11; base-strain rows] is exactly TN11 and has dimension47;
that stacked matrix has rank954. The script obtains the same kernel
dimension47 modulo each prime, hence a nonzero954-minor there. Selecting
those pivots yields a basis of the characteristic-zero kernel with
denominators invertible modulo p. Its reduction spans the full modular
kernel. Consequently the script's modular T differs from that reduction
by an invertible modular change of basis, which itself lifts to an
invertible algebraic matrix after choosing coefficient representatives.

Thus the modular ranks of [J,H(e,T)] and [J,H(e,T),H(e,e)/2] are valid
lower bounds on the corresponding characteristic-zero spans, even
though the displayed basis was computed in the finite field. This
constant-rank/pivot-lifting step closes the only nontrivial arithmetic
interface in the certificate.

## 4. Geometric upper bounds for the divided derivative

Choose953 independent equation rows. Their zero set M has dimension48
and contains the hypersurface N11 of dimension47. In analytic coordinates
(s,a) on M with N11={a=0}, divide each remaining equation by a:

    E_remaining|M=a h(s,a).

The extra Jacobian kernel at every point of D implies h=0 there.
Since D has dimension27, its tangent is contained in ker Dh at the seed,
and therefore

    rank Dh <= 48-27=21.                            (3)

As in X17's corank-one division theorem, this rank equals

    rank[J11,H(e,TN11),H(e,e)]-rank J11.             (4)

Changing e by a symmetric tangent leaves that rank unchanged: the pure
term changes by mixed columns and H(TN,TN), the latter already in im J.
Thus the normalized mode used to build D and the original mode used in
the arithmetic give the same (4).

The recorded augmented minors have size974 at both primes, giving
rank Dh>=974-953=21. Together with (3), this proves rank Dh=21 exactly.
Likewise the mixed rank is exactly20: restricting h to a=0, its derivative
has the27-dimensional TD in the47-dimensional TN kernel, so the mixed
increment is at most20; the modular minors attain it. The pure column
then adds precisely one rank.

This is stronger than a modular measurement. In particular the following
are exact ranks over Q(k), with independent characteristic-zero bounds:

    rank J11=953,
    rank[J11,H(e,TN11)]=973,
    rank[J11,H(e,TN11),H(e,e)]=974.

## 5. Rigidity and formal germs

Select21 independent components of h. Their common zero set P has
dimension48-21=27 and contains the embedded27-dimensional family D.
The inclusion is locally open, hence P=D after shrinking. In particular
every h-zero has a=0. An E-zero outside N11 would have a!=0 and h=0,
a contradiction. Therefore Z11=N11 locally, including arbitrary-contact
approaches; no second-order-to-nonlinear shortcut is used.

For actual smooth solution germs, translating the center of the stage-11
jet within a sufficiently small spatial neighborhood keeps it in this
ambient jet neighborhood. Every such jet has symmetric stage9 projection,
so S_u vanishes at every nearby point, and u is Killing.

For formal germs, the analytic coordinate description also gives
a=sum c_j h_j on M because a vanishes on P=D. Multiplication yields
a²=sum c_j E_j on M. Substituting the formally translated solution jets
sets the right side to zero; the formal power-series domain gives a=0.
Every strain coordinate vanishes on N11, so the entire formal strain
vanishes as well. This proves formal-germ rigidity without convergence.

The theorem is local near this certified algebraic seed and its
corresponding symmetry-related seeds. It does not resolve the original
k²=1 logarithmic exceptional direction, classify arbitrary axisymmetric
profiles, or construct a compact toroidal solution.

The final theorem's complete infinitesimal-spectrum statement also
follows: its nonzero transverse-Hessian shear verifies X17's finite-type
hypothesis. Every V(B) mode lifts to a full linearized solution; the exact
48-dimensional kernel is TN11 plus the single explicit mode. Projection
through stage9 removes all N11 tails and retains the witness eight-jet.
Eight-jet injectivity then gives exactly six Killing modes plus that
one extra mode. This controls non-invariant modes at this specified
seed, beyond the invariant-only scope of Theorem B in axis_profiles.md.
