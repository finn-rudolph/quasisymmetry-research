#!/usr/bin/env python3
"""Rank certificates over parameter fields for PROOF.md."""
import argparse
import re
from collections import defaultdict
from itertools import chain
from math import lcm, prod
from pathlib import Path
from subprocess import run

from verify import (choose_multipliers, elimination_data, equations, linear_system,
                    parse_polynomial, point_polynomials, rank_executable, scaled)

PRIME = 32003


def coefficient_system(case):
    groups = equations(6, {} if case=='i' else {'a':0})
    raw = list(chain.from_iterable(groups.values()))
    names = sorted(set(re.findall(r'\b[a-z]\w*',' '.join(raw)))-{'b'})
    weights = [int(v[0] in 'bgiat') for v in names]
    raw = [scaled(f,['b']+names,weights) for f in raw]
    order,variables = elimination_data(case)
    params = ['a','g','p'] if case=='i' else ['p','g']
    raw = linear_system(raw,names+['p'],'*'.join(params),order)
    result = []
    for poly in raw:
        f = {}
        for exp,c in parse_polynomial(poly, variables+params).items():
            j=len(variables)
            f.setdefault(exp[:j],{})[exp[j:]]=c
        result.append(f)
    return result, params, variables


def sample_value(poly, point):
    return sum(c.numerator*pow(c.denominator,-1,PRIME)*
               prod(pow(v,j,PRIME) for v,j in zip(point,e))
               for e,c in poly.items())%PRIME


def coefficient_matrix(system, multipliers):
    # Store just an index for each repeatedly used polynomial coefficient.
    coeffs=[]
    rows=[]
    monomials=set()
    for f,h in zip(system,multipliers,strict=True):
        terms=[]
        for e,c in f.items():
            terms.append((e,len(coeffs)))
            coeffs.append(c)
        for shift,v in h.items():
            if not v:
                continue
            row={tuple(x+y for x,y in zip(shift,e)):i for e,i in terms}
            rows.append(row)
            monomials.update(row)
    index={m:i for i,m in enumerate(sorted(monomials))}
    return [{index[e]:i for e,i in row.items()} for row in rows], coeffs, index


def kernel_support(rows, coeffs, cols, targets, exe):
    data = [f'{len(rows)} {cols} {sum(map(len,rows))} {len(targets)}',
            ' '.join(map(str,targets))]
    for i,row in enumerate(rows):
        data.extend(f'{i} {j} {coeffs[c]}' for j,c in row.items())
    result = run([exe,'--kernel'],input='\n'.join(data),text=True,
                 capture_output=True,check=True)
    dim,*indices = map(int,result.stdout.split())
    return dim,indices


def restrict_columns(rows,indices):
    index={j:i for i,j in enumerate(indices)}
    restricted=[]
    for row in rows:
        r={index[j]:v for j,v in row.items() if j in index}
        if r:
            restricted.append(r)
    return restricted


def pivot_schedule(rows,values):
    # Choose rows and pivots cheaply in a finite field. The verification
    # repeats the row operations in characteristic zero.
    rows=[{j:values[c] for j,c in r.items() if values[c]} for r in rows]
    active={i for i,r in enumerate(rows) if r}
    by_col=defaultdict(set)
    for i in active:
        for j in rows[i]:
            by_col[j].add(i)
    steps=[]
    while active:
        length=min(len(rows[i]) for i in active)
        _,i,j=min((len(by_col[j]),i,j) for i in active if len(rows[i])==length
                  for j in rows[i])
        r=rows[i]
        active.remove(i)
        inv=pow(r[j],-1,PRIME)
        for k in r:
            by_col[k].remove(i)
        affected=sorted(by_col[j])
        steps.append((i,j))
        for l in affected:
            other=rows[l]
            v=other[j]*inv%PRIME
            for k,c in r.items():
                t=(other.get(k,0)-v*c)%PRIME
                if t:
                    other[k]=t
                    by_col[k].add(l)
                elif k in other:
                    del other[k]
                    by_col[k].remove(l)
            if not other:
                active.remove(l)
    return steps


def stored_schedule():
    source = Path(__file__).with_name('pivots_i.txt')
    return [tuple(map(int,line.split())) for line in source.read_text().splitlines()]


def rank_upper(rows,coeffs,params,schedule):
    used=sorted({c for row in rows for c in row.values()})
    label={c:i for i,c in enumerate(used)}
    ncols=1+max(j for row in rows for j in row)
    denominator=lcm(*(v.denominator for i in used for v in coeffs[i].values()))
    data=[f"{len(rows)} {ncols} {len(used)} {len(params)} {len(schedule)}"]
    for i in used:
        data.append('+'.join(str(int(c*denominator))+
                             ''.join(f'*{v}^{k}' for v,k in zip('ABC',e) if k)
                             for e,c in coeffs[i].items()).replace('+-','-'))
    for row in rows:
        data.append(str(len(row))+' '+ ' '.join(f'{j} {label[c]}' for j,c in row.items()))
    data.extend(f'{i} {j}' for i,j in schedule)
    with rank_executable('parameter_rank.c',['-fopenmp']) as exe:
        run([exe],input='\n'.join(data),text=True,check=True)


def check(case):
    point_polys,variables=point_polynomials(case)
    mult=choose_multipliers(point_polys,variables,case)
    system,params,variables=coefficient_system(case)
    point=[3,5,7] if case=='i' else [7,5]
    rows,coeffs,index=coefficient_matrix(system,mult)
    values=[sample_value(c,point) for c in coeffs]
    target_names=['1'] if case=='i' else ['r2','t2j1']
    targets=[index[tuple(int(t==v) for v in variables)] for t in target_names]
    with rank_executable() as exe:
        nullity,indices=kernel_support(rows,values,len(index),targets,exe)
    outside=restrict_columns(rows,indices)
    schedule=stored_schedule() if case=='i' else pivot_schedule(outside,values)
    if len(schedule)!=len(indices)-nullity:
        raise RuntimeError("Inconsistent rank bounds")
    rank_upper(outside,coeffs,params,schedule)
    print(f'{case} verified over the parameter field. '
          f'{len(rows)} rows, {len(index)} columns, nullity {nullity}, '
          f'{len(indices)} selected columns, rank bound {len(schedule)}.',flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('case',choices=['i','ii-a'])
    args=parser.parse_args()
    check(args.case)
