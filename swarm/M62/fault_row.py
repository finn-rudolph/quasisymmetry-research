"""M62: one coefficient +1 (on the k-th term, a monomial that occurs) of row r (0-based) of an e50 .sing dump.
usage: fault_row.py <in.sing> <row> <term> <out.sing>
"""
import sys, re, hashlib
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
src, r, k, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
txt = open(src).read()
m = re.search(r'(.*ideal RAW =\n)(.*)(;\nintvec ST = ([0-9,]+);\n?)$', txt, re.S)
rows = m.group(2).split(',\n')
st = [int(x) for x in m.group(4).split(',')]
t = re.findall(r'[+-]?[^+-]+', rows[r])
assert ''.join(t) == rows[r]
old = t[k]
sign = -1 if old.startswith('-') else 1
head, _, rest = old.lstrip('+-').partition('*')
if head.isdigit():
    new = '%d' % (sign * int(head) + 1) + ('*' + rest if rest else '')
else:
    new = '%d*' % (sign + 1) + old.lstrip('+-')
t[k] = new if new.startswith('-') or k == 0 else '+' + new
rows[r] = ''.join(t)
open(out, 'w').write(m.group(1) + ',\n'.join(rows) + m.group(3))
print('row %d (stage %d): term %r -> %r; %s sha256 %s' % (r, st[r], old, t[k], out, hashlib.sha256(open(out, 'rb').read()).hexdigest()))
