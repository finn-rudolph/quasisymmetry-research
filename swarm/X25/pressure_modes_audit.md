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
