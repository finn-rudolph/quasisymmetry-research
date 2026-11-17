"""Parse msolve's real-root output ([0, [1, [ [[lo, hi], ...], ... ]]]) -> list of solutions (midpoints as floats)."""
import re, sys
from fractions import Fraction


def parse(path):
    txt = open(path).read().strip().rstrip(':')
    txt = re.sub(r'(-?\d+)\s*/\s*2\^(\d+)', lambda m: 'Fraction(%s, 2**%s)' % (m.group(1), m.group(2)), txt)
    txt = re.sub(r'(?<![\w(])(-?\d+)(?![\w/)])', r'Fraction(\1)', txt)
    data = eval(txt, {'Fraction': Fraction})
    dim = data[0]
    if dim != 0 and not isinstance(dim, int):
        dim = int(dim)
    sols = data[1][1] if len(data) > 1 and len(data[1]) > 1 else []
    return int(dim), [[(float(lo) + float(hi)) / 2 for lo, hi in s] for s in sols]


if __name__ == '__main__':
    dim, sols = parse(sys.argv[1])
    print('dimension flag', dim, 'real solutions', len(sols))
    for s in sols:
        print('  ', ' '.join('%+.6g' % v for v in s))
