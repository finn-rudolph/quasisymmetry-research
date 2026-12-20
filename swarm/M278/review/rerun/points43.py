"""M278. Half-turn test (X151 periodic.md) at the two real lambda = 4/3 points with shear (numerical, RK4, float64).
tau = W (v - 1/K) for every lambda, so X158 sharpness (1) applies unchanged."""
import sys
sys.path.insert(0, "swarm/M278/review/rerun")
import numpy as np
from curve import frame_test
for Av, vv, yy in [(1.00008024386, 0.372188491660, 6.82590857371), (2.09728605032, 0.792792474799, 0.0828398728826)]:
    Wv = np.sqrt(yy)
    for steps in (4000, 16000):
        z, cs, Y, n1 = frame_test(Av, vv, Wv, steps)
        print(f"A={Av} v={vv} W={Wv:.12g} steps={steps}: z={z:+.10f} angle/pi={np.arccos(cs)/np.pi:.10f} |Y|={np.linalg.norm(Y):.6f}")
    j2 = -Wv*(36*Av*yy*vv**2 + 4*Av*yy - 72*yy*vv - 27)/216
    print('   j2 =', j2, ' n = 4W/3 =', 4*Wv/3, ' I2 = W(v + A/3) =', Wv*(vv + Av/3))
