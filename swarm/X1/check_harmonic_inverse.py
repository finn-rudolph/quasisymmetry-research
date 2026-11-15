from fractions import Fraction
import numpy as np
from exact_tower import Tower
from interval_tower import harmonic_inverse
for p in (65537,786433):
    tw=Tower(5,14,p)
    for n in range(2,6):
        di,dom,cod=harmonic_inverse(n)
        mat=np.array([[int(v.numerator)*pow(int(v.denominator),-1,p)%p for v in row[:len(cod)]] for row in di],dtype=np.int64)
        assert np.array_equal(mat,tw.Dinv[n][0])
    print('Fraction harmonic inverse equals modular Fourier inverse n=2..5, p=',p)
