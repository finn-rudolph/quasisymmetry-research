"""Referee copy of M119's generic_residuals.py (M119 review): the same paired elimination, but it writes the FULL
numerators of the ten residuals and their Laurent shifts (h, g, s exponents) to full_residuals.txt in the current
directory, one per line as  shift_h shift_g shift_s : numerator.  Run inside a copy of swarm/M119/lane/."""
from argparse import ArgumentParser
from collections import defaultdict
from contextlib import ExitStack
from fractions import Fraction
from functools import cache
import hashlib
from pathlib import Path
import re
import subprocess
import sys
from tempfile import NamedTemporaryFile

import os
sys.path.insert(0, os.getcwd())
from alg_macaulay import VARIABLES, parse_polynomial, write_matrix

PARAMETERS = ('h', 'g', 's')
RING_NAMES = ('A', 'B', 'C', 'Y', 'Z', *PARAMETERS)
ZERO = (0, 0, 0)
EXPECTED_DIGEST = '16d932060bafdb96fdcdd7167f0681a74b53182c105204cf8cddd50b95f84021'


def singular(script):
    result = subprocess.run(['Singular', '-q'], input=script, text=True, capture_output=True, check=True)
    if re.search(r'^\s*\?', result.stdout, re.MULTILINE) or result.stderr:
        raise RuntimeError(result.stdout + result.stderr)


def generate_jets(*args):
    script = subprocess.check_output([sys.executable, '-B', 'alg_jets.py', *args], text=True)
    singular(script)


def read_terms(poly):
    for term in re.findall(r'[+-]?[^+-]+', poly):
        coefficient = Fraction(-1 if term.startswith('-') else 1)
        exponents = {}
        for factor in term.lstrip('+-').split('*'):
            if factor[0].isdigit():
                coefficient *= Fraction(factor)
            else:
                name, *power = factor.split('^')
                exponents[name] = int(power[0]) if power else 1
        yield coefficient, exponents


def power(name, degree):
    if degree == 0:
        return ''
    return name if degree == 1 else f'{name}^{degree}'


class Elimination:
    """Represent a Laurent expression as a polynomial times a monomial in h,g,s."""
    def __init__(self, raw, upper, numeric):
        self.raw = raw
        self.upper = upper
        self.numeric = numeric
        self.lines = [f'ring r=0,({",".join(RING_NAMES)}),lp;short=0;']
        self.shifts = {}
        self.solved = {}

    def emit(self, expression, shift):
        name = f'p{len(self.shifts)}'
        self.lines.append(f'poly {name}={expression};')
        self.shifts[name] = shift
        return name

    @cache
    def product(self, left, right):
        shift = tuple(a + b for a, b in zip(self.shifts[left], self.shifts[right]))
        return self.emit(f'{left}*{right}', shift)

    @cache
    def scalar(self, coefficient, shift):
        return self.emit(f'({coefficient})', shift)

    def scale(self, value, coefficient, shift=ZERO):
        return self.product(value, self.scalar(coefficient, shift))

    def add(self, names):
        shift = tuple(min(self.shifts[name][j] for name in names) for j in range(3))
        terms = []
        for name in names:
            extra = [power(p, a-b) for p, a, b in zip(PARAMETERS, self.shifts[name], shift)]
            terms.append('*'.join([name] + [term for term in extra if term]))
        return self.emit('+'.join(terms), shift)

    @cache
    def poly_power(self, name, exponent):
        if exponent == 1:
            return name
        return self.emit(f'{name}^{exponent}', tuple(n*exponent for n in self.shifts[name]))

    def equation(self, stage, row, *, add_row=None, pivots=None):
        # Group terms by the higher Cauchy modes that already have a solved expression.
        extra = [(row, 1)] if add_row is None else [(row, 1), add_row]
        groups = defaultdict(lambda: defaultdict(Fraction))
        pivots = pivots or {}
        observed = defaultdict(Fraction)
        for index, multiplier in extra:
            for coefficient, powers in read_terms(self.raw[stage-5][index-1]):
                coefficient *= multiplier
                if any(v in powers for v in pivots):
                    # A pivot entry must be linear, with exactly h/g or s/g as factor.
                    hits = [v for v in pivots if v in powers]
                    assert len(hits) == 1
                    candidate = dict(powers)
                    assert candidate.pop(hits[0]) == candidate.pop('iiG') == 1
                    assert candidate in ({'h':1}, {'s':1})
                    observed[hits[0],next(iter(candidate))] += coefficient
                    continue
                high = tuple(sorted((v,n) for v,n in powers.items() if v.startswith('a') and v not in VARIABLES))
                low = tuple(powers.get(v,0) for v in VARIABLES)
                shift = (powers.get('h',0), powers.get('g',0)-powers.get('iiG',0), powers.get('s',0))
                groups[high][low+shift] += coefficient
        for v,(ch,cs) in pivots.items():
            assert (observed[v,'h'], observed[v,'s']) == (ch,cs)
        pieces = []
        for high, coefficients in groups.items():
            nonzero = {m:c for m,c in coefficients.items() if c}
            if not nonzero:
                continue
            shift = tuple(min(m[j] for m in nonzero) for j in range(5,8))
            terms = []
            for m,c in nonzero.items():
                factors = [power(v,a-b) for v,a,b in zip(RING_NAMES,m,(*([0]*5),*shift))]
                terms.append('*'.join([f'({c})'] + [f for f in factors if f]))
            value = self.emit('+'.join(terms), shift)
            for variable,degree in high:
                value = self.product(value, self.poly_power(self.solved[variable], degree))
            pieces.append(value)
        return self.add(pieces)

    def single(self, stage, row, x, coefficient):
        const = self.equation(stage, row, pivots={x:(coefficient,0)})
        self.solved[x] = self.scale(const, Fraction(-1,coefficient), (-1,1,0))

    def pair(self, stage, row, x, y, coeffs, next_row, next_coeffs):
        (a,b),(c,d) = coeffs,next_coeffs
        F = self.equation(stage,row,pivots={x:a,y:b})
        G = self.equation(stage+1,next_row,pivots={x:c,y:d})
        det = a[0]*d[1] + a[1]*d[0] - b[0]*c[1] - b[1]*c[0]
        assert a[0]*d[0]==b[0]*c[0] and a[1]*d[1]==b[1]*c[1] and det
        # Cramer's rule. The determinant of the coefficient matrix is det*h*s/g^2.
        def multiply(value, pair, sign):
            return [self.scale(value, sign*n, (1-j,0,j)) for j,n in enumerate(pair) if n]
        numer_x = self.add(multiply(F,d,-1) + multiply(G,b,1))
        numer_y = self.add(multiply(F,c,1) + multiply(G,a,-1))
        self.solved[x] = self.scale(numer_x,Fraction(1,det),(-1,1,-1))
        self.solved[y] = self.scale(numer_y,Fraction(1,det),(-1,1,-1))

    def run(self, point):
        self.single(7,2,'a5k2',96)
        self.single(7,1,'a5k1',192)
        self.pair(7,3,'a5k0','a6k2',((960,960),(-96,-48)),2,((-320,0),(32,0)))
        self.single(8,1,'a6k1',64)
        self.pair(8,3,'a6k0','a7k2',((320,320),(640,320)),2,((480,0),(960,0)))
        self.single(9,1,'a7k1',960)
        self.pair(9,7,'a7k0','a8k2',((6720,6720),(-320,-160)),2,((-6720,0),(320,0)))
        self.single(10,1,'a8k1',320)
        residuals=[]
        for stage, multiple in [(9,1), (10,Fraction(3,5))]:
            for row in (3,4,5,6,8):
                extra = (7,multiple) if row==8 else None
                residuals.append(self.equation(stage,row,add_row=extra))
        self.lines.append('intvec ww=4,3,2,2,1,0,0,0;')
        for value in residuals:
            self.lines.append(f'if(deg({value})>28){{ERROR("numerator degree bound failed");}}')
            self.lines.append(f'write("{self.upper}",string({value}-jet({value},deg({value},ww)-4,ww)));')
        for value in residuals:
            self.lines.append(f'write("full_residuals_raw.txt",string({value}));')
        self.lines.append(f'ring fiber=0,({",".join(VARIABLES)}),lp;short=0;')
        images = [*VARIABLES, *(f'({x})' for x in point)]
        self.lines.append(f'map specialize=r,{",".join(images)};')
        for value in residuals:
            self.lines.append(f'write("{self.numeric}",string(specialize({value})));')
        singular('\n'.join(self.lines)+'\nquit;\n')
        return [self.shifts[value] for value in residuals]


def encode_layers(path, shifts):
    rows=[]
    for poly,shift in zip(path.read_text().splitlines(), shifts, strict=True):
        terms=[]
        for c,ex in read_terms(poly):
            m=[power(name,ex.get(sym,0)) for name,sym in zip(VARIABLES,RING_NAMES)]
            for name,offset in zip(PARAMETERS,shift):
                e=ex.get(name,0)+offset
                m.append(power(name if e>=0 else 'ii'+name.upper(),abs(e)))
            terms.append(('+' if c>0 else '')+str(c)+''.join('*'+t for t in m if t))
        rows.append(''.join(terms).lstrip('+'))
    return ','.join(rows[:5])+'\n'+','.join(rows[5:])+'\n'


def main_full():
    with ExitStack() as stack:
        def temporary():
            f=NamedTemporaryFile(dir='.',prefix='.ax-residual-',delete=False)
            f.close()
            path=Path(f.name)
            stack.callback(path.unlink)
            return path
        raw,upper,numeric=[temporary() for _ in range(3)]
        Path('full_residuals_raw.txt').unlink(missing_ok=True)
        generate_jets('10','--raw-residuals',str(raw))
        stage_rows=[line.split(',') for line in raw.read_text().splitlines()]
        assert [len(rows) for rows in stage_rows]==[1,1,3,3,8,8]
        shifts=Elimination(stage_rows, upper, numeric).run((1,1,1))
        polys=Path('full_residuals_raw.txt').read_text().splitlines()
        assert len(polys)==10
        with open('full_residuals.txt','w') as f:
            for sh,p in zip(shifts,polys):
                f.write(f'{sh[0]} {sh[1]} {sh[2]} : {p}\n')
        print('wrote full_residuals.txt; shifts', shifts)


def main(output, fiber):
    with ExitStack() as stack:
        def temporary():
            f=NamedTemporaryFile(dir='.',prefix='.ax-residual-',delete=False)
            f.close()
            path=Path(f.name)
            stack.callback(path.unlink)
            return path
        raw,upper,numeric,reference=[temporary() for _ in range(4)]
        generate_jets('10','--raw-residuals',str(raw))
        stage_rows=[line.split(',') for line in raw.read_text().splitlines()]
        assert [len(rows) for rows in stage_rows]==[1,1,3,3,8,8]
        point = tuple(fiber) if fiber else (1, 1, 1)
        shifts=Elimination(stage_rows, upper, numeric).run(point)
        specialized=[parse_polynomial(q) for q in numeric.read_text().splitlines()]
        if fiber:
            matrix, executable = temporary(), temporary()
            write_matrix(specialized, 18, matrix)
            subprocess.run(['cc','-O2','alg_linear.c','-lflint','-o',str(executable)],check=True)
            subprocess.run([str(executable),str(matrix)],check=True)
            print(f'Stage 10 is empty at {tuple(map(str, point))}.')
            return
        generate_jets('10','--h','1','--g','1','--s','1','--gb','--manual','--save-remainders',str(reference))
        direct=[parse_polynomial(q) for line in reference.read_text().splitlines() for q in line.split(',')]
        assert len(specialized)==10 and direct==specialized
        print('All ten full residuals match the independent (1,1,1) calculation.')
        layers=encode_layers(upper,shifts).encode()
        assert hashlib.sha256(layers).hexdigest()==EXPECTED_DIGEST
        if output.exists():
            assert output.read_bytes()==layers, 'The existing file differs from the generated layers'
        else:
            output.write_bytes(layers)
        print(f'Checked {output} against SHA-256 {EXPECTED_DIGEST}.')


if __name__=='__main__':
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,default=Path('generic_layers.txt'))
    parser.add_argument('--fiber', type=Fraction, nargs=3, metavar=('H','G','S'),
                        help='check an exact row-span certificate at this rational triple')
    args=parser.parse_args()
    if args.fiber and not all(args.fiber):
        parser.error('the paired elimination requires h, g and s to be nonzero')
    main_full()
