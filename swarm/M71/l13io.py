"""M71: text form of the five polynomials (L13) (R1, T11_re, T11_im, D11_re, D11_im) of swarm/M25/runs/stage6_real.pkl.

Format of swarm/M71/runs/L13_polys.txt (plain text, one term per line, exact rationals):
    # comment lines
    vars k0 k1 ... g4            (the variable order of the exponent vectors)
    poly <name> <number of terms>
    <numerator>/<denominator> e_1 e_2 ... e_n     (one line per term, sorted by exponent vector)
    end
Every polynomial of the pkl except the identically zero R1_re is written; the variable I of the pkl (i, reduced
I^2 = -1) does not occur in any of them (checked when writing).
"""
from fractions import Fraction as Fr


def write_txt(st, path, header=()):
    names = [n for n in st['names'] if n != 'I']
    iI = st['names'].index('I')
    lines = ['# ' + h for h in header]
    lines.append('vars ' + ' '.join(names))
    for nm in ('R1_im', 'T11_re', 'T11_im', 'D11_re', 'D11_im'):
        d = st['polys'][nm]
        terms = []
        for m, c in d.items():
            assert m[iI] == 0, 'I occurs in ' + nm
            e = tuple(int(v) for i, v in enumerate(m) if i != iI)
            q = Fr(int(c.numerator), int(c.denominator)) if hasattr(c, 'numerator') else Fr(c)
            terms.append((e, q))
        terms.sort()
        lines.append('poly %s %d' % (nm, len(terms)))
        for e, q in terms:
            lines.append('%d/%d %s' % (q.numerator, q.denominator, ' '.join(map(str, e))))
        lines.append('end')
    open(path, 'w').write('\n'.join(lines) + '\n')


def read_txt(path):
    """returns (names, {name: {exponent tuple: Fraction}})"""
    names, polys, cur, n_expected = None, {}, None, 0
    for line in open(path):
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        if line.startswith('vars '):
            names = line.split()[1:]
        elif line.startswith('poly '):
            _, cur, n = line.split()
            n_expected = int(n)
            polys[cur] = {}
        elif line == 'end':
            assert len(polys[cur]) == n_expected, (cur, len(polys[cur]), n_expected)
            cur = None
        else:
            parts = line.split()
            q = Fr(parts[0])
            e = tuple(int(v) for v in parts[1:])
            assert len(e) == len(names)
            assert e not in polys[cur]
            polys[cur][e] = q
    return names, polys
