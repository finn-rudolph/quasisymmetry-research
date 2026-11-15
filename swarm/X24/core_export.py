"""Exact polynomial-circuit handoff for fixed-2-jet MHS stage N.

Write ONLY under swarm/X24/. Run ONLY via swarm/sw run X24.
No nonlinear elimination or finite-type claim is made. Integer arithmetic
constructs the equations; checks against M19's independent series engine use F_p.
"""
from __future__ import annotations
import argparse
import gzip
import json
from pathlib import Path
from math import comb
import random
import sys
import time

HERE = Path(__file__).resolve().parent


def mons(n):
    return [(a, b, d-a-b) for d in range(n+1)
            for a in range(d, -1, -1) for b in range(d-a, -1, -1)]


class Circuit:
    def __init__(self):
        self.nodes = []
        self.cache = {}
        self.deg = []
        self.highdeg = []
        self.zero = self.const(0)
        self.one = self.const(1)

    def node(self, t, deg=0, hd=0):
        old = self.cache.get(t)
        if old is not None:
            return old
        j = len(self.nodes)
        self.cache[t] = j
        self.nodes.append(t)
        self.deg.append(deg)
        self.highdeg.append(hd)
        return j

    def const(self, a):
        return self.node(('c', int(a)))

    def var(self, i, high=False):
        return self.node(('v', i), 1, int(high))

    def add(self, a, b):
        if a == self.zero: return b
        if b == self.zero: return a
        na, nb = self.nodes[a], self.nodes[b]
        if na[0] == nb[0] == 'c': return self.const(na[1]+nb[1])
        a, b = sorted((a, b))
        return self.node(('+', a, b), max(self.deg[a], self.deg[b]),
                         max(self.highdeg[a], self.highdeg[b]))

    def mul(self, a, b):
        if a == self.zero or b == self.zero: return self.zero
        if a == self.one: return b
        if b == self.one: return a
        na, nb = self.nodes[a], self.nodes[b]
        if na[0] == nb[0] == 'c': return self.const(na[1]*nb[1])
        a, b = sorted((a, b))
        return self.node(('*', a, b), self.deg[a]+self.deg[b],
                         self.highdeg[a]+self.highdeg[b])

    def neg(self, a): return self.mul(self.const(-1), a)

    def evaluate(self, values, prime):
        out = []
        for t in self.nodes:
            if t[0] == 'c': v = t[1]
            elif t[0] == 'v': v = values[t[1]]
            elif t[0] == '+': v = out[t[1]]+out[t[2]]
            else: v = out[t[1]]*out[t[2]]
            out.append(v % prime)
        return out


class Series:
    def __init__(self, circuit, order):
        self.C, self.order = circuit, order
        self.zero = {}
        self.one = {(0, 0, 0): circuit.one}

    def add(self, *args):
        out = {}
        for f in args:
            for m, v in f.items():
                out[m] = self.C.add(out.get(m, self.C.zero), v)
        return {m: v for m, v in out.items() if v != self.C.zero}

    def scale(self, f, v):
        return {m: self.C.mul(a, v) for m, a in f.items()}

    def neg(self, f): return self.scale(f, self.C.const(-1))

    def mul(self, f, g):
        out = {}
        for m, a in f.items():
            dm = sum(m)
            for n, b in g.items():
                if dm + sum(n) > self.order: continue
                k = tuple(m[i]+n[i] for i in range(3))
                out[k] = self.C.add(out.get(k, self.C.zero), self.C.mul(a, b))
        return {m: v for m, v in out.items() if v != self.C.zero}

    def d(self, f, j):
        out = {}
        for m, a in f.items():
            if not m[j]: continue
            n = list(m); n[j] -= 1
            out[tuple(n)] = self.C.mul(a, self.C.const(m[j]))
        return out

    def grad(self, f): return [self.d(f, j) for j in range(3)]
    def dot(self, a, b): return self.add(*(self.mul(a[j], b[j]) for j in range(3)))
    def div(self, a): return self.add(*(self.d(a[j], j) for j in range(3)))

    def curl(self, a):
        return [self.add(self.d(a[2], 1), self.neg(self.d(a[1], 2))),
                self.add(self.d(a[0], 2), self.neg(self.d(a[2], 0))),
                self.add(self.d(a[1], 0), self.neg(self.d(a[0], 1)))]

    def cross(self, a, b):
        return [self.add(self.mul(a[1], b[2]), self.neg(self.mul(a[2], b[1]))),
                self.add(self.mul(a[2], b[0]), self.neg(self.mul(a[0], b[2]))),
                self.add(self.mul(a[0], b[1]), self.neg(self.mul(a[1], b[0])))]


def fixed_value(kind, lev, comp, mon, seed='simple'):
    """The rational Z2 seed, with all unlisted fixed coefficients zero."""
    if seed == 'generic':
        if kind == 'p':
            return {(1,0,0):1,(2,0,0):1,(1,1,0):2,(0,2,0):3,
                    (1,0,1):-1,(0,1,1):-1,(0,0,2):-1}.get(mon,0)
        if kind == 'B':
            data = [{(1,0,0):1,(0,1,0):1,(0,0,1):2},
                    {(1,0,0):-4,(0,1,0):-2,(0,0,1):2},
                    {(0,0,0):1,(1,0,0):1,(0,1,0):2,(0,0,1):1}]
            return data[comp].get(mon,0)
        if kind == 'c': return 2 if lev == 1 else 1
        return 3
    if kind == 'p':
        return {(1,0,0):1, (0,1,1):-2, (0,0,2):-1}.get(mon, 0)
    if kind == 'B':
        data = [{(0,1,0):2, (0,0,1):2},
                {(0,1,0):-1, (0,0,1):2},
                {(0,0,0):1, (1,0,0):1, (0,1,0):2, (0,0,1):1}]
        return data[comp].get(mon, 0)
    if kind == 'c': return 2 if lev == 1 else 0
    return 0


def build(stage, seed='simple'):
    C = Circuit(); R = Series(C, stage)
    cutoff = (stage+1)//2
    variables, coords = [], {}
    fields = {'p':{}, 'B':[{}, {}, {}], 'c':{}, 'd':{}}
    for lev in range(1, stage+1):
        columns = [('p', 0, m) for m in mons(lev) if sum(m) == lev]
        columns += [('B', c, m) for c in range(3) for m in mons(lev-1) if sum(m) == lev-1]
        columns += [('c', 0, (lev-1,))]
        if lev >= 2: columns += [('d', 0, (lev-2,))]
        for kind, comp, mon in columns:
            if lev <= 2 and seed != 'unfixed':
                v = C.const(fixed_value(kind, lev, comp, mon, seed))
            else:
                i = len(variables)
                name = f'{kind}{comp}_' + '_'.join(map(str, mon))
                variables.append({'name':name, 'kind':kind, 'level':lev,
                                  'component':comp, 'monomial':list(mon)})
                v = C.var(i, high=lev>cutoff)
            coords[(kind, lev, comp, tuple(mon))] = v
            if kind == 'B': fields[kind][comp][mon] = v
            elif kind in ('c','d'): fields[kind][mon[0]] = v
            else: fields[kind][mon] = v
    p, B = fields['p'], fields['B']
    powers = [R.one]
    for _ in range(stage): powers.append(R.mul(powers[-1], p))
    prof = {}
    for kind in ('c','d'):
        prof[kind] = R.add(*(R.scale(powers[k], v) for k, v in fields[kind].items()))
    F = R.dot(B, B)
    gp = R.grad(p)
    cross = R.cross(gp, B)
    N = [R.add(R.mul(prof['c'], B[j]), cross[j]) for j in range(3)]
    J = R.curl(B)
    DF = R.mul(prof['d'], F)
    E1 = [R.add(R.mul(F, J[j]), N[j], R.mul(DF, B[j])) for j in range(3)]
    E2 = R.div(B); E3 = R.dot(B, gp); Q = R.dot(N, R.grad(F))
    equations = []
    for lev in range(1, stage+1):
        if lev >= 2:
            mm = [m for m in mons(lev-2) if sum(m) == lev-2]
            for comp in range(3):
                for m in mm:
                    equations.append({'kind':'E1', 'level':lev, 'component':comp,
                                      'monomial':list(m), 'node':E1[comp].get(m,C.zero),
                                      'syzygy_drop':bool(comp==2 and m[2]>0)})
            for name, f in (('E2', E2), ('Q', Q)):
                for m in mm:
                    equations.append({'kind':name, 'level':lev, 'component':0,
                                      'monomial':list(m), 'node':f.get(m,C.zero), 'syzygy_drop':False})
        for m in mons(lev-1):
            if sum(m) != lev-1: continue
            equations.append({'kind':'E3', 'level':lev, 'component':0,
                              'monomial':list(m), 'node':E3.get(m,C.zero), 'syzygy_drop':False})
    G = R.dot(B, R.grad(F))
    if seed == 'unfixed':
        W = R.dot(B, R.cross(R.grad(F),R.grad(G))).get((0,0,0),C.zero)
    else:
        W = C.add(C.mul(C.const(2), G.get((0,1,0),C.zero)),
                  C.mul(C.const(-4), G.get((1,0,0),C.zero)))
    base = lambda f: f.get((0,0,0),C.zero)
    F0, C0 = base(F), fields['c'][0]
    gn = [base(v) for v in gp]
    pn = [base(v) for v in N]
    dF = [base(R.d(F,j)) for j in range(3)]
    dN = [[base(R.d(N[i],j)) for j in range(3)] for i in range(3)]
    cpminusd = C.add(fields['c'][1], C.neg(fields['d'][0]))
    Hnum = []
    for i in range(3):
        for j in range(3):
            first = C.mul(C.mul(C0,F0),C.add(dN[i][j],dN[j][i]))
            second = C.mul(C0,C.add(C.mul(pn[i],dF[j]),C.mul(pn[j],dF[i])))
            third = C.mul(C.mul(cpminusd,F0),C.add(C.mul(pn[i],gn[j]),C.mul(pn[j],gn[i])))
            Hnum.append(C.add(C.add(first,C.neg(second)),C.neg(third)))
    Hsq = C.zero
    gsq = C.zero
    for v in Hnum: Hsq=C.add(Hsq,C.mul(v,v))
    for v in gn: gsq=C.add(gsq,C.mul(v,v))
    guards = {'F0':F0,'C0':C0,'G0':base(G),'W0':W,'gradient_pressure_squared':gsq,
              'normalized_strain_numerator_squared':Hsq,
              'normalized_strain_numerator_entries':Hnum}
    low = [v for v in variables if v['level'] <= cutoff]
    high = [v for v in variables if v['level'] > cutoff]
    low_eq = [e for e in equations if (0 if seed=='unfixed' else 2) < e['level'] <= cutoff and not e['syzygy_drop']]
    high_eq = [e for e in equations if e['level'] > cutoff and not e['syzygy_drop']]
    roots = [e['node'] for e in equations]
    assert max(C.deg[r] for r in roots) <= (stage+2 if seed=='unfixed' else (stage-1)//2)
    assert max(C.highdeg[r] for r in roots) <= 1
    return C, R, variables, equations, W, guards, {
        'stage':stage, 'cutoff':cutoff, 'variables':len(variables),
        'low_variables':len(low), 'high_variables':len(high),
        'all_rows':len(equations), 'effective_low_rows':len(low_eq),
        'effective_high_rows':len(high_eq),
        'max_row_degree':max(C.deg[r] for r in roots),
        'max_high_degree':max(C.highdeg[r] for r in roots),
        'ranktwo_degree':C.deg[W],
        'circuit_nodes':len(C.nodes),
    }


def check(C, variables, equations, W, stage, prime, trials, seed='simple'):
    sys.path.insert(0, str(HERE.parent/'M19'))
    from cart import Cart
    import numpy as np
    S = Cart(stage, p=prime)
    vlookup = {(v['kind'],v['level'],v['component'],tuple(v['monomial'])):i
               for i,v in enumerate(variables)}
    rng = random.Random(2400+stage)
    for it in range(trials):
        values = [rng.randrange(prime) for _ in variables]
        out = C.evaluate(values, prime)
        X = np.zeros(S.nunk, dtype=np.int64)
        for i, (kind,lev,comp,mi) in enumerate(S.cols):
            mon = S.R.mons[mi] if kind in ('p','B') else (mi,)
            X[i] = (fixed_value(kind,lev,comp,mon,seed) if lev<=2 and seed!='unfixed' else
                    values[vlookup[(kind,lev,comp,tuple(mon))]]) % prime
        assert sum(int(X[S.cols.index(('B',1,j,0))])**2 for j in range(3))%prime, 'sample F0=0; change random seed'
        f = S.fields(X)
        expected = {'E1':[S.R.mul(f['F'],e) for e in f['E1']],
                    'E2':f['E2'],'E3':f['E3'],'Q':S.R.mul(f['F'],f['Q'])}
        for e in equations:
            a = expected[e['kind']]
            if e['kind']=='E1': a=a[e['component']]
            want = int(a[S.R.idx[tuple(e['monomial'])]]) % prime
            assert out[e['node']] == want, (it,e,out[e['node']],want)
        gg = S.adv(f['B'],f['F'])
        if seed == 'unfixed':
            wantW = int(S.dot(f['B'],S.cross(S.grad(f['F']),S.grad(gg)))[0])%prime
        else:
            wantW = (2*int(gg[S.R.idx[(0,1,0)]])-4*int(gg[S.R.idx[(1,0,0)]]))%prime
        assert out[W] == wantW
        if seed!='unfixed': assert not S.residual(X)[S.rowlev<=2].any()
    return {'prime':prime,'random_trials':trials,'all_rows_match_M19':True,
            'ranktwo_matches':True,'fixed_Z2_verified':seed!='unfixed'}


def save(C, variables, equations, W, guards, stats, checks, tag, seed='simple'):
    outdir = HERE/'runs'; outdir.mkdir(exist_ok=True)
    chunks = []
    size = 25000
    for start in range(0, len(C.nodes), size):
        fname = f'{tag}.nodes_{start//size:04d}.json.gz'
        data = json.dumps(C.nodes[start:start+size],separators=(',',':')).encode()
        raw = gzip.compress(data,mtime=0)
        assert len(raw)<1900000
        (outdir/fname).write_bytes(raw)
        chunks.append({'file':fname,'start':start,'count':min(size,len(C.nodes)-start),'bytes':len(raw)})
    # Compact metadata has no evaluated candidates and no solver conclusion.
    seeddata = {'name':seed,'p':'x - 2*y*z - z^2',
                'B':['2*y+2*z','-y+2*z','1+x+2*y+z'],
                'C':'2','D':'0','fixed_levels':[1,2], 'G0':2,
                'normalized_strain':'[[0,5/2,0],[5/2,0,0],[0,0,0]]'}
    if seed == 'generic':
        seeddata.update(p='x+x^2+2*x*y+3*y^2-x*z-y*z-z^2',
                        B=['x+y+2*z','-4*x-2*y+2*z','1+x+2*y+z'],
                        C='2+p', D='3',
                        normalized_strain='[[4,-1,0],[-1,-4,0],[0,0,0]]')
    if seed == 'unfixed':
        seeddata = {'name':'unfixed','fixed_levels':[],
                    'description':'All base coefficients remain variables; p(0)=0 is a pressure-origin convention, with profile coefficients recentered under translations.'}
    metadata = {
        'format':'X24 integer polynomial circuit v1',
        'coefficient_field':'Q (all circuit constants are integers)',
        'seed':seeddata,
        'nodes':{'operations':{'c':'integer constant','v':'variable index','+':'sum of node IDs','*':'product of node IDs'},
                 'chunks':chunks},
        'variables':variables, 'equations':equations,
        'ranktwo_guard':{'node':W,'formula':('B0 dot (grad F cross grad G)(0)' if seed=='unfixed' else ('84' if seed=='generic' else '8')+'+4*B2_0_1_1-8*B2_1_0_1'),
                         'instructions':'Adjoin one new variable sat and equation sat*W-1=0.'},
        'regular_patch_guards':{'nodes':guards,
                               'normalized_strain_denominator':'H_ij = numerator_ij/(2*C0*F0^2)',
                               'instructions':'For the real regular patch require F0,C0,G0,W0,gradient_pressure_squared,normalized_strain_numerator_squared all nonzero. The squared norm guards are real equivalences; over C or F_p nonzero isotropic tensors can have zero squared norm.'},
        'affine_core':{'instructions':'Set variables with level>cutoff to zero to obtain b(z). Derivatives of roots with respect to those variables give M(z). Require low rows=0 and rank M=rank [M|-b]; no generic-rank assumption.',
                       'drop_rule':'syzygy_drop rows may be omitted only together with all lower-level equations and Q rows.'},
        'statistics':stats,'checks':checks,
        'limits':'Finite stage only. No Groebner decision, real-solution conclusion, or formal-germ existence claim.',
    }
    path = outdir/f'{tag}.json'
    data = json.dumps(metadata,separators=(',',':'))
    assert len(data.encode())<1900000
    path.write_text(data+'\n')
    return str(path.relative_to(HERE.parent.parent)), sum(x['bytes'] for x in chunks)


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--stage',type=int,default=11)
    ap.add_argument('--seed',choices=['simple','generic','unfixed'],default='simple')
    ap.add_argument('--prime',type=int,default=32003)
    ap.add_argument('--also-prime',type=int,action='append',default=[])
    ap.add_argument('--trials',type=int,default=2)
    ap.add_argument('--tag',default='core_stage11')
    args=ap.parse_args()
    assert 4<=args.stage<=11
    assert '/' not in args.tag and '..' not in args.tag
    t=time.monotonic()
    C,R,var,eq,W,guards,stats=build(args.stage,args.seed)
    print(json.dumps({'build':stats,'seconds':round(time.monotonic()-t,3)}),flush=True)
    checks=[check(C,var,eq,W,args.stage,p,args.trials,args.seed)
            for p in [args.prime]+args.also_prime]
    path,nbytes=save(C,var,eq,W,guards,stats,checks,args.tag,args.seed)
    print(json.dumps({'checks':checks,'manifest':path,'compressed_node_bytes':nbytes,
                      'seconds':round(time.monotonic()-t,3)}),flush=True)

if __name__=='__main__':main()
