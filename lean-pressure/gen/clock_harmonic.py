"""X245. The forced conic tests of X152 A, §§4-5, for companion 25.

Run in the repository root with swarm/sw run X245 lean-pressure/gen/clock_harmonic.py.
Use --original-q5 to reproduce just the unrestricted post-solve comparison
from 94d8a1a in lean-pressure/scratch/ for validation.
The independent disk recurrence in X152 supplies candidates. Lean evaluates
the corresponding packed rows from the frozen recursion at the Taylor center.
No arithmetic result returned by this generator is trusted by Lean.
"""
import argparse
import math
import itertools
import sys
from pathlib import Path
from flint import fmpq, fmpq_mpoly_ctx, fmpz_mat, nmod_mat

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'swarm/X152'))
import check as axis
from meridian import STRENGTH

OUT = ROOT / 'lean-pressure/QS/Data'
LABELS = ['Q2', 'C32', 'Q3', 'C42', 'C43', 'Q4', 'C52', 'C54', 'Q5']


def denom(*ps):
    return math.lcm(*(int(y.q) for p in ps for y in p.coeffs()))


def lean_list(items):
    return '[' + ','.join(items) + ']'


def text(p, slots):
    def code(m):
        return sum(256**slots[k]*int(d) for k,d in zip(p.context().names(),m) if d)
    assert denom(p) == 1
    return lean_list(f'({a},{m})' for m,a in sorted((code(m),a) for m,a in p.to_dict().items()))


def conic(matched):
    modes = [(2,2,'U V'), (4,2,'U2 V2')] if matched else [(3,1,'Ua Va')]
    return axis.conic(1 if matched else fmpq(1,2), 5, modes)


def selection(matched):
    # Every solve below is checked by a linear combination after
    # substituting earlier consequences, including both phases.
    def rows(label, *inds):
        return [(label, i[0], i[1]) if isinstance(i,tuple) else (label,i,0) for i in inds]
    if matched:
        groups = [(rows('Q2',2,(2,1)), 'b20 b11'),
                  (rows('Q3',-2)+rows('Q2',0), 'b02 pp'),
                  (rows('Q3',0,2,(2,1))+rows('C32',0,2,(2,1)), 'U V c30 c21 c12 I4')]
    else:
        groups = [(rows('Q2',2,(2,1),-2,0), 'b20 b11 b02 pp'),
                  (rows('Q3',2,-2,(2,1))+rows('C32',0), 'c30 c12 c21 I4')]
    groups.append((rows('Q4',0,2)+rows('C42',0,2)+rows('C43',0,2),
                   'e40 e22 e04 pp2 e13 e31'))
    if matched:
        # In place of C53[2,1], C54[2,0] works. (4,4) already absent.
        groups.append((rows('C52',2,0)+rows('C54',2,0)+rows('Q5',2),
                       'g50 I6 V2 g14 g32'))
        ends = rows('Q4',-4,-2)+rows('C43',(2,1))+rows('Q5',-4,0)
    else:
        groups.append((rows('C42',(2,1))+rows('Q4',-2), 'Ua Va'))
        ends = rows('C32',2)+rows('Q3',0)+rows('C43',(2,1))+rows('C52',4)
    return groups, ends


class Filter:
    def __init__(self, matched):
        self.name = 'Matched' if matched else 'Half'
        self.r, c = conic(matched)
        r = self.r
        names = ('n h A I2 I4 pp pp2'.split()+STRENGTH[2]+STRENGTH[3][:3]+STRENGTH[4]+
                 STRENGTH[5]+'I6 pp4 U V Ua Va U2 V2 Z'.split())
        self.slots = dict(zip(names, range(33)))
        assert self.slots['Z'] == 32
        groups, ends = selection(matched)
        self.keys = sorted([k for keys,_ in groups for k in keys]+ends,
                           key=lambda k: (LABELS.index(k[0]),k[1:]))
        self.rows = []
        self.mult = []
        self.steps = []
        self.rules = []
        for k in self.keys:
            p = c[k]
            d = denom(p)
            self.rows.append(p*d)
            self.mult.append(d)
        for keys, variables in groups:
            for v in variables.split():
                for k in keys:
                    p, factors = self.read(k)
                    pivot = r.diff(p,v)
                    if len(pivot) == 1:
                        break
                else:
                    raise ValueError((keys, v))
                keys.remove(k)
                (m,a), = pivot.to_dict().items()
                deg = dict(zip(r.names,m))
                inv = r.h**deg['n']*r.n**deg['h']*r.g['Z']**deg['A']*r.g['A']**deg['Z']/a
                assert r.red(pivot*inv)==1
                val = r.red(r.g[v]-inv*p)
                assert not r.diff(val,v)
                i = self.step(r.g[v]-val, {j:inv*y for j,y in factors.items()})
                self.rules.append((i,v,val))
        self.endrows = []
        if matched:
            p, a = self.read(ends.pop(0))
            q, b = self.read(ends.pop(0))
            # F, using both residuals to remove the possible vanishing pivot.
            A, i, n, h = r.get('A I2 n h')
            F = (A**2-1)*(12*A*i**4*n+4*A*i**2*n**3-8*i**3*n**2+8*i**2*n-2*n**3)-3*A*n+8*i
            assert not r.red((A*p-2*q)*A*h-F)
            self.endrows.append(self.step(F, {j:A*h*(A*a.get(j,0)-2*b.get(j,0)) for j in a.keys()|b.keys()}))
        for k in ends:
            self.endrows.append(self.step(*self.read(k)))
        print(self.name, 'input lengths', [len(p) for p in self.rows[:len(self.keys)]],
              'end lengths', [len(self.rows[i]) for i in self.endrows], flush=True)

    def read(self, k):
        r = self.r
        j = self.keys.index(k)
        p = self.rows[j]/self.mult[j]
        factors = {j:r.one/self.mult[j]}
        for i,v,a in self.rules:
            if not r.diff(p,v):
                continue
            # A polynomial difference quotient, prior to Laurent reduction.
            q = p.compose(*(a if w==v else r.g[w] for w in r.names))
            f, rem = divmod(p-q,r.g[v]-a)
            assert not rem
            factors[i] = -r.red(f)/self.mult[i]
            p = r.red(q)
        return p, factors

    def step(self, p, factors):
        r = self.r
        factors = {i:r.red(y) for i,y in factors.items() if y}
        assert not r.red(sum((self.rows[i]*y for i,y in factors.items()),r.z)-p)
        d = denom(p)
        w = denom(*(y*d for y in factors.values()))
        self.steps.append((-w,p*d,[(i,y*d*w) for i,y in sorted(factors.items())]))
        self.rows.append(p*d)
        self.mult.append(d)
        return len(self.rows)-1

    def write(self):
        def enc(p): return text(p,self.slots)
        tag = self.name
        ns = 'QS.ClockCurve.Curve.Harmonic.' + tag
        lines = ['module','','public import QS.Lib.ClockHarmonicCheck','',
                 '/-! Generated by gen/clock_harmonic.py. Coefficients and triangular eliminations. -/',
                 '', '@[expose] public section', '', 'namespace '+ns, '','open Cert','']
        if self.name == 'Matched':
            lines.extend(['-- The uneliminated quintic panels contain up to 1100 terms each.',
                          'set_option maxHeartbeats 1000000',''])
        labs = []
        for lab in LABELS:
            entries = []
            for t,(key,d,j) in enumerate(self.keys):
                if lab==key:
                    entries.append(f'({32+d//2},{j},{self.mult[t]},{enc(self.rows[t])})')
            if entries:
                labs.append(lab)
                lines.extend([f'def {lab} : Panel := [\n  '+',\n  '.join(entries)+']',''])
        lines.extend(['def initial : List CPoly :=\n  '+' ++ '.join('equations '+l for l in labs),''])
        for j,(w,p,terms) in enumerate(self.steps):
            pairs = ',\n    '.join(f'({i},{enc(y)})' for i,y in terms)
            lines.extend([f'def step{j} : Step := ({w},{enc(p)},[\n    '+pairs+'])',''])
        lines.extend(['def steps : List Step := '+lean_list(f'step{j}' for j in range(len(self.steps))),
                      '','end '+ns,''])
        return '\n'.join(lines)


def transformed(f):
    """Write each of the four rows as n^a A^d times a polynomial
    in x=n²/A, u=A I₂/n, b=A². No I₂ is inverted."""
    r = f.r
    ring = fmpq_mpoly_ctx.get(('x', 'u', 'b'))
    for i in f.endrows:
        data = {}
        for m,w in f.rows[i].to_dict().items():
            deg = {k:int(d) for k,d in zip(r.names,m) if d}
            assert deg.keys() <= set('n h I2 A Z'.split())
            j = deg.get('I2',0)
            s = deg.get('n',0)-deg.get('h',0)+j
            t = 2*(deg.get('A',0)-deg.get('Z',0)-j)+s
            assert (s,j,t) not in data
            data[s,j,t] = w
        s0 = min(k[0] for k in data)
        t0 = min(k[2] for k in data)
        assert all((s-s0)%2==0 and (t-t0)%4==0 for s,j,t in data)
        out = ring.from_dict({((s-s0)//2,j,(t-t0)//4):w for (s,j,t),w in data.items()})
        yield out, (s0,(t0-s0)//2)


def pivots(M):
    rr,rank = M.rref()
    j = 0
    idx = []
    for i in range(rank):
        while not rr[i,j]:
            j += 1
        idx.append(j)
        j += 1
    return idx


def solve(F,matched):
    """Support boxes found by inspecting trial modular lifts. Pick
    independent columns and rows modulo 65537, solve over Q, then
    check the full identity (in particular every discarded row)."""
    limits = ([(4,10,9,14),(3,8,7,10),(3,6,6,8),(2,6,5,6)] if matched else
              [(5,8,9,12),(4,6,6,8),(4,4,4,6),(4,4,4,6)])
    cols = [(i,k) for i,(*lim,t) in enumerate(limits) for k in itertools.product(
            *(range(d+1) for d in lim)) if sum(k)<=t]
    pol = [p.to_dict() for p in F]
    terms = [{tuple(x+y for x,y in zip(k,j)):int(w)
              for j,w in pol[i].items()} for i,k in cols]
    mons = sorted(set().union(*(q.keys() for q in terms)))
    rows = {m:i for i,m in enumerate(mons)}
    M = nmod_mat(len(mons),len(cols),65537)
    for j,q in enumerate(terms):
        for m,w in q.items():
            M[rows[m],j] = w
    I = pivots(M.transpose())
    J = pivots(M)
    A = fmpz_mat([[terms[j].get(mons[i],0) for j in J] for i in I])
    target = (0,0,3 if matched else 0)
    B = fmpz_mat([[int(mons[i]==target)] for i in I])
    D = A.solve(B)
    R = F[0].context()
    sols = [R.from_dict({cols[j][1]:D[k,0] for k,j in enumerate(J)
            if cols[j][0]==i}) for i in range(4)]
    assert sum(p*q for p,q in zip(sols,F)) == R.gen(2)**target[2]
    print('Exact lift of', 'b^'+str(target[2]), len(I), 'pivots, supports',
          [len(p) for p in sols])
    return sols


def finish(matched):
    f = Filter(matched)
    r = f.r
    F, offsets = zip(*transformed(f))
    sols = solve(F,matched)
    # Pull back the entire identity to the original Laurent parameters.
    # This identity, not the auxiliary variable transformation, is checked.
    A,Z,n,h,i = r.get('A Z n h I2')
    def term(s,t):
        return n**max(s,0)*h**max(-s,0)*A**max(t,0)*Z**max(-t,0)
    cofactors = {}
    for key,p,(s,t) in zip(f.endrows,sols,offsets):
        v = sum((w*i**int(b)*term(2*a-b-s,2*c+b-a-t-(6 if matched else 0))
                 for (a,b,c),w in p.to_dict().items()),r.z)
        cofactors[key] = v
    f.step(r.one,cofactors)
    output = OUT / ('ClockHarmonic'+f.name+'.lean')
    output.write_text(f.write())
    print(output.name,output.stat().st_size)


def checks(matched, original_q5=False):
    tag = 'Matched' if matched else 'Half'
    start = 'ClockHarmonic'+tag
    namespace = 'QS.ClockCurve.Curve.Harmonic.'+tag
    flag = 'true' if matched else 'false'
    tables = {'Q2':(39,'jet_Q2_0',3), 'C32':(39,'jet_C32_0',24), 'Q3':(39,'jet_Q3_0',12),
              'C42':(48,'row42',120), 'C43':(48,'row',360), 'Q4':(50,'rowQ4',60),
              'C52':(66,'row52',4320), 'C54':(66,'row54',8640)}
    groups = {'Low':['Q2','C32','Q3'], 'End':['unit'], 'Four':['C42','C43','Q4'],
              'Five':['C52']+(['C54'] if matched else [])}
    if matched:
        groups['Last'] = ['Q5']
    if original_q5:
        groups = {'Last': ['Q5']}
    out = OUT if not original_q5 else ROOT / 'lean-pressure/scratch'
    out.mkdir(exist_ok=True)
    # Scope the larger allowance to each full comparison. Low and End
    # already check with the default. Q5 also computes the solved table.
    budgets = {
        'C42': (40_000_000, 'Substitute 48 slots and project the full 7811-term C₄₂ row.'),
        'C43': (40_000_000, 'Project the pilot C₄₃ row and its quartic correction together.'),
        'Q4': (40_000_000, 'Substitute 50 slots and project the full 17807-term Q₄ row.'),
        'C52': (100_000_000, 'The 66-slot projection of all 84364 C₅₂ terms exceeds the default.'),
        'C54': (100_000_000, 'Substitute 66 slots and project the full 33493-term C₅₄ row.'),
        'Q5': (1_000_000_000, 'Solve degree five, differentiate the solved shape and project Q₅ in one reduction.'
               if original_q5 else 'Recompute degrees 1–5, specialize after each solve and project the full Q₅ panel.'),
    }
    for group,tests in groups.items():
        lines = ['module','', 'public import QS.Data.'+start]
        if group != 'End':
            dep = ('Fifth' if original_q5 else 'Reduced') if group == 'Last' else 'Rows'
            lines.append('public import QS.Lib.ClockHarmonic'+dep)
        lines.extend(['','/-! Generated by gen/clock_harmonic.py. Direct kernel comparisons. -/',
                      '', '@[expose] public section', '', 'namespace '+namespace, ''])
        if group != 'End':
            lines.extend(['open RowLift PressurePlace.Quartic PressurePlace.Quintic',''])
        lines.extend(['-- The kernel traverses long packed coefficient lists.',
                      'set_option maxRecDepth 1000000',''])
        for key in tests:
            if key == 'unit':
                check = 'run initial steps'
            elif key == 'Q5':
                t = 'Fifth.tab' if original_q5 else 'Fifth.reduced'
                check = f'comparePanel (Fifth.value {t}) (Fifth.denom {t}) Q5'
            else:
                n,row,scale = tables[key]
                check = f'comparePanel (packed {flag} {n} {row}) {scale} {key}'
            if key in budgets:
                beats, reason = budgets[key]
                lines.extend(['-- '+reason, f'set_option maxHeartbeats {beats} in'])
            lines.extend([f'theorem check{key} : {check} = true := by',
                          '  decide +kernel',''])
        lines.extend(['end '+namespace,''])
        (out/(start+group+'.lean')).write_text('\n'.join(lines))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--original-q5', action='store_true')
    if parser.parse_args().original_q5:
        checks(True, original_q5=True)
    else:
        finish(False)
        finish(True)
        checks(False)
        checks(True)
