"""Reduce the integer coefficients of an msolve input (char 0, integer coefficients) modulo p: python reduce_ms.py <in.ms> <p> <out.ms>.
Exponents (after ^) are untouched. Verified on X30 generic_h.ms: the 32003 reduction equals X30's safe input polynomial-wise."""
import re, sys
src, p, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
lines = open(src).read().split('\n')
tok = re.compile(r'(?<![\^\w])(\d+)')
body = '\n'.join(lines[2:])
body = tok.sub(lambda m: str(int(m.group(1)) % p), body)
open(out, 'w').write(lines[0] + '\n' + str(p) + '\n' + body)
