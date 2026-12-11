"""Certify the Laurent expansions of the frozen raw rows in t and z.

The differential alphabet is t,z,x,l,p,h,beta, six successive derivative pairs
and the remaining twelve profiles. The raw frame has K=I=1. Linear division
uses X103's divided-difference identity for each raw letter.
"""
from hashlib import sha256
from pathlib import Path
from fractions import Fraction as Q
from collections import defaultdict
from math import lcm
from functools import reduce
from operator import or_
import chart_row_cert as c
import certfmt
from flint import fmpz_mpoly_ctx

root = Path(__file__).resolve().parents[2]
NAMES = (
    ['t', 'z', 'x', 'l', 'p', 'h', 'beta']
    + [f'{rate}{j}' for j in range(1, 7) for rate in ('l', 'p')]
    + 'hFF hFFF hFFFF omF omG lFF lFG lGG mFFF mFFG mFGG mGGG'.split()
)
R = fmpz_mpoly_ctx.get(tuple(NAMES))
G = R.gens()
t, z, x, l, p, h, b = G[:7]
one, zero = R.constant(1), R.constant(0)
V = [-l*t, p*z, h-x*x+b*t*z, G[7], G[8], zero, zero]
V += [G[i+2] if i < 17 else zero for i in range(7, len(NAMES))]


def jet(order, barred):
    sign = -1 if barred else 1
    value = 2*x - l + sign*(z + b*t)
    for _ in range(order):
        derivative = sum((v * value.derivative(i) for i, v in enumerate(V) if v), zero)
        value = derivative - sign*(z-b*t)*value
    return value


def packed(poly):
    return {sum(256**i * e for i, e in enumerate(exponents)): int(a)
            for exponents, a in poly.terms()}


# Each descriptor gives numerator, integer denominator and t-denominator exponent.
imgs = [(one,1,0), (one,1,0), (one,1,1), (one,1,0), (t,1,0),
        (x+b*t,1,0), (x-b*t,1,1), (h,1,0)]
imgs.extend((g,1,0) for g in G[19:])
for j in range(7):
    for barred in (False, True):
        q = jet(j, barred)
        imgs.append((q if barred else t*q, 4, int(barred)))

rows = c.reader.cc.load_rows()


def row(name):
    if name not in ('W30', 'W31'):
        return rows[name][0]
    mixed = defaultdict(int)
    for coeff, code in rows['W12'][0]:
        mixed[code] += coeff if name == 'W30' else -coeff
    for coeff, code in rows['W21'][0]:
        mixed[code + 256**4] += coeff
    return [(a, m) for m, a in mixed.items() if a]


def calc(name):
    terms = row(name)
    images = [{m-off: Q(v,d) for m,v in packed(q).items()} for q,d,off in imgs]
    powers = {(i,0): {0: Q(1)} for i in range(len(imgs))}
    current = {(m,0): a for a,m in terms}
    cofactors = []
    for i, (_, denominator, off) in enumerate(imgs):
        destination, cofactor = {}, {}
        for (raw, chart), coeff in current.items():
            degree = certfmt.digit(raw, i)
            rest = raw - degree*256**i
            for e in range(degree+1):
                if (i,e) not in powers:
                    powers[i,e] = c.prod(powers[i,e-1], images[i])
                for m, v in powers[i,e].items():
                    if e == degree:
                        c.add(destination, (rest, chart+m), coeff*v)
                    else:
                        remaining = rest + (degree-1-e)*256**i
                        c.add(cofactor, (remaining, chart+m-off), -coeff*v/denominator)
        cofactors.append(cofactor)
        current = destination
    assert all(raw == 0 for raw, _ in current)
    denominator = lcm(*(v.denominator for v in current.values()),
                      *(v.denominator for cof in cofactors for v in cof.values()))
    return denominator, current, cofactors


def check_carries(left, right):
    """Check the digitwise OR bound used by the frozen checker."""
    a, b = reduce(or_, left, 0), reduce(or_, right, 0)
    while a and b:
        assert (a % 256) + (b % 256) < 256
        a //= 256
        b //= 256


def replay(name, target, denominator, shift, cofactors):
    """Multiply out the entire integral division identity, term by term."""
    raw_stride = 256**len(NAMES)
    check_carries([shift], (raw_stride*m for _, m in row(name)))
    remaining = {raw_stride*m+shift: a*denominator for a,m in row(name)}
    for m, coeff in target.items():
        c.add(remaining, m, -coeff)
    for i, (q, d, off) in enumerate(imgs):
        relation = {raw_stride*256**i+off: d}
        for m, coeff in packed(q).items():
            c.add(relation, m, -coeff)
        check_carries((raw_stride*u+m+shift for u,m in cofactors[i]), relation)
        for (raw, chart), weight in cofactors[i].items():
            coeff = weight * denominator
            assert coeff.denominator == 1
            code = raw_stride*raw + chart + shift
            for m, value in relation.items():
                c.add(remaining, code+m, int(coeff)*value)
    assert not remaining, (name, len(remaining))
    print(name, 'identity verified;', len(target), 'expanded terms,',
          sum(map(len, cofactors)), 'cofactor terms', flush=True)


OUT = root / 'lean/QS/Data'
N = len(NAMES)
REG = root / 'lean/STATEMENTS.md'


def write_module(name, decls, imports, folder=OUT):
    body = 'module\n\n' + ''.join('public import ' + m + '\n' for m in imports)
    body += '\n/-! Generated by lean/gen/frenet_expansion.py from the frozen raw jet rows. -/\n\n'
    body += '@[expose] public section\nnamespace QS.TStar.Frenet.Expansion\nopen QS.Cert\n' + ('open QS.Cert.Place\n' if 'QS.Defs.CertTwisted' in imports else '') + '\n'
    path = folder / (name + '.lean')
    path.write_text(body + '\n\n'.join(decls) + '\n\nend QS.TStar.Frenet.Expansion\n')
    assert path.stat().st_size < 2_000_000, (name, path.stat().st_size)
    if folder == OUT:
        digest = sha256(path.read_bytes()).hexdigest()
        key = f'| `QS/Data/{name}.lean` |'
        row = f'{key} Frenet expansion certificate coefficients | `SW_CORES=8-11 swarm/sw run X124 lean/gen/frenet_expansion.py`, SHA-256 `{digest}` | light | draft X124 | |'
        lines = [row if line.startswith(key) else line for line in REG.read_text().splitlines()]
        if row not in lines:
            lines.append(row)
        REG.write_text('\n'.join(lines) + '\n')
    return 'QS.Data.' + name


def cp(name, d):
    return certfmt.lean_poly(name, sorted(((c, m) for m, c in d.items()), key=lambda a: a[1]))


def jets_data():
    ds = []
    for j, q in enumerate(V):
        ds.append('some ⟨' + certfmt.lit(sorted(((a,m) for m,a in packed(q).items()),key=lambda a:a[1])) + ',1⟩'
                  if j not in (17,18) else 'none')
    dsdef = 'def derivatives : List (Option Poly) := [\n  ' + ',\n  '.join(ds) + ']'
    decls = [dsdef]
    for bar,tag in [(False,'c'),(True,'d')]:
        for i in range(7):
            decls.append(cp(tag+str(i), packed(jet(i,bar))))
    for bar,tag in [(False,'c'),(True,'d')]:
        decls.append(f'def {tag}Jet : ℕ → CPoly\n' + '\n'.join(f'  | {i} => {tag}{i}' for i in range(7))
                     + '\n  | _ => []')
    decls.append('def spinShift : CPoly := ' + certfmt.lit([(1,256),(-1,256**6+1)]))
    return write_module('FrenetJetExpansion', decls, ['QS.Defs.CertTwisted'])


def division_data(name):
    D, remainder, cofactors = calc(name)
    # A time exponent can be negative; the uniform shift clears all the Laurent powers.
    B=16
    target={m+B:int(a*D) for (raw,m),a in remainder.items()}
    assert all(0 <= (m%256)<64 for m in target)
    replay(name, target, D, B, cofactors)
    table=cp('expanded'+name,target)
    nums=[]
    imports=['QS.Defs.CertCheck']
    index_pairs=[]
    def flush():
        if nums:
            imports.append(write_module('Frenet'+name+'Quotients'+str(len(imports)-1), nums, ['QS.Defs.CertCheck']))
            nums.clear()
    for i,cof in enumerate(cofactors):
        if not cof:continue
        pairs=[(int(a*D),raw*256**N+m+B) for (raw,m),a in cof.items()]
        assert all(0 <= (m+B)%256 <64 for _,m in cof)
        poly=certfmt.lean_poly(name+'Q'+str(i),sorted(pairs,key=lambda t:t[1]))
        if sum(map(len,nums))+len(poly)>1_700_000:flush()
        nums.append(poly)
        index_pairs.append(f'({name}Q{i},{i})')
    flush()
    write_module('Frenet'+name+'Expansion',[table,'def '+name+'Cs : List (CPoly × ℕ) := ['+', '.join(index_pairs)+']',
        f'def {name}Den : ℕ := {D}',f'def {name}Shift : ℕ := {B}'],imports)


if __name__ == '__main__':
    for name,digest in {'JetRowsH04':'5b5660fc94574bb7c8521ae0d7424505c0b141d844db5a7f662ce780325a6987',
                        'JetRowsL34':'b76fb123596b917df53a2031e271eb6f6ece4d950d1003bf5d5da2620e8c4828',
                        'JetRowsW5':'9fdf835177cc3b5d4bc50d84e7eba6bffa7526703c05752531084552c617d466'}.items():
        assert sha256((OUT/(name+'.lean')).read_bytes()).hexdigest() == digest
    jets_data()
    for name in ('C3','W11','W30','W31','H03','H04'):
        division_data(name)
