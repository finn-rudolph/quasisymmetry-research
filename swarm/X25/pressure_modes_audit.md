# Independent audit of the nonzero angular-mode axis theorem

Auditor: X25 global-corollary subagent. Scope: `pressure_modes.md`,
especially Theorem4 in Section6, its dependence on equations(4), and
the resulting exclusion of non-Killing frequencies n=+/-1. Evidence:
independent exact hand calculation. No runs were needed.

**Verdict: accepted as stated.** Real background data, real nonzero
frequency, R0>0, I0!=0 and extension to the poloidal null are essential
to the proof. No elliptic Hessian, force balance, finite spectral bound,
or general formal convergence is silently assumed.

## 1. Independent lowest-degree verification

Write x=R-R0,y=z-z0 and let a,b,c be the orthonormal cylindrical
mode coefficients, all with zero value at the null. Suppose m>=1 is
their least nonzero total Taylor degree. With

    q=alpha x+beta y+O(2),
    r=beta x+gamma y+O(2),

the degree m-1 radial and axial equations from(4) give
I0 b_(m,x)=I0 b_(m,y)=0. Homogeneity and m>0 force b_m=0. In the
toroidal equation the factors r,q raise degree by one; their products
with degree m-1 derivatives have vanished because b_m=0. Its degree-m
part is therefore 2I0 a_m/R0=0. Thus a_m=0 as well. The degree m-1
divergence equation then gives c_(m,y)=0, so c_m=d x^m with d!=0.

At degree m, the surviving radial and axial strain equations are

    I0 b_(m+1,x)=m d x^(m-1)(alpha x+beta y),
    I0 b_(m+1,y)=-m d x^(m-1)(beta x+gamma y)
                     -i n I0 d x^m/R0.

I checked the possible lower-order contamination explicitly:
a_m=b_m=0; all lower a,b,c terms vanish by minimality; q,r are O(1);
and variations of I or1/R multiply already-vanishing lower terms.
Hence no omitted coefficient contributes at this degree.

Differentiate the first equality in y and the second in x, then
subtract. For m>=2 the result, divided by the nonzero factor m d,
is

    [(m+1)beta/I0+i n/R0] x^(m-1)
        +(m-1)gamma/I0 x^(m-2)y=0.

For m=1 only the first term occurs. The coefficient of x^(m-1)
cannot vanish because its imaginary part is n/R0!=0 and beta,I0
are real. This contradicts d!=0 even though the mode amplitude d
may itself be complex. Thus a solution with zero value is the zero
formal germ. For analytic coefficients, the analytic germ is zero;
the identity theorem extends equality on connected common domains.

This argument does not rely on convergence in the formal case.
It also works at a degenerate poloidal null: definiteness of the
flux Hessian is not required. The proof would not justify the same
assertion for general complex frequencies or complex backgrounds,
because the coefficient just used could then vanish.

## 2. Value dimension and the n=+/-1 Killing modes

At the null, the toroidal strain equation gives a0+i n b0=0.
Its space of admissible values therefore has complex dimension two.
The preceding injectivity shows that the analytic or formal mode
solution space has dimension at most two.

At n=1 the two listed actual Euclidean Killing modes are

    (a,b,c)=(1,i,0), (z,i z,-R).

Their null values have (a,c)-coordinates (1,0),(z0,-R0), whose
determinant is -R0!=0. They span the entire admissible-value space.
Any analytic or formal n=1 mode can therefore be matched in value
by a unique linear combination of these two fields. Subtracting
and using value-injectivity proves equality as a germ. Complex
conjugation gives n=-1 because the background is real. This proves
exhaustiveness, not just a count of two exhibited modes.

In particular all FORMAL n=+/-1 modes converge because they are
actual affine Killing fields. The source's more conservative statement
of formal value uniqueness is valid; it correctly avoids asserting
convergence for other frequencies.

## 3. Consequence and exact limits

For a globally single-valued analytic mode extending to a circular
magnetic axis, the allowed angular frequencies are integers.
Theorem4 removes non-Killing n=+/-1 modes. The earlier periodic
lifting argument removes a non-Killing n=0 component of a FULL
globally periodic linearized MHS solution, by averaging
K(delta psi)=-v(psi). Thus any remaining symmetry-breaking
linearized frequency has |n|>=2, with at most two complex axis-regular
strain modes at each such frequency.

There is no proved upper bound on those remaining integer frequencies,
nor a proof they are realized. Value-injectivity is not an existence
theorem for arbitrary admissible axis values. Further compatibility
can reduce the mode dimension to zero. No finite collection of Taylor
coefficients is being promoted to an actual mode.

The theorem does not apply to a mode defined only on an off-axis
annulus, and local angular germs need not be periodic. Accordingly
it does not establish general pressure finite type, classify all
local exceptional backgrounds, or replace X18's sufficient finite-rank
criterion. These distinctions are preserved correctly in the source.

## 4. Independent unrestricted degree-four matrix audit

The later Solov'ev calculations are also **accepted**, using only the
unrestricted p=-1 matrix and its exact polynomial certificates. The
earlier p=0 and p=1 parity restrictions do not exhaust the strain
system and were not used in this audit.

`audit_nonzero_modes.py` independently reconstructs all40-by45 matrix
entries from the cylindrical equations multiplied by R, with lambda
in place of i n and I=1. It uses sparse monomial-shift operations and
the explicit background derivatives q,r, without importing either
generating elimination script. All three components retain every
monomial through total degree4; all four equations retain every
monomial through degree3. The row and column orderings are checked
against the saved labels.

The audit verifies315 exact polynomial column identities: all45
columns for each of the three large value annihilators, and all45
columns for each of the four sparse normal-form certificates in
`runs/nonzero_normal_D4.json`. It independently confirms the first
normal row is2(a0+lambda b0). No parameter-dependent denominator is
discarded in these certificate identities.

For completeness, the older large singleton certificate has the
claimed common factor Q=(lambda^2+1)P(c,lambda^2), and its other
two singleton annihilators are lambda Q. Multiplication by2415919104
makes the highest coefficient of P equal-16(c-4)^2; at c=4 the next
coefficient is-1. Thus the interim finite frequency/dimension bounds
were correct. The stronger argument below supersedes them.

Outputs are `runs/nonzero_modes_independent_audit.{json,txt}`.
The lightweight run completed normally and left no process running.

## 5. Independent elimination and elementary arithmetic closure

`audit_nonzero_elimination.py` starts from the independently verified
normal rows, substitutes a0=-lambda b0 and reconstructs the three
2-by2 minors directly. It verifies the saved polynomial identities,
divides exactly by lambda^2(lambda^2+1)^2, and changes the even
lambda powers to t=lambda^2. The resulting three primitive integer
polynomials agree with the saved f1,f2,f3 coefficient by coefficient.
Their nonzero rational constants and signs agree with equation(5)
in `solovev_modes.md`.

The audit recomputes each pairwise resultant by explicitly building
its Sylvester matrix and evaluating its determinant over Q[t]; it
does not call the generating script's resultant routine. The three
primitive resultants agree exactly, with degrees25,31,29. Their
univariate gcd is independently computed, and two extended-gcd
Bezout identities are verified, establishing that their common
zero set is the zero set of t^4 H(t), not merely that this polynomial
divides each resultant. The primitive integer H has degree18,
leading coefficient4966400 and nonzero constant term.

Finally independent exact integer evaluation gives

    H(-n^2) mod7 for n=0,...,6: 2,6,4,4,4,4,6.

Therefore H(-n^2)!=0 for every integer n. The root exclusion does
not rely on a floating-point root finder, the completeness of an
algebraic factorization, or a modular upper-rank inference. The
modulus7 calculation is applied only to an already verified exact
integer eliminant. Outputs are
`runs/nonzero_elimination_independent_audit.{json,txt}`; the run
completed normally and left no process running.

The mathematical implication is valid even if polynomial degrees
specialize: a common finite c-root of two specialized polynomials
always forces their Sylvester resultant to vanish. For integer
|n|>=2, lambda!=0 and lambda^2+1!=0, so the minor prefactors may be
divided out. A nonzero axis value would then force all three f_i
to vanish, all resultants to vanish, and hence H(-n^2)=0, a
contradiction. Zero axis value forces the entire analytic/formal
mode to vanish by the separately proved value-uniqueness theorem.

## 6. Audit of the all-c spectral theorem and nonlinear-family corollary

`solovev_modes.md`, Theorem1 and Corollary2, are **accepted as stated**.

For every real c>0 in the specified shape family, the invariant-axis
certificate gives exactly the two n=0 Killing fields; value uniqueness
gives exactly the two complex Killing fields at each n=+1 and n=-1;
and the independently checked eliminant excludes every |n|>=2.
An actual globally single-valued analytic field has its ordinary
integer Fourier expansion on the rotational neighborhood. Fourier
projection preserves the equations and axis analyticity, so only
the six real Killing generators remain. This proves the full
global axis-regular V(B)=Killing conclusion for every c>0, rather
than only a generic parameter statement.

For the parameter-family corollary, suppose all earlier normalized
witness strain coefficients vanish. The coefficient at the next
parameter order in S_k B=0 is then exactly S_(k_m) B0=0, while
div k_m=0. Its global spatial analyticity, periodicity and extension
to the background circular axis let Theorem1 apply, proving that
k_m is Killing. Induction is valid at every order; it does not
assume a first-order nonsymmetric departure or existence of an
analytic parameter branch. Joint analyticity of an actual family
then turns the vanishing strain series into S_k=0, and [k,B]=0
supplies magnetic symmetry.

The final rotation argument is sound. Choose a compact regular
seed pressure torus strictly inside the common domain. Joint
analytic dependence gives uniform C1 closeness on a compact
tubular neighborhood, and the implicit function theorem gives a
nearby compact regular pressure level as a graph over the torus.
The normalized Killing witness is tangent to it. Completeness and
boundedness of its trajectories exclude a nonzero translation
or screw pitch, leaving a rotation about an axis which may move.

The restrictions are necessary: the mode theorem does not classify
local nonperiodic angular germs or modes singular at the axis;
the family corollary assumes coefficients on a common physical
domain and does not cover parameter-flat smooth families. It
does not prove an ambient finite-jet neighborhood theorem for
every c or universal local rank regularity. The source preserves
all these distinctions.
