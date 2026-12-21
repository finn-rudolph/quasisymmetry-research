"""Generate the homogeneous lower formulas and prove the slot filter on them.

swarm/sw run X324 -u swarm/X324/emit_sparse.py
This stage includes all lower input coefficients before projection, including the
ones that do not contribute to any of H,L,B. Integer products come from the
earlier generator. The check here compares the ordered signed product lists.
"""
from collections import defaultdict
from itertools import product
from math import prod
import sys
import traceback

import adjoint as ad
from emit_arithmetic import Contraction, CHART, SCRATCH, terms, header, footer, record
from emit_products import group, GROUPS
from emit_values import pack, HERE
from raw_contract import data, TO_LEAN
from factors import factors, split_one
from valuation import base


def source(n):
    return 'input_'+n.replace('.','_')


def head(t,imports):
    return header(t.ns,imports,'emit_sparse')+['open Sparse','']


def bank(t):
    p,X = data(t.a)
    original = len(t.factors)
    inputs,check = {},{}
    groups = defaultdict(list)
    for tag,c,fs in factors(p,X,metric=False,pruned=False):
        h,conv = TO_LEAN[tag]
        sign = c*(-1 if conv<0 else 1)
        names = []
        for n,m,f in fs:
            names.append(n)
            if n in inputs:
                assert check[n]==(m,f)
                continue
            check[n] = (m,f)
            entries = split_one(n,m,f,metric=False)
            inputs[n] = [(int(i),int(j),int(e),t.factor(key,x)) for i,j,e,key,x in entries]
        groups[h].append((int(sign),names))
    # Rebuild the ordered list of signed factors from the homogeneous groups.
    # No scale or target data are used for computing these lists.
    signed = defaultdict(list)
    for h,blocks in groups.items():
        seen = 0
        for sign,names in blocks:
            for xs in product(*(inputs[n] for n in names)):
                i,p0,e = (sum(x[j] for x in xs) for j in range(3))
                ids = tuple(x[3] for x in xs)
                z = p0-base(h,i)
                assert z>=0 and z%2==0 and 0<=e<=3 and p0%2==0
                seen += 1
                for j,byA,mult in ([(0,False,1)] if e<2 else [(0,False,-1),(1,True,2),(2,False,-1)]):
                    signed[h,i,p0//2+j,e%2].append((mult*sign,byA,ids))
        print(' ',h,len(blocks),'blocks',seen,'product terms before b²')
    for s in t.entries.values():
        e = 6 if s.key[0]=='C' else 1
        expect = []
        for z,ids in s.products:
            d = prod(t.factors[i][0] for i in ids)
            den,[(m,mult)] = pack(z*(e*d)/s.denom,CHART)
            assert den==1 and m in (0,1)
            expect.append((mult,m==1,ids))
        assert signed[s.key]==expect
    print(' ',len(inputs),'named homogeneous factors',sum(map(len,inputs.values())),'named slots',
          len(t.factors),'distinct profile polynomials. Previously selected',original)
    out = head(t,['FifthFromSparse',f'FifthCatalog{t.a}'])
    audit = ['# Lower entries in every homogeneous factor, v-index, signed k exponent, b exponent, factor index.',
             '# fac i has the value at this index multiplied by the positive scale in the final column.',
             '# Unselected coefficients are included. Empty polynomials have a heading and no entries.']
    for i,(d,z) in enumerate(t.factors):
        if i>=original:
            out.append(f'def fac{i} : Factor := ⟨{d}, {terms(d*z)}⟩')
    out.append('')
    for n,es in inputs.items():
        audit.append(f'# {n} homogeneous degree {check[n][0]}')
        vals = []
        for i,k,e,r in es:
            vals.append(f'⟨{i},{k},{e},fac{r}⟩')
            audit.append(' '.join(map(str,[n,i,k,e,r,t.factors[r][0]])))
        out += [f'def {source(n)} : List Atom :=', '  ['+', '.join(vals)+']','']
    for h in ad.NAMES:
        vals = []
        audit.append('# Signed products for '+('6C' if h=='C' else h))
        for c,names in groups[h]:
            vals.append(f'⟨{c},['+', '.join(map(source,names))+']⟩')
            audit.append(' '.join([h,str(c),*names]))
        out += [f'def list{h} : List Block :=','  ['+',\n   '.join(vals)+']','']
    out += ['def forms : Forms := ⟨listE,listG,listJ,listC⟩','']
    (HERE/f'lower_{t.a}.txt').write_text('\n'.join(audit)+'\n')
    record(f'FifthForms{t.a}','\n'.join(out+footer(t.ns)))


def columns(g):
    # The grade is required also in v-degree 4 even when no weight uses it.
    if g in ('C23','J23'):
        return [2,3,4]
    return list(map(int,g[1:])) if len(g)>1 else list(range(ad.DIM[g[0]]+1))


def prove(t,g):
    ss = [s for s in t.entries.values() if group(t,s)==g]
    out = head(t,[f'FifthForms{t.a}', f'FifthBlock{t.a}{g}'])
    h = g[0]
    b = base(h,0)
    for i in columns(g):
        out += [f'theorem grade{h}{i} : grade list{h} ({b}) {i} := by',
                '  unfold grade','  decide +kernel','']
    for s in ss:
        _,i,j,e = s.key
        n = j-base(h,i)//2
        odd = 'true' if e else 'false'
        out += [f'theorem find{s.idx} : select (entries list{h} ({b}) {i}) {n} {odd} =',
                f'    row{s.idx}.map forget := by rfl','']
    out += [f'theorem projected{g} (y : ℕ → ℝ) : Sums{g} (forms.forces y) y where']
    for s in ss:
        _,i,j,e = s.key
        n = j-base(h,i)//2
        odd = 'true' if e else 'false'
        get = 'select_six' if h=='C' else 'selected'
        step = '' if h=='C' else 'rw [one_mul]; '
        out += [f'  eq{s.idx} := by',
                f'    {step}exact {get} y (entries list{h} ({b}) {i}) {n} {odd} row{s.idx} find{s.idx}']
    record(f'FifthMatch{t.a}{g}','\n'.join(out+['']+footer(t.ns,'projected'+g)))


def assemble(t):
    imports = [f'FifthBank{t.a}']+[f'FifthMatch{t.a}{g}' for g in GROUPS[t.a]]
    out = head(t,imports)
    out += ['theorem graded : forms.Graded where']
    for h in ad.NAMES:
        keys = sorted(i for g in GROUPS[t.a] if g[0]==h for i in columns(g))
        assert keys==list(range(ad.DIM[h]+1))
        out += [f'  {h} := by',
                '    intro i hi',
                '    interval_cases i']
        out.extend(f'    · exact grade{h}{i}' for i in keys)
    out += ['','theorem projected (y : ℕ → ℝ) : Sums (forms.forces y) y where']
    out.extend(f'  from{g} := projected{g} y' for g in GROUPS[t.a])
    out += ['']
    record(f'FifthFilters{t.a}','\n'.join(out+footer(t.ns,'graded','projected')))


def main():
    if not __debug__: raise RuntimeError('Assertions required')
    for i in (sys.argv[1] if len(sys.argv)>1 else '12'):
        t = Contraction(int(i))
        bank(t)
        for g in GROUPS[t.a]: prove(t,g)
        assemble(t)
    print('PASS. Unfiltered homogeneous inputs reproduce all ordered signed products.')

if __name__ == '__main__':
    try: main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)
