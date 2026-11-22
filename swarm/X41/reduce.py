# Last updated 2026-11-22 15:15 by X41 (Codex)
"""Guarded exact polynomial elimination of J v=0, v_s0=1.
Read prior's exact J; choose only background-independent pivots. Every removed
nonconstant row factor is recorded as a guard, and must involve h,g only.
"""
import sys, json, gzip, time, hashlib
from pathlib import Path
from flint import fmpq_mpoly_ctx, fmpq, Ordering
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE/'prior'))
from jrank import load

def build(L, spec=None):
    par, cols, raw=load(L)
    ctx=fmpq_mpoly_ctx.get(par,ordering=Ordering.lex)
    rows=[]
    for st,lab,r in raw:
        row={k:ctx.from_dict({e:fmpq(c.numerator,c.denominator) for e,c in terms}) for k,terms in r.items()}
        if spec:
            imgs=list(ctx.gens())
            for nm,val in spec.items(): imgs[par.index(nm)]=ctx.constant(val)
            row={k:f.compose(*imgs) for k,f in row.items()}
            row={k:f for k,f in row.items() if f}
        rows.append({'st':st,'lab':lab,'r':row})
    return par,cols,ctx,rows

def clean(row,guards):
    row={k:f for k,f in row.items() if f}
    if not row:return row
    vals=list(row.values()); g=vals[0]
    for f in vals[1:]:
        g=g.gcd(f)
        if g.is_constant():break
    if not g.is_constant():
        if any(g.degrees()[2:]):
            # Preserve genuine background factors; they are not units on our chart.
            return row
        guards.add(str(g))
        row={k:f/g for k,f in row.items()}
    # Normalise rational leading coefficient only.
    lead=next(iter(row.values())).leading_coefficient()
    return {k:f/lead for k,f in row.items()}

def run(L,spec=None):
    t=time.time();par,cols,ctx,rows=build(L,spec)
    guards=set();pivots=[]; todo=[c for c in cols if c!='s0']
    for e in rows:e['r']=clean(e['r'],guards)
    while todo:
        options=[]
        for i,e in enumerate(rows):
            for v,f in e['r'].items():
                if v in todo and not any(f.degrees()[2:]):
                    options.append(((e['st'],len(f),f.total_degree(),sum(len(c) for c in e['r'].values())),i,v))
        if not options:break
        _,i,v=min(options); e=rows.pop(i); row=e['r']; pivot=row[v]
        if not pivot.is_constant():guards.add(str(pivot))
        todo.remove(v);pivots.append((v,e))
        print('pivot',len(pivots),v,e['st'],e['lab'],'=',pivot,'remaining',len(rows),'time',round(time.time()-t,2),flush=True)
        for r in rows:
            rr=r['r']
            if v not in rr:continue
            c=rr[v]
            r['r']=clean({k:pivot*rr.get(k,ctx.constant(0))-c*row.get(k,ctx.constant(0)) for k in set(rr)|set(row) if k!=v},guards)
        rows=[r for r in rows if r['r']]
    print('remaining columns',todo,'rows',len(rows),'guards',len(guards),flush=True)
    for i,r in enumerate(rows):
        print('row',i,r['st'],r['lab'],[(v,len(f),f.total_degree()) for v,f in r['r'].items()],flush=True)
    def pack(e):return {'st':e['st'],'lab':e['lab'],'r':{v:str(f) for v,f in e['r'].items()}}
    tag=f'reduced_L{L}'+(''.join('_'+k+'_'+str(v).replace('-','m') for k,v in spec.items()) if spec else '')
    out={'L':L,'par':par,'cols':cols,'guards':sorted(guards),'pivots':[(v,pack(e)) for v,e in pivots],'residual':[pack(e) for e in rows]}
    path=HERE/'runs'/f'{tag}.json';path.write_text(json.dumps(out,indent=2)+'\n')
    print('wrote',path,'bytes',path.stat().st_size,'sha256',hashlib.sha256(path.read_bytes()).hexdigest(),flush=True)
    return out
if __name__=='__main__':
    L=int(sys.argv[1]);spec={k:int(v) for k,v in (x.split('=') for x in sys.argv[2:])}
    run(L,spec or None)
