# The critical locus at every choice of the lower constants

Work over characteristic zero on the complexified chart \(K\bar K Q\bar Q w_0\ne0\) of M126, Proposition 7.1. Bars are independent in the complexification. Fix the seven parameters of its vector field \(X\). The nine state variables are \(K,\bar K,g,\bar g,Q,\bar Q,Q',\bar Q',J\). The actual quotient by constant frame rotations has complex dimension eight. The section \(K=1\) gives an algebraic chart, by the weights \(1,-1,1,-1,2,-2,2,-2,0\). Write \(D=X\) on rational functions. All state differentials below hold the seven parameters fixed.

## Recovery of the cubic

Put
\[
 a=g/K,\quad b=\bar g/\bar K,\quad \delta=K\bar g-\bar K g=w_0/(2i),\quad
 A=(1,a),\quad B=(1,b).
\]
Thus \(b-a=\delta/(K\bar K)\ne0\). Let \(m\) be the symmetric trilinear form given by the third derivative of \(\log w\) in the fixed \(F,G\) coordinates. Its four independent components are \(m_{FFF},m_{FFG},m_{FGG},m_{GGG}\).

**Lemma 1.** At any point where \(Da\,Db\ne0\), the two mixed cubic \(W\) equations and their first arclength derivatives determine \(m\) uniquely. This is precisely the invertibility guard for these four equations.

**Proof.** In the Bishop plane the column \((F_1,G_1)\) is \(KA\bar\zeta+\bar K B\zeta\). The unknown cubic contributes \(w_0 m((F_1,G_1)^3)/6\) to \(w(F,G)_3\). The quintupole changes only the pure harmonics of \(W_3\), by the bracket computation in M126, Lemma 4.2. Evaluate the mixed residuals with \(m=0\) and divide their coefficients of \(\zeta\bar\zeta^2,\zeta^2\bar\zeta\) respectively by \(w_0 K^2\bar K/2,w_0 K\bar K^2/2\). Denote the results by \(P,T\). These rational scalar functions on the quotient are given explicitly by the two rows L5_W12 and L5_W21 of the supplied export, with the jet substitutions from \(X\). The equations along a solution say \(P=m(A,A,B)\) and \(T=m(A,B,B)\).

Set \(\alpha=Da/(b-a)\), \(\eta=Db/(b-a)\). Then \(DA=\alpha(B-A)\) and \(DB=\eta(B-A)\). Constancy of \(m\) gives
\[
 DP=2\alpha(T-P)+\eta(P-m(A,A,A)),\qquad
 DT=\alpha(m(B,B,B)-T)+2\eta(T-P).
\]
Together these determine all four components in the basis \(A,B\) exactly when \(\alpha\eta\ne0\). Solving in that basis and then changing back defines a rational tensor \(M\) on this open set. Multiplying the undifferentiated equations by the normalizing factors, and differentiating those products, gives the same linear system up to invertible row operations. \(\square\)

On a real non-Killing arc one can always use this guard on a subarc. Indeed \(b=\overline a\). If \(a\) is constant then so is \(b\), so \(K\bar K=\delta/(b-a)\) is constant. Put \(c=\bar KQ/K\), \(d=K\bar Q/\bar K\). The level-two identities are
\[
 Da=h_F-a^2-2(b-a)c,\qquad Db=h_F-b^2+2(b-a)d .
\]
They make \(c,d\) constant as well. Now \(DK/K=a-2c\) is constant, giving constant torsion and the Killing data of Lemma 6.1. If \(a\) varies, its derivative has only isolated zeros on the analytic arc. Over \(\mathbb C\), setting just \(Da\equiv0\), \(a=a_0\), forces \(Q=(h_F-a_0^2)K^2/(2\delta)\). A constant cubic proportional to the cube of the linear form annihilating the stationary slope would then lie in the kernel of both equations and all their derivatives. The level-four equations exclude a moving solution there and on the barred counterpart. Thus every moving complex orbit on the chart also has a subarc in the cubic guard. [Stationary-slope theorem](one_slope.md)

With \(M\) substituted, solve the L5_H22 equation for \(h_{FFFF}\), and call the result \(L\). Its coefficient is \(-(K\bar K)^2/4\), from \(-h_{FFFF}F_1^4/24\). In this substitution all differentiations used to compute the quintupole jets had the profile coefficients held constant. The rational functions obtained *after* these computations can be differentiated as functions of state. Set
\[
 \Phi=(w_0,\Xi_4,M_{FFF},M_{FFG},M_{FGG},M_{GGG},L),\qquad
 \mathcal P=(\Phi,D\Phi).
\]
The following equivalence also proves pointwise consistency of the seven original rows everywhere on the cubic guard.

## Why one scalar \(H\) equation suffices

**Compatibility lemma.** Fix a state of \(X\) and put \(h_{FFF}=\Xi_4\) there. The seven level-five rows on the five new constants have coefficient rank
\[
 3+\mathbf 1_{\{Da\ne0\}}+\mathbf 1_{\{Db\ne0\}}.
\]
Where \(Da\,Db\ne0\), the system is consistent and its unique solution is \((M,L)\). Along an integral arc of \(X\) in this open set, the original level-five system is equivalent to constancy of \(\Phi\).

**Proof.** Write \(E=W-w(F,G),\ R=H-h(F,G)\), where \(W\) here is the spatial scalar, and define \(\{f,g\}=\det(\nabla f,\nabla g,\mathbf B)\). The profile relation \(h_G=G(\log w)_F+h(\log w)_G\) and the vacuum identity \(\mathbf B(W)=\{F,H\}\) give the exact equality
\[
 \{F,R\}=\mathbf B(E)-h_G E+w_G R.
\]
These identities apply to the harmonic near-axis jets to the indicated order. A chosen Taylor polynomial of \(\log w\) can be extended arbitrarily, then \(h_G-h(\log w)_G=G(\log w)_F\) with the given \(h(F,0)\) extends the prescribed \(h\) jets. [M126, Section 2 and Proposition 2.2](../M126/lane/result.md)

Follow the state for a short time by \(X\), freezing all the profiles at their chosen values. On that arc \(E_0,E_1,E_2,R_0,R_1,R_2\) vanish by construction of \(X\). At the selected point, \(R_3=0\) by the choice of \(\Xi_4\). The pure terms of \(E_3\) vanish along the arc after the quintupole solve. Suppose that the two mixed coefficients of \(E_3\) vanish at the point as well. At transverse degree three the displayed identity becomes
\[
 \det(\nabla_\perp F_1,\nabla_\perp R_4,\mathbf B_0)=D E_3.
\]
Here \(\mathbf B_0\) is the unit axis tangent. The transverse transport of \(E_3\) vanishes at the point because the entire polynomial is zero there. An arclength derivative of \(R_3\) is parallel to \(\mathbf B_0\) in this determinant. This is why one may freeze \(h_{FFF}\) even at a point where \(D\Xi_4\ne0\). The mixed \(E_3\) rows themselves are independent of \(h_{FFF}\), also visible directly in the supplied export.

If \(D E_3=0\), the normal derivative of \(R_4\) along the kernel of \(dF_1\) vanishes. Thus \(R_4=\lambda F_1^4\). Its \(22\) coefficient fixes \(\lambda\), since \(K\bar K\ne0\). Conversely, if \(E_3=R_4=0\) at the point, the identity implies \(D E_3=0\) there. The level-five system is therefore equivalent pointwise to the two mixed \(E_3\) rows, their two derivatives with the profiles fixed, and \(H_{22}=0\). The first four rows have precisely the rank and consistency on the guard given by Lemma 1. Away from the guard, apply the same equivalence to differences of upper constants. The two mixed values are independent, and precisely one more pure value is detected for each nonzero slope derivative. The free quartic \(h_{FFFF}\) always fixes the radial coefficient. This gives the rank formula on the whole chart.

On the guard, constancy of \(\Xi_4,M,L\) on an arc consequently suffices for all seven rows and for level four. Conversely the constant profiles of any solution equal these recovered functions. \(\square\)

As a control, direct evaluation of the seven original rows gives ranks \(3,4,4,5\) on the four possible zero patterns of the slope derivatives. For the three deliberately singular test states, the augmented rank is one higher than the coefficient rank. This illustrates the pointwise consistency issue on the complement of the guard. [Direct check](compatibility_check.py) and [transcript](compatibility_check.txt)

## A determinantal obstruction

On the guard define \(E_j=\{\operatorname{rank}d\mathcal P\le j\}\). Equivalently, impose all \((j+1)\)-rowed minors on the section \(K=1\) and clear the nonzero denominators. These definitions use no level-five constants or prescribed value of \(h_{FFF}\).

**Theorem 2.** Every moving level-five orbit in this chart lies in \(E_7\) wherever the guard holds. Each such orbit meeting the complement of \(E_6\) has an algebraic curve as its Zariski closure in the frame quotient. Every transcendental orbit lies wholly in \(E_6\) on the guard. For **each** choice of the seven lower constants and **each** \(w_0\ne0\), \(E_7\) is a proper algebraic subset of the guarded fixed-\(w_0\) chart. The same properness holds on its stellarator-symmetric section at symmetric constants, using differentials in the full state space.

**Proof of the obstruction.** On a solution \(\Phi\) is constant, and \(D\Phi=0\). The orbit lies in one algebraic fiber of \(\mathcal P\). At a point with an \(r\)-rowed nonzero minor, that fiber has local dimension at most \(8-r\), by the implicit function theorem applied to those rows. A nonconstant analytic orbit has irreducible Zariski closure of dimension at least one, and this closure lies in the fiber on the open chart. Its dimension therefore equals one if \(r=7\), while \(r=8\) precludes such an orbit. The same proof uses complex analytic continuation of a real analytic germ.

**Proof of uniform properness.** Use a scale \(T\) with integer weights as follows.

| Quantity | Weight |
|---|---:|
| \(K,\bar K\) | \(-1\) |
| \(g,\bar g\) | \(1\) |
| \(Q^{(n)},\bar Q^{(n)}\) | \(2+2n\) |
| \(J\) | \(8\) |
| \(w_0\) and the seven lower constants | \(0\) |
| inferred \(\Xi_4,L\) | \(16,22\) |
| inferred \(M_{F^{3-j}G^j}\) | \(18-2j\) |

Each state coordinate is multiplied by \(T\) to its weight. The arclength derivative has weight increment two. These assertions about highest parts are exact checks on the supplied rational polynomials. The table entry for a fixed lower constant means it is held unchanged. In \(Q'',\bar Q'',\operatorname{Im}(\bar Q Q'''),\Xi_4\), the highest weights are \(6,6,10,16\), with respectively \(10,10,34,122\) terms. None contains a lower constant. The \(h_F K\) term of \(g'\) is below the highest weight. The two mixed \(W\) rows and the \(H_{22}\) row have highest weights \(15,15,18\), including the indicated weights of the inferred constants. These highest parts also contain no lower constant. The selection and weight checks are in [fiber_rank.py](fiber_rank.py).

Let \(S_T\) be this state scaling. Then \(T^{-2}(dS_T)^{-1}X(S_Tx)\) tends coefficientwise to the highest-part field. The inverse denominators in the flow are coordinate monomials. Substitution of the flow jets, differentiation and the row solves therefore give the highest-part \(\mathcal P\) in the limit after each output is divided by its indicated power of \(T\), with two added for a derivative. This follows directly by the quotient rule on the open set where the highest-part row solves are invertible. The same limit holds for the state Jacobian pulled back by \(S_T\). Thus a nonzero minor at a point of this limiting map is a nonzero leading coefficient for **every** specialization of the lower parameters.

For the ordinary test use \(K=1,\ g=1+2i,\ Q=2+3i,\ Q'=4+5i,\ J=6\), with honest complex conjugates. Here \(w_0=8\). Use all columns except the \(K\) column and take the seven \(\Phi\) rows and \(D\Xi_4\). The highest-part determinant is \(2575051\bmod 67108837\), with \(i=55262216\bmod 67108837\). The linear solves are invertible at that residue. Reduction of the characteristic-zero rational value is therefore defined and nonzero. The sum and derivative arithmetic uses exact field operations. The complete matrix is in [fiber_rank.txt](fiber_rank.txt).

For the symmetric test use \(K=1,\ g=2i,\ Q=3i,\ Q'=5,\ J=0\). The seven undifferentiated rows have rank six. Replacing \(L\) by \(D\Xi_4,D M_{FFF}\) in the seven-row list gives eight rows with determinant \(55513663\) in the same field. The scaling preserves the symmetric section. [Symmetric matrix](fiber_symmetric.txt)

To vary \(w_0\), multiply \(K,\bar K,g,\bar g\) in the highest-part model by the same nonzero scalar \(\lambda\), leaving the quadrupole state fixed. This commutes with its field and multiplies \(w_0,\Xi_4,M,L\) by \(\lambda^2,\lambda^{-4},\lambda^{-6},\lambda^{-6}\), respectively. These homogeneities are checked termwise by the same program. The rank and the cubic guard are preserved. Over \(\mathbb C\) the test therefore works for every \(w_0\ne0\). For real \(w_0\) of the opposite sign one may also reflect the leading real data, swapping barred and unbarred coordinates and negating \(J\). The determinant rank is unchanged, since the two mixed rows are exchanged and the normalized scalar outputs transform by an invertible change of rows. Positive real amplitude and the real \(T\) scaling then give real witnesses. This proves properness as claimed. \(\square\)

**Level-four control.** In the full equations at the symmetry point of M132's \(P_*\), the undifferentiated rank is six and the prolonged rank is eight. The determinant is \(35282989\bmod 67108709\) for the same row choices as in the symmetric test. The coordinates here are the reductions of the number-field point, so the nonzero determinant lifts to characteristic zero. In particular this obstruction cuts out even the symmetry point of an actual moving level-four orbit, at the exceptional constants that produced it. [Matrix](fiber_pstar.txt) and [M132's exact point](../M132/lane/exact_point.json)

## Restrictions on the upper profile values

**Proposition 3.** Fix any seven lower parameters and any \(w_0\ne0\). On the seven-dimensional fixed-\(w_0\) quotient, \(D\Xi_4=0\) is an irreducible hypersurface and \(D^2\Xi_4\) is nonzero on its generic point. Thus \(Y=\{D\Xi_4=D^2\Xi_4=0\}\) has dimension at most five. In the six-dimensional space of upper profile values \((h_{FFF},m,h_{FFFF})\), the closure of the values supporting a moving level-five solution on the chart has dimension **at most four**. For transcendental orbits the bound is **three**.

**Proof.** Use X64's quotient coordinates
\[
 t=(K\bar K)^{-1},\ a=g/K,\ c=\bar KQ/K,\ d=K\bar Q/\bar K,\ 
 u=Q'/Q,\ v=\bar Q'/\bar Q,\ j=i J/(Q\bar Q).
\]
Here \(b=a+\delta t\). The coefficient ring \(R=\mathbb C[t^{\pm1},c^{\pm1},d^{\pm1},a,u,v]\) is a unique factorization domain. Remove only monomial units from the numerators of \(D\Xi_4,D^2\Xi_4\) as in X64's universal generator. Write the first as \(A j^2+B j+C\). The coefficient of \(u\) in \(A\) is the unit \(48t^3c^3d^3\), and \(A\) is affine in \(u\). In particular \(A\) itself is irreducible in \(R\).

In these coordinates the scaling of Theorem 2, with the weights divided by two, gives all six base variables weight one and \(j\) weight two. The highest base degrees of \(C,B,A\) are \(14,12,10\). Their homogeneous parts are independent of the seven lower parameters, as are those for the second numerator (degrees \(18,16,14\)). First use \(\delta=1\). On the line \((t,a,c,d,u,v)=(1,2,3,5,u,7)\), the highest part of \(A\) vanishes at \(u=56/3\) while the highest part of \(B\) is \(-632661000\) there. Thus \(A\) cannot divide \(B\) for *any* lower parameters, since leading parts multiply in the Laurent ring. The quadratic is primitive. On the same line the highest discriminant \(B_{\rm top}^2-4A_{\rm top}C_{\rm top}\) is squarefree of degree six. It cannot be a square in the base fraction field. Indeed a polynomial square in that field has a polynomial square root by unique factorization, and its line restriction is a square. A square discriminant for the full quadratic would have a square highest part, again by multiplicativity. This proves irreducibility by the quadratic criterion and Gauss's lemma. The highest parts of the first and second quadratics at \(u=1\) on this line have degree two in \(j\) and gcd one. Consequently the first cannot divide the second.

For every other \(\delta\ne0\) the amplitude scaling in Theorem 2 maps the leading systems into each other, and replaces \(t\) by \(t/\lambda^2\) with \(a,c,d,u,v,j\) unchanged. Clearing monomial units preserves the divisibility and square tests. The coefficient of \(u\) in \(A\) above is universal also before this scaling. All calculations for this proof are over the rationals. [Checking program](first_derivative.py) and [transcript](first_derivative.txt)

The two equations therefore cut a set of dimension at most five. Map \(Y\) on the cubic guard to \((\Xi_4,M,L)\). The set of values with a fiber of dimension at least \(d\) has closure of dimension at most \(5-d\), by stratification by fiber dimension and the dimension formula. A moving solution supplies an algebraic fiber of dimension at least one, and a transcendental orbit supplies one of dimension at least two. This gives the claims for every fixed lower parameter point. The determinantal obstruction in Theorem 2 can be evaluated directly in state without an elimination in the upper constants. \(\square\)
