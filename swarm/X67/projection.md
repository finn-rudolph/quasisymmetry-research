# The prescribed signed projection and its first six prolongations

Let \(w=W_0/4\), \(A=(|g|^2-h_F|K|^2)/(2w)\) and \(U=(A'/\kappa)'+\kappa A\). On an arc with \(\kappa\tau\ne0\), Frenet differentiation gives
\[
P=A T+(A'/\kappa)n+(U/\tau)b,\qquad
P'=\frac{\mathcal R}{\tau^2}\,b,\qquad
\mathcal R=\tau U'-\tau'U+\tau^3 A'/\kappa .
\]
The first two components of \(P'=0\) uniquely give the displayed normal and binormal coefficients. Thus \(\mathcal R=0\) is exactly the proposed constant-vector condition. On a closed curve with nowhere-zero torsion there is also the signed defect formula
\[
\int_0^L A\,ds=-\int_0^L (\gamma-x)\cdot b\,\frac{\mathcal R}{\tau^2}\,ds
\]
for every constant \(x\), obtained by integrating \(((\gamma-x)\cdot P)'\). On an elliptic axis \(A\) has the sign of \(w\) and \(|A|\ge\sqrt{-h_F}\) by M126 Theorem 3. A lifted Killing helix has \(\mathcal R=0\) and the missing endpoint term is its signed displacement paired with \(P\).

**Exact finite-jet obstruction.** Fix the seven constants of X64's rational Killing control and \(w=7/5\); in particular \(h_F=-4/5\). There are admissible real states arbitrarily close to this control for which
\[
 X\Xi_4=X^2\Xi_4=\cdots=X^6\Xi_4=0,\qquad \mathcal R\ne0 .
\]
The value \(h_{FFF}\) is taken to be \(\Xi_4\) at the state. If it too is fixed at the helical value, the first **five** flow derivatives still permit \(\mathcal R\ne0\). Consequently no universal implication from these finite lists to the local projection holds, even over the reals with ellipticity, fixed finite \(W\), and the untruncated flow (I),(II).

For the proof use the real coordinates of [closed_axes.md](closed_axes.md). At this helical state \(k=\tau=A=1\), \(p=1/5,\ q=(1+2i)/10,\ q_1=2i q,\ J=0\) and \(X=0\) on the quotient. Put \(L=dX\) and let gradients be rows. At a stationary point \(d(X^j f)=df\,L^j\). Differentiating the displayed expression for \(\mathcal R\) gives
\[
d\mathcal R=(dA\,L^2+2dA+dk-d\tau)L.
\]
The seven rows \(d\Xi_4 L,\ldots,d\Xi_4 L^6,d\mathcal R\) are independent over the rationals. Replacing their first six rows by \(d\Xi_4,d\Xi_4 L,\ldots,d\Xi_4 L^5\) also gives rank seven. The rational determinants and the full computation from X64's accepted equations are in [projection_rank.txt](projection_rank.txt) and [projection_rank.py](projection_rank.py). The real analytic inverse function theorem produces states with exactly the specified zero components and any sufficiently small prescribed nonzero \(\mathcal R\). The regular real chart and nonzero torsion persist. Each state has an actual local \(X\)-trajectory. Its constrained residual has the stated Taylor contact at the chosen point.

The cutoff is sharp near this control for the indicated fixed flow constants and \(W\). The determinants with \(d\Xi_4 L^7\) and \(d\Xi_4 L^6\), respectively, as the last row are also nonzero. Thus the next zero derivative isolates the original helical state locally in these tests. Constancy of \(\Xi_4\) on an integral curve imposes all the derivatives. The finite-jet obstruction leaves the proposed constant-vector condition on such curves open.
