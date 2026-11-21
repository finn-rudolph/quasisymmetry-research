"""M62 converter for the Singular checker: JSON exports -> Singular text.  Standard library only (json, gzip, fractions,
hashlib, re); no python-flint, no m46lib, no qslib, no code of the first checker or of the M62 prior check.

Every polynomial is written term by term as  <integer>*v1^e1*v2^e2...  (coefficient first, explicit '*', no
parentheses, no fractions: a non-integer coefficient is refused), terms joined by '+' or '-'.

Readers:
  qexp_json(path)  -> names, [(stage, label, {exponent tuple: Fraction})]   (qexp.QEng.dump format)
  core10_json(path) -> names, stage9 [dict], stage10 [dict], elim [(var, stage, pivot text)]  (core10_sym.py format)
"""
import json, gzip, hashlib, re
from fractions import Fraction

IDENT = re.compile(r'[A-Za-z_][A-Za-z_0-9]*')


def sha(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for ch in iter(lambda: f.read(1 << 20), b''):
            h.update(ch)
    return h.hexdigest()


def frac(s):
    return Fraction(s)


def poly_text(d, names):
    """{exponent tuple over names: Fraction} -> Singular text with integer coefficients (refuses fractions)"""
    out = []
    for mon in sorted(d, reverse=True):
        c = d[mon]
        if c == 0:
            continue
        if c.denominator != 1:
            raise ValueError('non-integer coefficient %s' % c)
        fac = ['%d' % abs(c.numerator)]
        for n, e in zip(names, mon):
            if e < 0:
                raise ValueError('negative exponent')
            if e == 1:
                fac.append(n)
            elif e > 1:
                fac.append('%s^%d' % (n, e))
        term = '*'.join(fac)
        out.append(('-' if c < 0 else '+') + term)
    if not out:
        return '0'
    s = ''.join(out)
    return s[1:] if s[0] == '+' else s


def used_names(dicts, names):
    u = set()
    for d in dicts:
        for mon in d:
            for n, e in zip(names, mon):
                if e:
                    u.add(n)
    return u


def qexp_json(path):
    D = json.load(open(path))
    names = D['names']
    conds = []
    for st, lab, dd in D['conds']:
        d = {}
        for k, v in dd.items():
            mon = tuple(int(e) for e in k.split(','))
            assert len(mon) == len(names), 'exponent vector length'
            assert mon not in d, 'repeated monomial'
            d[mon] = frac(v)
        conds.append((int(st), lab, d))
    return names, conds, D


def core10_json(path):
    D = json.load(gzip.open(path, 'rt'))
    names = D['names']

    def rd(polys):
        out = []
        for p in polys:
            d = {}
            for mon, c in p:
                mon = tuple(int(e) for e in mon)
                assert len(mon) == len(names), 'exponent vector length'
                assert mon not in d, 'repeated monomial'
                d[mon] = frac(c)
            out.append(d)
        return out
    return names, rd(D['stage9']['polys']), rd(D['stage10']['polys']), [(v, int(s), p) for v, s, p in D['elim']], D


def nterms_text(s):
    """number of terms of a Singular polynomial text with integer coefficients and short = 0 (no '+'/'-' inside a term)"""
    s = s.strip()
    if s in ('0', ''):
        return 0
    return 1 + sum(1 for i, ch in enumerate(s) if ch in '+-' and i > 0)


def idents(s):
    return set(IDENT.findall(s))
