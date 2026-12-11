"""Generate the stored proof from a hand-selected sign tree. check.py does not import this file."""
from fractions import Fraction
from itertools import combinations
import json
from pathlib import Path
import sympy as sp

import affine as af
from field_faces import b,q,L,P,PARAM,cleared,groups

HERE = Path(__file__).resolve().parent
dl = PARAM['dl']


class Witnesses:
    """Precompute inverses for the independent subsets of at most three premises."""
    def __init__(self, cell):
        self.basis = af.premises(cell)
        self.solvers = []
        for size in range(1,4):
            for cols in combinations(range(len(self.basis)),size):
                vectors = [self.basis[i][0] for i in cols]
                matrix = sp.Matrix(vectors).T
                for axes in combinations(range(3),size):
                    square = matrix.extract(axes,range(size))
                    if square.det():
                        inv = square.inv()
                        self.solvers.append((cols,axes,tuple(map(Fraction,inv)),vectors))
                        break

    def prove(self, form, strict):
        if tuple(form) == af.ZERO and not strict:
            return []
        for cols,axes,inv,vectors in self.solvers:
            k = len(cols)
            weights = [sum(inv[i*k+j]*form[h] for j,h in enumerate(axes)) for i in range(k)]
            if min(weights) < 0:
                continue
            if strict and not any(w and self.basis[i][1] for w,i in zip(weights,cols)):
                continue
            if all(sum(w*v[i] for w,v in zip(weights,vectors)) == form[i] for i in range(3)):
                return [[idx,str(w)] for idx,w in zip(cols,weights) if w]
        raise ValueError(f'no proof of {form} (strict={strict}) from {self.basis}')


def leaf(label, pt, decision):
    return {'label':label,'point':tuple(map(Fraction,pt)),'decision':decision}


def split(form, lo, eq, hi):
    v = af.vector(form)
    assert all(a.denominator == 1 for a in v)
    return (tuple(map(int,v)),[lo,eq,hi])


def single(row, guard, target, conclusion='exclude'):
    return (conclusion,guard,target,{row:sp.Integer(1)})


def pair(a, s, target):
    # Guard factors of the two faces. The first normalized face divides the second minus target.
    return ('pair',a,s,target)


def tree(chart):
    small = lambda pt: leaf('small',pt,single('F',L**2/64,b))
    if chart in 'CD':
        sign = 1 if chart == 'C' else -1
        return split(b+q-2,
            small((1,-1)),
            leaf('quadrupole tie',(3,-1),
                 pair(L**2*b/64,-sign*L**3/2048,2*b*(b+1)*(b+2))),
            leaf('large quadrupole',(2,1),single('F',-L**3*P/16,(b+q)*(2*b+q-2))))
    slope = single('S',dl*P/2,1)
    return split(q-b,
        split(b-1,
            small(('1/2','1/4')),
            split(q,
                'empty',
                leaf('cell ii',(1,0),single('F',L**2/64,L**2+1,'conclude')),
                leaf('polar spin below the tie',(1,'1/2'),
                     pair(L**2/64,-L**2*P/2048,q*(q+2)*(q+3)))),
            leaf('large ell',(2,1),single('F',L**4/64,b*(3*b-2)))),
        split(b-1,
            small(('1/2','1/2')),
            leaf('double tie',(1,1),pair(L**2/64,-L**2*P/2048,12)),
            leaf('transfer',(2,2),single('F',L**2*b*(3*b-2)/64,L**2-P**2,'transfer'))),
        split(q-1,
            small(('1/4','1/2')),
            leaf('unit spin exponent',('1/2',1),pair(L**2*b/64,-L**2*P/2048,3*(b+3))),
            split(q-b-2,
                leaf('large spin',(1,2),single('F',-L**2*P**2/64,q*(b+2*q-2))),
                leaf('slope tie',(1,3),slope),leaf('slope strict',(1,4),slope))))


def nonzero(polynomial, chart, solver):
    scalar,factors = sp.factor_list(polynomial)
    data = {'scalar':str(scalar),'factors':[]}
    for f,power in factors:
        record = {'factor':str(f),'power':int(power)}
        if f in (L,P,dl):
            if f == P and chart == 'Z':
                record['positive_q'] = solver.prove(af.Q,True)
        else:
            record['positive'] = solver.prove(af.vector(f),True)
        data['factors'].append(record)
    return data


def leaf_data(info,cell,chart,rows):
    solver = Witnesses(cell)
    def face(name):
        b0, q0 = info["point"]
        row = rows[name]
        weights = {key: key[0]*b0 + key[1]*q0 + key[2] for key in row}
        maximum = max(weights.values())
        keys = sorted(key for key, value in weights.items() if value == maximum)
        poly = sum(row[key] for key in keys)
        ref = keys[0]
        orders = []
        for key in sorted(rows[name]):
            diff = af.sub(ref,key)
            if key in keys:
                orders.append([solver.prove(diff,False),solver.prove(af.neg(diff),False)])
            else:
                orders.append([solver.prove(diff,True)])
        eq = sp.factor(poly.subs(af.hull(cell),simultaneous=True))
        return eq, {'top':keys,'on_hull':str(eq),'comparisons':orders}

    decision = info['decision']
    if decision[0] == 'pair':
        _,a,s,target = decision
        f,fd = face('F')
        g,gd = face('G')
        faces = {'F':fd,'G':gd}
        quotient = sp.cancel((g/s-target)/(f/a))
        assert sp.denom(quotient).is_Integer
        cfs = {'F':-s*quotient,'G':a}
        kind,guard = 'exclude',a*s
    else:
        kind,guard,target,cfs = decision
        faces = {r:face(r)[1] for r in cfs}
    out = {'leaf':info['label'],'cell':[[list(v),rel] for v,rel in cell], 'faces':faces,
           'kind':kind,'cofactors':{r:str(sp.factor(c)) for r,c in cfs.items()},
           'guard':str(sp.factor(guard)), 'guard_nonzero':nonzero(guard,chart,solver),
           'target':str(sp.factor(target))}
    if kind == 'exclude':
        out['target_nonzero'] = nonzero(target,chart,solver)
    return out


def assemble(node,cell,chart,rows):
    if node == 'empty':
        # q >= 0 and -q > 0.
        base = af.premises(cell)
        pos = base.index((af.Q,False))
        neg = base.index((af.neg(af.Q),True))
        return {'empty':[[pos,'1'],[neg,'1']]}
    if isinstance(node,dict):
        return leaf_data(node,cell,chart,rows)
    form,children = node
    return {'split':list(form),'children':[
        assemble(child,cell+[af.branch(form,sign)],chart,rows) for sign,child in zip((-1,0,1),children)]}


def main():
    src = cleared()
    for chart in 'ZCD':
        rows = groups(src,chart)
        data = {'chart':chart,'domain':af.domain(chart),
                'rows':{r:[[list(k),str(v[k])] for k in sorted(v)] for r,v in rows.items()},
                'tree':assemble(tree(chart),af.domain(chart),chart,rows)}
        file = HERE / ('certificate_'+chart+'.json')
        file.write_text(json.dumps(data,indent=1)+'\n')
        print(chart, file.stat().st_size, 'bytes')


if __name__ == '__main__':
    main()
