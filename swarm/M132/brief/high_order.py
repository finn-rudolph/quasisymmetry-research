"""M132 brief writer: the p = 13 candidate at high order. X^j Xi_4 at the 13-adic lift mod 13^5 (from
lift_candidate_p13.txt), j <= JMAX, by Hurwitz series; prints the 13-adic valuation of every j <= JMAX (capped at 5).
Usage: python high_order.py [JMAX]"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import hurwitz


def sqrt_m1(mod, p=13, I=5):
    r, q = I, p
    while q < mod:
        q *= p
        r = (r - (r * r + 1) * pow(2 * r, -1, q)) % q
    return r % mod

JMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 80
mod = 13 ** 5
x = [361404, 52849, 354077, 242023, 211122, 65591, 269634, 175508]
fld = hurwitz.Field(mod, sqrt_m1(mod))
H = hurwitz.conditions(fld, x[0], x[1], x[2], x[3:], JMAX)


def val(v):
    if v % mod == 0:
        return 5
    e = 0
    while v % 13 == 0:
        v //= 13; e += 1
    return e


print('valuation of X^j Xi_4 at the lift mod 13^5, j = 0..%d:' % JMAX)
print(' '.join('%d:%d' % (j, val(H[j])) for j in range(JMAX + 1)))
print('even j >= 2 with valuation < 5:', [j for j in range(2, JMAX + 1, 2) if val(H[j]) < 5])
print('odd j with valuation < 5:', [j for j in range(1, JMAX + 1, 2) if val(H[j]) < 5])
