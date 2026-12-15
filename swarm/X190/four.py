"""Degree-four binormal rows, X190. Run from the checkout root via swarm/sw run X190.

Use the printed expressions of M245 as inputs. Work with fmpq_mpoly and eliminate
K*Ki at the end of each solve. Jet rates include the pivot from each of rows
20 and 30 as soon as that pivot is available. Lean checks the steps.
"""
import ast
import json
import re
from pathlib import Path
from flint import fmpq, fmpq_mpoly_ctx

ROOT = Path(__file__).resolve().parents[2]
LP = ROOT / 'lean-pressure'
PROOFS = LP / 'QS/Proofs'
PRE = ROOT / 'swarm/M245/scripts'
A = json.loads((PRE / 'stageA.json').read_text())
B = json.loads((PRE / 'stage4.json').read_text())
BASE = ast.literal_eval((PRE / 'gen_ring3.py').read_text().split('M225 = ')[1].split('\nA = ')[0])
data = (LP / 'QS/Data/RankMixedRowData.lean').read_text()
ddefs = dict(re.findall(r'^def (\w+) [^\n]*:=\n(.*?)\n\n', data, re.M | re.S))
num = str.maketrans('₁₂₃₄', '1234')
names = 'w v s f g'.split() + [f'{r}{i}' for r in 'xy' for i in range(8)]
profile = ['I', 'e', 'P', 'P1', 'A1', 'a3'] + [f'H{n-j}{j}' for n in [4, 5] for j in range(n + 1)]
names += profile
ctx = fmpq_mpoly_ctx.get(tuple(names))
base = dict(zip(names, ctx.gens()))
one = ctx.constant(1)
zero = ctx.constant(0)
w, v, s, f, g, x, y = [base[k] for k in ['w', 'v', 's', 'f', 'g', 'x0', 'y0']]
unit = w * v - 1


def expr(st, ns):
    """Read a polynomial, with only literal denominators and exponents."""
    def visit(node):
        match node:
            case ast.Name(id=k):
                return ns[k]
            case ast.Constant(value=int(n)):
                return fmpq(n)
            case ast.UnaryOp(op=ast.USub(), operand=a):
                return - visit(a)
            case ast.BinOp(left=a, op=ast.Add(), right=b):
                return visit(a) + visit(b)
            case ast.BinOp(left=a, op=ast.Sub(), right=b):
                return visit(a)-visit(b)
            case ast.BinOp(left=a, op=ast.Mult(), right=b):
                return visit(a) * visit(b)
            case ast.BinOp(left=a, op=ast.Div(), right=ast.Constant(value=int(n))):
                return visit(a) / n
            case ast.BinOp(left=a, op=ast.Pow(), right=ast.Constant(value=int(n))):
                return visit(a)**n
            case _:
                raise ValueError(ast.dump(node))
    return visit(ast.parse(st.replace('^', '**'), mode='eval').body)


def load_data(nm):
    st = ' '.join(ddefs[nm].split()).replace('algebraMap ℝ R ', '').replace(' : ℝ', '')
    st = re.sub(r'c\.higher (\d) (\d)', r'H\1\2', st).replace('c.', '').translate(num)
    st = re.sub(r'([xy]) (\d)', r'\1\2', st)
    return expr(st, dict(base, m=-s, iw=v))


def target(nm):
    return sum(load_data(k) for k in ddefs if k.startswith(nm + '_'))


def key(c, i, j):
    return c.translate(num).upper() + '_' + i + j


def parse(st):
    st = re.sub(r'deriv \(coeff \((\w+) d\) (\d) (\d)\) l',
        lambda m: 'D' + key(*m.groups()), st)
    st = re.sub(r'coeff \((\w+) d\) (\d) (\d) l', lambda m: key(*m.groups()), st)
    for old, new in [('deriv (d.f 2) l', 'Df'), ('deriv (d.f 3) l', 'Dg'), ('d.f 2 l', 'f'),
                    ('d.f 3 l', 'g'), ('deriv d.s l', 'Ds'), ('d.s l', 's'),
                    ('(d.K l)⁻¹', 'v'), ('d.K l', 'w'), ('d.L₀ l', 'x0'), ('d.τ l', 't')]:
        st = st.replace(old, new)
    return re.sub(r'd\.c\.higher (\d) (\d)', r'H\1\2', st).replace('d.c.', '').translate(num)

rates = {f'{r}{i}': base[f'{r}{i+1}'] for r in 'xy' for i in range(7)}
rates.update(w=2 * w * x, v=-2 * v * x, s=-one - 2 * y * v, f=load_data('fd2'))


def D(p):
    assert not p.derivative('x7') and not p.derivative('y7')
    assert 'g' in rates or not p.derivative('g')
    return sum(p.derivative(k) * r for k, r in rates.items())

forms = dict(BASE)
for idx, table in ((3, A), (4, B)):
    for c in ['w', 'n', 'A']:
        for k, st in table.items():
            if k[0] != c:
                continue
            i, j = int(k[-2]), int(k[-1])
            if c == 'A':
                # l is the integral of the area error with respect to v.
                j += 1
                if j > 1:
                    st = f'({st}) * (1 / {j})'
            forms[f'{"L" if c=="A" else c.upper()}{idx}_{i}{j}'] = st
    if idx == 3:
        forms['I30'] = f"3 * ({B['E₂B₃_30']}) - ({B['E₁B₃_21']})"
forms['R42'] = f"2 * ({B['E₂B₄_22']}) - 3 * ({B['E₁B₄_13']})"
forms['R43'] = f"({B['E₂B₄_13']}) - 4 * ({B['E₁B₄_04']})"
raw = {k: parse(z) for k, z in forms.items()}
val = dict(base, h=one, j=zero, d3=zero, t=y + base['I'], Ds=rates['s'], Df=rates['f'])
div = {}


def solve(k, p):
    # The quotient, with sign chosen in emit.py, is the entire certificate
    # needed for this step after rewriting the earlier solves.
    q, r = divmod(p, unit)
    div[k] = q
    val[k] = r

for k, st in raw.items():
    solve(k, expr(st, val))
    if k == 'I30':
        # R30 = I30 + 3 K Dg. Keep Dg factored in the corresponding Lean lemma.
        val['Dg'] = -v * val[k] / 3
        rates['g'] = val['Dg']
    if k.startswith(('W', 'N', 'L')):
        val['D' + k] = D(val[k])
for k in ('R42', 'R43'):
    assert val[k] == target(k.lower())

if __name__ == '__main__':
    for k, st in raw.items():
        uses = re.findall(r'\b(?:D?[WNL]\d_\d\d|Df|Dg)\b', st)
        print(k, 'terms', len(val[k]), 'cofactor', len(div[k]), 'D', len(val.get('D' + k, [])),
              'lookup', sum(len(val[a]) for a in uses))
    print('Dg', len(val['Dg']))
