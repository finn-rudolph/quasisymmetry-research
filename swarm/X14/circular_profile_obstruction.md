# Reciprocal speed on a circular axis: full order-two freedom

Status: written proof with exact operator and leading-coefficient identities checked. The full arctangent Phi4 expansion timed out and is not used in this proof.

## Proposition and scope

Fix real constants k,j with k*j!=0. On a generic reflection-planar
closed-line tower, let t=1+s>0, sigma=1/t and kappa=k. Suppose P1=P!=0.
Then no smooth local tower can satisfy Phi3 and Phi4 on an open interval,
even with arbitrary smooth g2 and all permitted order-two/three constants.
This is a restriction on TWO axis functions. It is neither a general
planar-S5 obstruction nor a claim excluding all finite K30 jets.

Use X1's local order-two phase/dilation gauges to put lambda2=0 and
remove the g2 component proportional to sigma=1/t. These transformations
leave sigma,kappa,j1,P1 unchanged. The c2 sine constant remains arbitrary.
The highest odd constants c3,j3 do not affect Phi4 by X1's proved lemma
`planar_odd_constants.md`. Thus they may be set to zero for this test.

## Exact order-two equation

Write D=t d/dt and a=j k^2. For arbitrary g2, the sine-one coefficient
of d_s Phi3 is

    L[g2]+f t,
    L=(1/(k^2 t)) D(D^2-1)
      +(j^2 k^2/t^3)(D-2)(D^2-1),
    f=(-4P k^4+2P k^2+3k^2+3)/(2k^4).

The c2 constant is absent. This identity follows directly from the
order-two eliminated equations; `euler_g2.py` gives an exact independent
operator reconstruction. The operator is linear and of order at most
three in g2: X2 is affine in g2 and its first derivative, Phi3 adds one
derivative, and d_s adds one more. Its coefficients can therefore be
reconstructed from four monomial probes; the script separately checks
two more. The two different powers t^(m-1),t^(m-3) must remain separate.
They are not a single Euler indicial polynomial.

Let G=-k^2 f/6. The complete real solution of L[g2]+f t=0 is

    g2=G t^2+A t+B/t+C Z(t),
    Z(t)=-1/2 + (a/(2t)+t/(2a)) atan(t/a).

Indeed (D^2-1)Z=t^2/(t^2+a^2). After setting y=(D^2-1)(g2-Gt^2),
the homogeneous equation is

    (t^2+a^2)D y-2a^2 y=0,

whose general solution is a constant times t^2/(t^2+a^2). The remaining
homogeneous Euler equation has basis t,1/t. These are three independent
solutions, so the formula is complete for a regular third-order ODE.
The branch choice of atan changes A and B only. In the chosen gauge B=0.
This explicit formula is real analytic throughout t>0 and extends every
smooth local solution there uniquely.

## Order-four leading term

For the particular g2=Gt^2, c2=0, the exactly reconstructed Phi4 obeys

    d_s Phi4 = sin(2z) *
      [-2j^2(P^2 k^8+k^4-k^2-2)/k^2
       -3P(k^2+1)t^2/k^2].

See `selfsimilar_obstruction.md` and its independent modular check.
Changing g2 by A t+B/t+C Z(t), and allowing any fixed c2, changes the
sine-two coefficient by O(t) as t tends to positive infinity. The claim
includes differentiated asymptotics; all derivatives of the changed
coefficient have the corresponding symbol bounds. Here is a direct
order argument in the oriented Frenet frame:

* X1 has planar components O(t), constant binormal component; X1' has
  planar O(1) and zero binormal component. The frame angular speed k/t
  reduces all these growth orders under differentiation.
* The change delta g2 is O(t), with its mth derivative O(t^(1-m)). The
  change from c2 in T2 is likewise O(t). The normal equation divides
  by sigma^2*k=O(t^-2) after a derivative and a factor sigma=O(t^-1).
  The mean force equation has the same order. Consequently delta X2
  has planar O(t) and binormal O(1). Baseline X2 has planar O(t^2),
  binormal O(t).
* In the equation for T3, changed products X1' dot X2_z and X2' dot X1_z
  are O(t), so division by sigma gives delta T3=O(t^2). The normal
  equation and its denominator give delta Pn3=O(t^2). The Jacobian
  equation has constant denominator sigma*A_normal=1/k and gives
  delta Pb3=O(t). Baseline X3 has planar O(t^3), binormal O(t^2).
* Phi4 consists only of X1,X3 products and X2,X2 products with one
  s derivative and an angular derivative. Subtracting the baseline
  changes its planar part by O(t^2), its binormal part by O(1).
  The final s derivative therefore changes d_s Phi4 by O(t).

These bounds remain valid after any fixed number of t derivatives
because the explicit arctangent solution has asymptotic power expansions.
In particular the t^2 leading coefficient is unaffected by every
homogeneous solution and by every c2.

All reconstructed X1,X2,X3 and Phi4 are real analytic on t>0. If Phi4
vanishes on any open subinterval, the identity theorem makes it vanish
on all t>0. Dividing its sine-two coefficient by t^2 and taking the
limit gives -3P(k^2+1)/k^2=0. For real nonzero k this forces P=0,
contradicting the hypothesis.

## Limits

The argument uses the exact reciprocal-speed, constant-curvature axis
profile on an interval, not merely its finite Taylor projection. The
extension to t=infinity is analytic continuation of the local equations;
it asserts neither a physical large domain nor periodic closure.
For unrestricted sigma and kappa the reduced ODE changes and the
asymptotic comparison is unavailable. General planar S5 near K30 remains
unresolved by this proposition.

## Exact implementation audits

`runs/euler_g2.txt` verifies both operator factors, with independent
monomial probes. `runs/circular_leading.txt` verifies the t^2 coefficient
exactly with g2=G*t^2+A*t+B and arbitrary c2; the asymptotic order argument
above handles the full arctangent term. `runs/check_selfsimilar.txt`
compares the baseline formulas against every general X1 Phi equation
at K16 and K30 over both primes. `circular_order3.py` independently
constructs the full arctangent data in a rational function field: exact
order2/3 construction checks and Phi3=0 passed, but computing the complete
Phi4 expression timed out after600s. The partial run is supplementary
and is not represented as a completed compatibility calculation.
