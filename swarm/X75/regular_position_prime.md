# The generic position divisor over infinite curvature

**Proposition.** Fix the profile constants and nonzero \(\beta\).
On an invariant level-five variety let \(t=1/k\) vanish at a prime
on a smooth model. Suppose \(c=\bar KQ/K,d=K\bar Q/\bar K\) are
bounded, and the arclength derivation \(D\) preserves the valuation
ring and its maximal ideal. The residue of \(c+d\) is constant; if
the residue of \(c-d\) varies, the residue of \(c+d\) equals zero.

In particular, suppose a threefold projects generically finitely
and dominantly to \((t,c,d)\). At **every** prime over the generic
point of \(t=0\) at least one of \(Dt/t,Dc,Dd\) has a pole. Indeed
the residues of \(c,d\) are algebraically independent there. If the
three rates were bounded, local coordinates at a general smooth point
would be \(\pi,c,d\) with \(t=\pi^e\), absorbing a holomorphic root
of the local unit. The components of \(D\) would be
\(\pi(Dt/t)/e,Dc,Dd\), regular and tangent to the divisor. This
would contradict the proposition.

On an invariant surface, if \(c\) or \(d\) has nonconstant residue,
the varying position and \(\pi\) likewise give two local coordinates.
Boundedness of the three rates then suffices for the proposition.

**Proof.** Set \(S=c+d,\ Y=c-d\) in the residue field. The hypotheses
induce a derivation \(\partial\) there; all derivatives of regular
state functions remain regular. Tangency also makes \(Dt/t\) bounded,
so the center slope \(x=(a+b)/2=c+d-(Dt/t)/2\) is bounded.
Denote its residue by \(X\), and put \(h=h_F,\ f=h_{FF},\
o=\omega_F,\ g=\omega_G\). Level two gives \(\partial X=h-X^2\).

Write \(\kappa=\sqrt{k}\) on a local cover. The highest \(\kappa\)-parts
of \(\mathcal C_3\) and of the difference of the two mixed cubic
\(W\) equations give
\[
 \partial S=(4-o)X^2-3XS+5h-f-2ghX,
\]
\[
 8S^3-10XS^2-2oX^2S+(16-4o)X^3-6hgX^2-4hgXS
 +(2ho+2h-2f)X+(12h-2f)S+2h^2g=0 .
\]
For these identities and the ones below, one can compute all highest
parts in the moving Frenet frame before specializing the residues.
The two quadrupoles have residues \(c,d\), and their Bishop jets
are obtained by \(\partial\mp 2Y\), respectively. In particular no
assumption about \(\partial Y\) is made. The [checker](regular_position_prime.py)
substitutes the first equation before evaluating the second, with \(Y\)
and all its derivatives free. Its [transcript](regular_position_prime.txt)
is reproducible by running
\(\texttt{swarm/sw run X75 swarm/X75/regular_position_prime.py}\).

Suppose first that \(S\) varies. The cubic is monic in \(S\) up to
the constant 8. Since \(S\) is transcendental, so is \(X\).
The cubic shows that \(S\) is integral over
\(\mathbb C[X]\) and is \(O(X)\) at every place over \(X=\infty\):
if \(S\) grew faster than \(X\), \(8S^3\) would dominate all other
terms. The residue subfield \(\mathbb C(X,S)\) thus has transcendence
degree one. The first two differential equations preserve this
subfield, and \(\partial X\ne0\), so its field of constants is
\(\mathbb C\).

If \(h\ne0\), choose \(P(X)=p_0+p_1X+p_3X^3\) with
\(\partial P+3XP=(4-o)X^2+5h-f-2ghX\). Such a choice always exists:
the operator on \(1,X,X^3\) gives \(3X,h+2X^2,3hX^2\).
Then \((S-P)^2/(h-X^2)^3\) is constant. If its value were
nonzero, the field would be \(\mathbb C(X,\sqrt{h-X^2})\):
the radicand has two simple roots. Its two places above infinity
have opposite leading signs of \(\sqrt{h-X^2}/X\). Consequently the
order-three term of \(S=P+C(h-X^2)^{3/2}\) cannot vanish at both
places, contrary to \(S=O(X)\). Thus \(S=P\) and \(p_3=0\).
If \(h=0\), one may use \(P=(4-o)X/2-f/(4X)\);
\((S-P)/X^3\) is constant. The growth bound at infinity removes
the cubic part and integrality at zero removes \(f/(4X)\).

Hence \(S=AX+B\) in all cases. Comparing coefficients of its
differential equation yields \(A=(4-o)/2,\ B=-2hg/3,\ f=(5-A)h\).
The cubic coefficient of \(X^3\) is \(2A^2(4A-3)\). Since \(S\)
varies, \(A=3/4,\ o=5/2\). The \(X^2\) coefficient is then
\(-14hg/3\), so \(B=0\). If \(h\ne0\), \(g=0\) and the \(X\)
coefficient is \(9h/8\), a contradiction. Only \(h=f=0,\
S=3X/4\) remains.

At these values the coefficients of the leading radial \(H\) row of
degree three, in descending powers \(X^3,X^2,X^0\), give respectively
\(\ell_{FG}=-5g/4,\ \ell_{FF}=-37/16,\ h_{FFF}=0\).
Normalize the mixed cubic sum by its \(\kappa^3\) and the trace
by its \(\kappa^2\), as in the checker, stripping their common \(i\).
The former minus \(35/4\) times the latter has no derivatives of \(Y\).
It is \(-15X^2Y/2+P_*(X)\), where \(P_*\) has degree at most three
and depends only on the fixed profiles and \(\beta\). Thus \(Y\)
is a linear combination of \(X,1,X^{-1},X^{-2}\). The trace is
\[
6X^2Y-X\partial Y-2\partial^2Y+
4\beta X^2(\ell_{GG}+g^2)-5\beta Xg+15\beta/4.
\]
Here \(\partial X=-X^2\). Only \(X^{-2}\) in \(Y\) can contribute
to the constant coefficient of the first three terms, and its
multiplier is \(6-2-4=0\). The remaining constant is
\(15\beta/4\ne0\), a contradiction. Thus \(S\) is constant.

If \(S\) is constant and \(X\) varies, the \(\partial S\) equation
forces \(o=4,\ f=5h,\ S=-2hg/3\). After substitution the
\(X^2\) coefficient in the mixed cubic is \(-2hg/3\), implying
\(S=0\). If both \(X,S\) are constant then \(h=X^2\), and after
substituting for \(f\) from \(\partial S=0\) the mixed cubic
reduces to \(4S^2(2S-X)=0\). In the nonzero branch take units with
\(X=1\), so \(S=1/2\). The mixed sum minus \(35/4\) times the
trace then has the form \(-2Y+\mathrm{constant}\); the derivative
terms cancel. Thus \(Y\) too is constant. This proves the proposition.
[Constant-sum checks](regular_position_constant.py) \(\square\)

## A remaining boundary system

If \(S=0,\ X\) varies and \(h\ne0\), the radial \(H\) rows and the
mixed \(W\) equations of levels four and five further fix
\[
 \omega_F=4,\quad \ell_{FF}=-4,\quad m_{FFF}=8,\qquad
 h_{FF}=5h,\quad h_{FFF}=11h,\quad h_{FFFF}=6h.
\]
All derivatives of \(\log w\) through order three involving \(G\)
vanish. For example \(H_{3,0}\) gives
\(\ell_{FG}=0,\ \ell_{FF}=-4-h\ell_{GG},\ h_{FFF}=11h\). The
mixed rows give \(m_{GGG}=m_{FFG}=0,\ m_{FGG}=-13\ell_{GG}/3\),
and \(m_{FFF}=8+4h\ell_{GG}\). The \(X^4\) coefficient of \(H_{4,0}\)
then gives \(2\ell_{GG}/3=0\), and its constant coefficient gives
\(h_{FFFF}=6h\).

For these profiles the largest parts of the polarized rows permit
\(\partial^2Y=X\partial Y\). For instance on the algebraic residue
curve with coordinates \(X,\sqrt{h-X^2}\), the field
\(\partial X=h-X^2\) and \(Y=X/\sqrt{h-X^2}\) satisfy every retained
leading row, as checked symbolically before this specialization. This
is a residue field calculation. Existence of a level-five solution
through this boundary would require compatibility beyond leading order.

A prime with poles in the tangential rates can still project
dominantly onto the \(c,d\) plane. Multiplication of \(D\) by a
uniformizer power may yield a regular generator there and changes the
residue equations used in this proof.
