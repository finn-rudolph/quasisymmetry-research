# (G) without the census: replacement text for X84 `algebraic_centre.md` l. 28-30

M164, 7 Dec 2026. Evidence: **exact, three engines** (python-flint `cert/G_cert.py`; sympy `cert/G_check_sympy.py`
from the rows on; Singular `cert/G_check_singular.py` for the generic resultants); internally checked, not yet
refereed. Transcripts: `cert/G_cert.txt`, `cert/G_check_sympy.txt`, `cert/G_check_singular.txt`.

Below is the text for the merge. It replaces l. 28-30 of `swarm/X84/algebraic_centre.md` (from "Here is a bounded
method" to "the profiles are arbitrary."). Equation (1) and the paragraphs around it stay as they are.

---

Clear \(1-r^2\) in the eight raw limiting polynomials and divide out common powers of that guard. Their degrees in
affine \((r,u,v,z)\) are \(7,10,8,13,13,13,13,11\). Substitution of (1) gives zero in all eight over \(\mathbb Q\).
Only \(H_{30},W_{30},W_{31},H_{41}\) are used below. So the argument also holds for the rows without \(H_{40}\).

Write \(H_{30}=\alpha z^2+\beta z+\gamma\). Here \(\alpha=-\tfrac{16}3(r^2-1)^2\) is a unit, and \(\beta,\gamma\in\mathbb Q[r,u,v]\).
Division in \(z\) gives
\[
 \alpha W_{30}\equiv A_{30}z+B_{30},\qquad \alpha W_{31}\equiv A_{31}z+B_{31},\qquad \alpha^2H_{41}\equiv A_{41}z+B_{41}
 \pmod{H_{30}},
\]
with all \(A,B\in\mathbb Q[r,u,v]\). The remainder of \(W_{31}\) factors as
\[
 A_{31}z+B_{31}=(r^2-1)^3(rv-u)\,(A'z+B'),\qquad A'=1024\bigl(5ru-(3r^2+2)v-7r(r^2-1)\bigr).
\]
For \(\Lambda=Az+B\) put \(N(A,B)=\alpha B^2-\beta AB+\gamma A^2\). Then
\(N(A,B)=A^2H_{30}-\Lambda(\alpha\Lambda-2\alpha B+\beta A)\), so \(N(A,B)\) vanishes wherever \(H_{30}\) and \(\Lambda\) vanish. Put
\(w=v^2-4rv+2(r^2+1)\). It is irreducible over \(\mathbb C(r)\), since its discriminant \(8(r^2-1)\) is not a square.

Let \(p\) be a common zero over an algebraic closure of \(\mathbb C(r)\). The three remainders vanish at \(p\), and
either \(u=rv\) or \(A'z+B'=0\).

- **\(u=rv\).** Here \(N(A_{30},B_{30})\) and \(N(A_{41},B_{41})\) become polynomials in \(v\). Both are divisible by \(w\), and
  their quotients by \(w\) are coprime over \(\mathbb Q(r)\). So \(w(v)=0\). Moreover \(w\) does not divide \(A_{30}(rv,v)\),
  so \(A_{30}(p)\ne0\) and \(z=-B_{30}/A_{30}\) is unique. Thus \(p\) is a point of (1).
- **\(A'z+B'=0\).** Then \(N(A',B')\), \(N(A_{30},B_{30})\) and
  \(A'B_{41}-A_{41}B'=A'(A_{41}z+B_{41})-A_{41}(A'z+B')\) vanish at \(p\). In the coordinates \(a=u-rv\) and \(v\), take
  \[
   R_A=\operatorname{Res}_v\bigl(N(A',B'),N(A_{30},B_{30})\bigr),\qquad R_B=\operatorname{Res}_v\bigl(N(A',B'),A'B_{41}-A_{41}B'\bigr).
  \]
  Both lie in \(\mathbb Q[r][a]\), with \(a\)-degrees \(46\) and \(34\), and both vanish at \(a(p)\). They are coprime
  over \(\mathbb Q(r)\). Indeed, the leading coefficient of \(R_A\) in \(a\) does not vanish at \(r=5\), and \(R_A(5,a)\),
  \(R_B(5,a)\) are coprime over \(\mathbb Q\). A common factor of positive \(a\)-degree would keep its degree at
  \(r=5\), since its leading coefficient divides that of \(R_A\). So this case has no point.

Hence the common zeros are exactly the two points of (1). The same specialization argument at \(r=5\) gives the
coprimality in the first case. [Certificate](../M164/cert/G_cert.py), [transcript](../M164/cert/G_cert.txt);
recomputed from the rows by sympy and, for the generic resultants, by Singular. The points are simple: already
\(H_{30},W_{30},W_{31},H_{41}\) have Jacobian rank three on (1) (M164 REVIEW, [`review/own_jac4.txt`](../M164/review/own_jac4.txt)). The argument holds over any field
of characteristic zero that contains \(r\) as a transcendental. So it also holds over the complex constants when the
profiles are arbitrary.

---

## Notes for the merge (not part of the text)

- **What goes:** the census of 2198 integer fibres (`position_samples.py` main loop, `position_samples.txt`), the
  Bezout bound \(13^3=2197\), the three-cut degree argument, the implicit function theorem step, and the count at
  infinity. `position_samples.inputs()` stays: it is the generator of the rows, and `G_cert.py --x84` checks term
  by term that `census8.txt` equals its output.
- **Length:** the text is about the length of l. 28-30, but every step is elementary: a division in \(z\), one
  factorization, two resultants, and one specialization with a nonvanishing leading coefficient. No refined Bezout,
  no IFT, and nothing at infinity. Each certificate run takes 2 s (flint), 8 s (sympy) and 28 s (Singular).
- **M160's rows 0-8 version** (H30, W30, W31, H41-H44; `swarm/M160/dom/census9.py`): the same text applies verbatim,
  since H40 is not used. The census of `census9.py` can go too.
- **Why it is short:** \(H_{30}\) is monic in \(z\) up to the guard. After division by it, \(W_{31}\) contains the
  first conic generator \(rv-u\) as a factor. This splits the problem into a univariate gcd on the line \(u=rv\) and
  an empty branch. The census never used this structure.
- X84's threefold paragraph (l. 65, "The homogeneous conic computation still applies") cites the same conic
  computation over \(\mathbb C(j)\). The statement there is again (G) with \(r\) transcendental, so this text covers
  it too.
