# Direct second-order exclusion at the quintic stationary amplitudes and at B=2

Write \(a=\overline{Tz}\) and \(B=a^2\). Consider \(R=2\) and the characteristic-zero coefficient field
\[
 K=\mathbb Q[B]/(80B^5+217B^4-3096B^3-16976B^2+66560B+1536).
\]
At all ten conjugate values of \(a\), the stationary square-root wall fails at the second transverse coefficient. The indicial calculation leaves the slope exponent 2 as the only possible resonance here, with a polynomial in \(\log T\) of degree at most one. The computation therefore includes separate coefficients of \(T^2\) and \(T^2\log T\) for each of \(x,\ell,Tz\). [Spectrum](wall_spectrum.txt)

Generate the raw transverse coefficients with the same harmonic expansion as in the singular-amplitude calculation. Scale \(x_1,\ell_1\) by \(\beta a\), \(Z_1\) by \(\beta\), and both second-order \(Z\) coefficients by \(a\). Every row has definite parity in \(a\) and in \(\beta\). The generator checks this term by term, cancels the common parity powers, and retains \(B=a^2\) and the unrestricted nonzero unknown \(\gamma=\beta^2\). A guard variable \(y\) imposes \(\gamma y=1\).

First solve the nine order-zero and order-one unit pivots listed in the transcript, checking the identity \(f=d(v-h)\) each time before substituting \(v=h\). All coefficient divisions take place in \(K\). The next four rows, in order, are the coefficient of \(T^2\) in the slope equation and the coefficients of \(T^2\log T\) in \(C_3,W_{11},W_{30}\). They solve respectively for \(\gamma,x_{2,1},\ell_{2,1},Z_{2,1}\). After these substitutions the guard \(\gamma y-1\) equals \(-1\). Thus the contradiction uses four second-order coefficients and remains valid after any field extension of \(K\). The complete reduced jet ideal also satisfies the checked identity \(I\,\mathrm{lift}(I,1)=1\).

Reproduce using the lane runner on `wall_irr_second.py --time 45`. [Exact generator](wall_irr_second.py), [transcript](wall_irr_second.txt)

## The rational exceptional value

At \(B=2\) use the same parity normalization, polynomial-log model and guard, with exact arithmetic over the rational numbers. The last two first-order eliminations use the first transverse coefficients of \(H_{30}\) for \(h_{FF}\) and \(H_{40}\) for \(\ell_1\). The order-\(T^2\) slope row eliminates \(\gamma\). The \(T^2\log T\) coefficients of \(H_{31},C_3,W_{30}\) then eliminate \(x_{2,1},\ell_{2,1},Z_{2,1}\). The guard becomes \(-1\) and the ideal multiplication check gives 1. Reproduce with the generator option `--B 2 --time 45`. [Rational-case transcript](wall_B2_second.txt)
