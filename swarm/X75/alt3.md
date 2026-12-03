# No algebraic level-five orbit has a curvature pole with unbounded center slope

Assume that a level-five orbit is algebraic in the quotient, and take any place where both the squared curvature \(k=K\bar K\) and \(x=(g/K+\bar g/\bar K)/2\) have poles. In the notation of [X73's pole theorem](../X73/curvature_ends.md), put
\[
T=\lim k/x^2,\qquad z=\lim i\tau/x,\qquad S=z^2,\qquad
\beta=k(g/K-\bar g/\bar K)/2 .
\]
The next mixed-cubic identity uses the original units, in which \(\beta\) is purely imaginary and nonzero for a real orbit with \(w_0\ne0\).

**Theorem.** At every place over \(k=\infty\) of an algebraic level-five orbit with \(w_0\ne0\), the center slope \(x\) is bounded. This holds over \(\mathbb C\) for all profile constants. The proof excludes each residue of X73's alternative 3 by the third correction to the two level-five mixed cubic equations. It uses the unreduced rows throughout, including on an orbit with a one-sided vanishing quadrupole.

**Proposition.** At either zero-spin residue \(T=-9,583/5\), complex or real data require
\[
m_{GGG}+3\ell_{GG}\omega_G+\omega_G^3=0 .
\]
The left-hand side is the third derivative \(w_{GGG}/w\) at the axis. The third residue \(T=-57904/3711\) is impossible for real profile and axis data, including at nonreal places of their complexified orbit. For complex data alone, this residue fixes the square of \(8\beta T^2 (m_{GGG}+3\ell_{GG}\omega_G+\omega_G^3)\) to the nonzero value \(S P(T,S)^2\), with \(P\) defined below.

**Proof.** In a pointwise Frenet basis use \(\kappa=\sqrt k\) with \(\kappa/x\to k_0\), \(k_0^2=T\ne0\). The two mixed cubic rows both have nominal order \(x^6\) at this end. Their leading difference is used in X73's theorem. For their leading sum the exact row polynomials give, after multiplication by \(2k_0/i\),
\[
8\beta T^2(m_{GGG}+3\ell_{GG}\omega_G+\omega_G^3)+zP(T,S)=0 ,
\qquad
P=-855T^2+1160TS+170T+640S^2+12960S-62080 .
\]
The rows in original units are printed in [X73's edge transcript](../X73/coincident_edge.txt). For completeness [the checker](alt3_certificate.py) obtains the sum from the exported rows, keeping \(k_0,z,\beta\) and all profile parameters symbolic. The substitutions are valid for arbitrary Puiseux ramification by X73's leading-coefficient calculation, using \(Dx/x^2\to-1\).

At \(S=0\) the second summand vanishes. On the remaining residue \(S=(64-29T)/16\), direct substitution gives \(P=-15T(57T+1864)\ne0\) and \(S>0\). Hence \(z\) is a nonzero real number even at a nonreal place. The second summand is real and nonzero. The first is purely imaginary if the initial data and profiles are real. This contradicts the equation and proves the assertions. \(\square\)

## The two zero-spin residues

Set \(U=h_F(\ell_{GG}+\omega_G^2)+\ell_{FF}\). Both residues force
\[
2m_{FFG}=(\omega_F^2/2-\ell_{FF})\omega_G .
\]
At \(T=-9\), \(U=-352/81\). At \(T=583/5\), \(U=-628008/339889\).

Indeed, specialize the complete residual polynomials at \(\ell_{FG}=-\omega_F\omega_G/2,\ m_{FGG}=-\ell_{GG}\omega_F,\ m_{GGG}=-3\ell_{GG}\omega_G-\omega_G^3\). The first two identities are from X73. Evaluate the cubic and quartic \(H\) tensors on the Frenet normal by summing their complex harmonics. Each monomial of the result has the form
\[
 c\,\kappa^a x^b\beta^p\prod Q_j^{e_j}\bar Q_j^{f_j},
\]
where \(c\) involves only profiles. At these residues its order in \(x\) is at most \(a+b+\sum_j(1+j)(e_j+f_j)\). Once the full polynomial identities above are applied, the largest such orders are five and seven for the cubic and quartic. Their coefficients are given by replacing \(\kappa/x\) by \(k_0\) and \(Q_j/x^{j+1},\bar Q_j/x^{j+1}\) by \((-1)^j j!\). The two coefficients in the [exact transcript](alt3_certificate.txt) are nonzero scalar multiples of the asserted relations. Since every coefficient of higher weight is already zero before evaluating these limits, subleading terms in the jets cannot alter the argument.

## The indicial equations

For a zero-spin end use \(t=1/x\), put \(k=T u^2/t^2,\ i\tau=v/t\), and choose \(u(0)=1,\ v(0)=0\). Variables may initially be Puiseux in \(t\). Write \(E=t\,d/dt,\ y=\beta/k\). The level-two equation for \(x\) and the two Frenet quadrupoles \(c,d\) give
\[
q=Dt=1-h_Ft^2+2tyv-(ty)^2,\quad
tc,td=\tfrac12\big(1+q-q\,E\log u\ \pm(ty-v)\big).
\]
The scaled Bishop jets \(C_j=t^{j+1}Q_j\) in the pointwise Frenet frame obey
\[
C_{j+1}=q(E-j-1)C_j+2v C_j
\]
and the barred jets have the opposite sign in the last term. Thus all four normalized rows \(\mathcal C_3,W_{11},W_{12}+W_{21},W_{21}-W_{12}\) are analytic differential expressions in \(t,u,v\) involving only Euler derivatives and \(u^{-1}\). Linearize each initial equation at \(u=1+A t^\lambda,\ v=B t^\lambda\). There is no contribution from \(q\) at this order in the linearization of the initial form. Thus \(\delta C_0=(-\lambda A-B)/2\), \(\delta\bar C_0=(-\lambda A+B)/2\), and
\[
\delta C_{j+1}=(\lambda-j-1)\delta C_j+2B(-1)^j j!
\]
with opposite sign for \(\delta\bar C_j\). The [checker](alt3_certificate.py) inserts these expressions into all four leading equations. The gcd over \(\mathbb Q[\lambda]\) of the six two-rowed minors is \(\lambda-5\) at \(T=-9\), and 1 at \(T=583/5\). In particular no first nonintegral Puiseux term is possible. At such a first exponent, lower terms are integral, and the coefficient equation is homogeneous with precisely this matrix. At \(T=-9\), only the order-five spin coefficient could escape the two-column equations. On either branch \(Dt\to1\), so the primitive of \(ds=dt/q\) is holomorphic with nonzero derivative in \(t\). All the intrinsic quotient generators are rational in these functions and their Euler derivatives. Hence their series are integral Laurent in \(t\); conversely \(t=1/x\) lies in their function field. The ramification index in \(t\) is one on the normalization, and \(k\) has order two there.

## The complex spinning end

For the rest of the proof use a constant complex spatial dilation. It multiplies \(\beta\) by the cube of the dilation and preserves the dimensionless \(T,z\). Take \(\beta=1\) in the two zero-spin cases. On the spinning end take \(\beta=z\), put \(S=\beta^2=(64-29T)/16\) and write \(v=\beta V\), \(V(0)=1\). This covers both square roots of \(S\). The mixed sum proved above fixes
\[
m_{GGG}=-3\ell_{GG}\omega_G-\omega_G^3-P(T,S)/(8T^2).
\]
The specialization of the full harmonic rows at these three mixed profile relations is again made before taking weights. The radial cubic \(H\) equation, at weight five, fixes
\[
 \ell_{FF}+h_F(\ell_{GG}+\omega_G^2)=-18122007/231616 .
\]
The radial quartic \(H\) equation, at weight seven, gives
\[
 54251640h_F-463232\ell_{FF}\omega_G-926464m_{FFG}+76089475\omega_G=0.
\]
Both coefficients are in the common transcript. Thus these two profile variables can again be eliminated with constant nonzero pivots.

For the indicial equation let \(u=1+A t^\lambda,\ V=1+B t^\lambda\). The unbarred scaled jets have constant terms \(c_0=1-\beta/2,\ c_{j+1}=(2\beta-j-1)c_j\). Their linear variations satisfy
\[
e_0=(-\lambda A-\beta B)/2,\qquad
e_{j+1}=(\lambda-j-1+2\beta)e_j+2\beta Bc_j .
\]
Negating \(\beta\) gives the barred jets. Substitute these expressions in the four leading equations, with \(u^a\) varied by \(aA\). The trace \(W_{11}/i\) and the sum of the two mixed \(W/i\) rows each have a common factor of \(\beta\); the other two are even in \(\beta\). Cancelling that fixed nonzero factor leaves four rational rows. The checker works modulo \(\beta^2-S\) and verifies that the other parity vanishes identically. The gcd of the two-rowed minors is 1 over \(\mathbb Q[\lambda]\). The same first-fractional-exponent argument therefore gives Laurent expansions in \(t\).

## A contradiction by order three at every residue

Write \(P=(W_{12}+W_{21})/i,\ N=(W_{21}-W_{12})/i\) in the pointwise Frenet frame. Use \(H_3,H_4\) for the radial contractions of the two \(H\) polynomials. For each row, discard the common frame factor \(k_0\) when its powers of \(k_0\) are all odd, divide the odd rows by \(\beta\) on the spinning end, and multiply by \(t^d\), where \(d\) is its nominal pole order after the three profile relations at the start of the relevant case. In the row order \((\mathcal C_3,W_{11},P,N,H_3,H_4)\), these orders are \((6,5,6,6,5,7)\). The initial coefficients vanish by the preceding calculations.

The exact recurrence uses \(y=\beta t^2/(Tu^2)\) in the displayed \(q,C_j\) formulas. At each of orders \(j=1,2,3\), the \(\mathcal C_3,W_{11}\) coefficient equations determine \([t^j]u,[t^j]V\) by a two-by-two rational linear solve, with \(V=v\) on the zero-spin ends. Their matrix is the corresponding pair of indicial rows at \(\lambda=j\) and has nonzero rational determinant for all nine solves. Substituting the solution makes both rows exactly zero as polynomials in the still-free profiles.

The next table gives four quantities from the other rows. The coefficient of \(t\) in \((P,N)\) is a rational matrix on the column \((\ell_{GG}+\omega_G^2,h_F\omega_G)\). The second column in the table is its determinant. Both entries of the column must vanish. After \(\ell_{GG}=-\omega_G^2\), the radial \(H_3\) coefficient at order one is \(a h_F\omega_G+b h_{FF}\omega_G\), with \(b\) in the table. Hence \(h_{FF}\omega_G=0\) also. The order-one radial \(H_4\) coefficient now fixes \(m_{FFF}\). Substitute this value and \(\ell_{GG}=-\omega_G^2\) into the order-three coefficient of \(P\) and reduce it modulo \((h_F\omega_G,h_{FF}\omega_G)\).

| \(T\) | determinant | \(b\) | \(m_{FFF}\) | remainder of \([t^3]P\) |
|---:|---:|---:|---:|---:|
| \(-9\) | \(257600/3\) | \(36\) | \(6272/729\) | \(-136/135\) |
| \(583/5\) | \(-7799405840272/1013005\) | \(-2332/5\) | \(147616240/54042351\) | \(-297102433852/45885015\) |
| \(-57904/3711\) | \(791338798074851844800/369096745276971\) | \(231616/3711\) | \(-4627364211/9525208\) | \(204740771511825982669/104020760442060\) |

Every remainder is a nonzero rational constant. The computation keeps \(h_F,h_{FF},h_{FFF},h_{FFFF},\omega_G,\ell_{GG},m_{FFF}\) free until their listed equations are imposed. All eliminated profiles have numerical nonzero coefficients. Thus no specialization escapes the three contradictions. The absence of a first fractional term means they cover every ramification order on the compact normalization. Together with X73's complete list this proves the theorem. \(\square\)

The [exact checker](alt3_certificate.py) and its [transcript](alt3_certificate.txt) use rational arithmetic. As an internal control, a second expansion forms the uncollected \(K,\bar K,g,\bar g,Q_j,\bar Q_j\) jets on three representative curves, setting the remaining free parameters to zero after the symbolic eliminations. Evaluating the original harmonic polynomials reproduces the displayed three nonzero remainders and the vanishing \(\mathcal C_3,W_{11}\) coefficients. From the repository root run:

    swarm/sw run X75 swarm/X75/alt3_certificate.py --row all --order 3 --concise
