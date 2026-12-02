# Both quadrupoles identically zero

**Theorem.** At \(w_0\ne0\), if \(Q=\bar Q\equiv0\), the level-five data are Killing for every \(h_F\). On real data level four already suffices. The additional complex level-four family below explains the difference.

Write \(h=h_F,\ k=K\bar K,\ r=Dk/2,\ \delta=K\bar g-\bar K g\). Level two is \(DK=g,\ Dg=hK\) and its barred counterpart. Thus \(E=g\bar g-hk\) is constant and
\[
 r^2=hk^2+Ek+\delta^2/4,\qquad
 g/K=(r-\delta/2)/k,\quad \bar g/\bar K=(r+\delta/2)/k .
\]
A constant \(k\) gives a constant frame quotient. At \(\delta\ne0\) it cannot be identically zero, since \(K\equiv0\) would imply \(g\equiv0\), and likewise for its barred counterpart. Suppose \(k\) moves.

On an irreducible conic a row reduced to degree at most one in \(r\) has both coefficients zero. Evaluation of \(\mathcal C_3/k\) gives
\[
 (4-\omega_F)E+[(9-\omega_F)h-h_{FF}]k-2h\omega_G r=0 .
\]
If \(h\ne0\) this forces \(\omega_G=0\). If \(h=0\), irreducibility gives \(E\ne0\), so \(\omega_F=4,\ h_{FF}=0\). The constant \(k\)-coefficient of \(24k^3 H_{03}\) is then \(-2\delta^2\omega_G(2E\omega_G-r)\), again forcing \(\omega_G=0\). With this substitution the trace, divided by \(-i\delta\), is
\[
 2E l_{GG}+h+2k(h l_{GG}+l_{FF}+\omega_F^2-6\omega_F+12)+4l_{FG}r=0 .
\]
These equations imply \(E\ne0\) also for \(h\ne0\), hence \(\omega_F=4\) in all cases. After solving the last two coefficients for \(l_{FF},l_{FG}\), the constant \(k\)-coefficient of \(24k^2H_{03}\) is \(\delta^2(4\omega_F-17)\ne0\).

On a reducible moving component, after exchanging barred variables if necessary, \(g/K=a\) is constant, \(h=a^2,\ Dk=2ak+\delta\). The \(k\) coefficient of \(\mathcal C_3\) is \(-a\delta(a\omega_G+\omega_F-4)\). The constant \(k\)-coefficient of \(24k^2H_{03}\) is \(\delta^2(4a\omega_G+4\omega_F-17)\). Thus \(a=0,\ \omega_F=17/4\). The remaining coefficients of \(\mathcal C_3,H_{03},W_{11}\) give
\[
 h_{FF}=h_{FFF}=0,\qquad l_{FF}=-73/16,\qquad l_{FG}=-11\omega_G/4.
\]
In the section \(K=1,\bar K=k,\ g=0,\bar g=\delta\), all level-four rows then vanish identically, with \(Dk=\delta\). The level-five row is
\[
 H_{04}=\frac{28\delta^3\omega_G-35\delta^2 k-64h_{FFFF}k^3}{1536k^3}.
\]
Its linear numerator coefficient contradicts \(\delta\ne0\). This moving complex level-four control has \(g=0,\bar g\ne0\), so cannot be real. The conic reductions and control are explicit [in the checking program](zero_quadrupole.py) and [its output](zero_quadrupole.txt).
