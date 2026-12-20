"""Controls for jets.py: reproduce brief/beltrami_sum.txt, curl and div residuals, single mode T = 0."""
import sys
sys.path.insert(0, 'swarm/M290/code')
from jets import *

lam = 1
eps = acb(1) / 5
pts = [(0.3, 0.7, 0.4), (0.5, 1.9, -1.1), (0.21, 4.0, 2.5)]


def real_ck(P, m, k, amp):
    return real_part(ck_mode(P, m, k, lam, amp), ck_mode(P, m, k, lam, amp, conj=True))


cases = {
    'single (1,1/2)': lambda P: add(lundquist(P, lam), real_ck(P, 1, arb(1) / 2, eps)),
    'sum (1,1/2)+(1,-1/2)': lambda P: add(lundquist(P, lam), real_ck(P, 1, arb(1) / 2, eps), real_ck(P, 1, -arb(1) / 2, eps)),
    'sum (1,1/2)+(2,1/3)': lambda P: add(lundquist(P, lam), real_ck(P, 1, arb(1) / 2, eps), real_ck(P, 2, arb(1) / 3, eps)),
}
for name, fb in cases.items():
    out = []
    for pt in pts:
        P = Point(*[arb(str(x)) for x in pt])
        B = fb(P)
        T, M, _ = T_of(B, P)
        # curl/div residual need order >= 1 jets: fine at order 3
        cr = curl_residual(B, P, lam)
        dv = div_residual(B, P)
        out.append('T=%s cert_nonzero=%s |curl-lam B|<=%.1e |div|<=%.1e' % (
            T.real.str(5, radius=False), certified_nonzero(T), float(cr), float(dv)))
    print(name)
    for o in out:
        print('   ', o)

# vacuum: OPEN_QUESTIONS example: B = grad(z + h(r) cos(3 th) sin z), h = I_3; mean of B_+ and B_-
print('vacuum example of OPEN_QUESTIONS 4 (mean field), and B_+ alone')
for pt in [(0.3, 0.7, 0.4), (0.5, 1.9, -1.1)]:
    P = Point(*[arb(str(x)) for x in pt])
    # z + I3(r) sin(z + 3th)/2 + I3 sin(z - 3th)/2 = z + I3 cos(3th) sin z
    # sin(x) = Re(-i e^{ix}); mode (m,k) = (3,1) and (-3,1); amplitude -i/2 each, real part
    a = acb(0, -1) / 2
    Bp = real_part(vac_mode(P, 3, 1, a), vac_mode(P, 3, 1, a, conj=True))
    Bm = real_part(vac_mode(P, -3, 1, a), vac_mode(P, -3, 1, a, conj=True))
    z = uniform_z(P, 1)
    Bsum = add(z, Bp, Bm)
    T, M, _ = T_of(Bsum, P)
    T1, _, _ = T_of(add(z, scale(Bp, 2)), P)
    print('   pt', pt, 'T(mean)=', T.real.str(5, radius=False), certified_nonzero(T), '| T(B_+)=', T1.real.str(3), 'div', float(div_residual(Bsum, P)), 'curl', float(curl_residual(Bsum, P, 0)))
