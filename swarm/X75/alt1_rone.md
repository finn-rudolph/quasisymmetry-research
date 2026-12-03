# The decay exponent one at \(h_F=0\)

**Proposition.** Suppose \(h_F=0,\ w_0\ne0\), and \(k\) has an
alternative-1 pole on a Puiseux solution of the levels through five.
The minimum decay exponent of \(x,\ell\) in \(u=1/k\) cannot equal one.

**Proof.** Set \(\beta=1\) by a constant spatial dilation. Put
\(x=u X(u)\), \(\ell=u L(u)\); \(X,L\) below denote the finite
limits. One of them may be zero. The derivation is
\(D=-u^2 L(u)\partial_u\). Since every positive Euler derivative
of a bounded Puiseux function tends to zero,
\[
 z=k(x^2+Dx)=u\{X(u)^2-L(u)(X(u)+u X'(u))\},\qquad
 \lim z/u=Z=X(X-L).
\]
The proof permits \(Z=0\), and permits \(x\) or \(z\) to vanish
identically. For the two Frenet quadrupoles and their Bishop jets,
write \(q_{\pm,j}=\lim Q_\pm^{[j]}/u^{1+j}\). Kinematics gives
\[
 q_{\pm,0}=(2X-L\pm(1+Z))/4,\qquad
 q_{\pm,j+1}=[-(j+1)L\pm(1-Z)]q_{\pm,j}.
\]
These formulas use only upper orders, so remain valid when a
nominal leading coefficient cancels.

Use the necessary profile equations for the slow-spin range at
this exponent. With \(o=\omega_F\), \(g=\omega_G\), \(l=\ell_{FG}\),
they are
\[
 h_F=h_{FF}=h_{FFF}=h_{FFFF}=0,\quad
 \ell_{FF}=-o^2+6o-12,\quad m_{FFF}=2o^3-18o^2+54o-48,\quad
 m_{FFG}=-(4o-10)l-(2o^2-8o+6)g.
\]
These are constant terms of the normalized original rows.
[Slow-spin face generator](alt1_zero_slow.py),
[coefficient output at \(r=1\)](alt1_zero_slow4.txt).

Take \(t=\sqrt u\) and set \(K=\bar K=1/t\) in the Frenet frame.
For \(H_{n,j}\) use the coefficient of \(P^{n-j}T^j\) after the
polarization \(\zeta=P+T,\bar\zeta=P-T\). The same notation \(W_{3,j}\)
uses the two mixed cubic harmonics. The lowest powers of \(t\) in
the three rows \(\mathcal C_3,H_{3,0},H_{4,0}\) yield polynomials
\(F_1,F_2,F_3\in\mathbb Q[X,L,o]\), independent of any other lower
or upper coefficient. That extraction first collects all terms
in \(x/u\) and \(Q_\pm^{[j]}/u^{1+j}\) at given \(t\)-degree,
inserting constant profile identities *before* selecting the
lowest degree. Each selected term then admits the displayed limits.
The explicit polynomials are the three corresponding rows in the
[face transcript](alt1_rone.txt).

The trace and \(W_{3,0}\) next give two homogeneous linear equations
for \((g,l)\). Adjoining the determinant to \((F_1,F_2,F_3)\)
gives the unit ideal over \(\mathbb Q\); thus \(g=l=0\), also
\(m_{FFG}=0\). Substituting these exact profile zeros in the original
rows, their next lowest terms include
\[
 4\ell_{GG}(X^2-1)=0,\qquad
 -2\{L\ell_{GG}+8X(o-2)\ell_{GG}+4X m_{FGG}\}=0.
\]
Adjoining \(X(X^2-1)\) to the three base polynomials also gives the
unit ideal. It follows that \(\ell_{GG}=m_{FGG}=0\). After these
substitutions the next lowest trace term, at \(t^4\), is
\[
\begin{split}
 F_4={}&2L^3X+(3o-11)L^2X^2+(43-11o)L^2\\
 &+(17-6o)LX^3+(1-2o)LX+(3o-8)X^4\\
 &+(38o-134)X^2+7o-38.
\end{split}
\]
The four \(F_i\) generate the unit ideal over \(\mathbb Q\).
For each of the three unit-ideal tests the checker also obtains
a representation of \(1\) in the original polynomials and
multiplies it back over \(\mathbb Q\).
All contradictions were obtained from limits of rows after exact
constant substitutions, independently of subleading Puiseux exponents.
[Face generator](alt1_rone.py), [rational Gröbner checks](alt1_rone_cert.py),
[completed transcript](alt1_rone_cert.txt). Reproduce with
\(\texttt{swarm/sw run X75 swarm/X75/alt1_rone_cert.py}\).
\(\square\)
