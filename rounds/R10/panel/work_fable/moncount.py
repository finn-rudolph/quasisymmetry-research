"""Number of monomials of weighted degree <= D (and exactly D) for M60's stage-11 unknowns (s1v, nr2, nr3, ni2, ni3)
with Kummer weights w and m parameters of weight 1: the column bound of a weighted F4 / Macaulay matrix at degree D.
Compare with the widest matrices in swarm/M60/runs/logs (h-line l11_hl2_w: 13586 columns at degree 17;
plane p3_11_w21325: 47666 at 17, 61102 at 18, 70008 at 19)."""
import sys
def counts(weights, D):
    c = [0] * (D + 1); c[0] = 1
    for w in weights:
        for d in range(w, D + 1):
            c[d] += c[d - w]
    return c            # c[d] = # monomials of weighted degree exactly d
D = 30
for w in [(2, 1, 3, 2, 5), (3, 2, 4, 3, 5)]:
    print('unknown weights', w)
    print(' D   ' + '   '.join('m=%d: =D / <=D' % m for m in (1, 2, 3)))
    cs = {m: counts(list(w) + [1] * m, D) for m in (1, 2, 3)}
    for d in (12, 14, 16, 17, 18, 19, 20, 22, 24, 26, 28, 30):
        print('%3d  ' % d + '   '.join('%9d /%10d' % (cs[m][d], sum(cs[m][:d + 1])) for m in (1, 2, 3)))
