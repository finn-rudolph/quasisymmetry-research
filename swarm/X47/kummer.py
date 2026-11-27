# Last updated 2026-11-27 02:17 by X47
"""Contract a Kummer pullback Gröbner basis to the original weighted monomial order."""
import argparse
import hashlib
import json
from pathlib import Path

from qslib import msolve, singular

def contract(basis, names, weights, p):
    result={}
    for row in basis:
        f=msolve.parse_polynomial(row,names)
        residues={tuple(m%w for m,w in zip(e,weights)) for e in f}
        assert len(residues)==1,('nonhomogeneous Kummer basis polynomial',row[:100])
        (r,)=residues
        # Multiply by the minimal exponent vector that reaches the invariant ring.
        d=tuple((-a)%w for a,w in zip(r,weights))
        g={tuple((a+b)//w for a,b,w in zip(e,d,weights)):int(c)%p for e,c in f.items()}
        def key(e):return sum(a*b for a,b in zip(e,weights)),tuple(-v for v in reversed(e))
        L=max(g,key=key)
        if L not in result or len(g)<len(result[L]):result[L]=g
    generators=[]
    for L in sorted(result,key=key):
        if not any(all(a<=b for a,b in zip(M,L)) for M,_ in generators):
            generators.append((L,result[L]))
    return generators

def call(args):
    ans=msolve.read_answer(args.answer,mode='g2')
    assert ans.ok and ans.char==65521
    weights=tuple(map(int,args.weights.split(',')))
    assert len(weights)==len(ans.variables) and min(weights)>0
    gs=contract(ans.basis,ans.variables,weights,ans.char)
    out=[{'lead':M,'polynomial':[[e,c] for e,c in q.items()]} for M,q in gs]
    Path(args.out).write_text(json.dumps({'char':ans.char,'names':ans.variables,'weights':weights,'basis':out},separators=(',',':')))
    print('contracted',len(ans.basis),'to',len(gs),'basis elements with',sum(len(q) for _,q in gs),'terms',flush=True)
    print('contracted data SHA256',hashlib.sha256(Path(args.out).read_bytes()).hexdigest(),flush=True)
    if args.colon:
        expr=[]
        for M,q in gs:
            expr.append('+'.join(str(c)+''.join('*'+n+'^'+str(e) if e!=1 else '*'+n for n,e in zip(ans.variables,m) if e) for m,c in q.items()))
        script=[singular.ring(ans.char,ans.variables,order='wp('+','.join(map(str,weights))+')'),
                'ideal B='+',\n'.join(expr)+';attrib(B,"isSB",1);',
                f'poly mon={args.theta}^{args.order};poly rem=reduce(mon,B);',
                singular.emit('rem','string(rem)'),singular.emit('size','size(B)'),singular.emit('dim','dim(B)'),
                'poly ctl=lead(B[1]);',singular.emit('lead','string(ctl)'),
                'option(redSB);ideal C=std(quotient(B,ideal(mon)));',singular.emit('colon_dim','dim(C)'),
                singular.emit('colon_size','size(C)'),
                f'write("{args.colon}","ideal C="+string(C)+";");']
        report=singular.run('\n'.join(script),timeout=args.seconds,max_rss_gb=2.5)
        print(report.summary(),report.values if report.ok else report.raw_values,flush=True)
        if not report.ok:
            print(report.errors[-500:],flush=True)
            raise SystemExit(3)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('answer');p.add_argument('weights');p.add_argument('out')
    p.add_argument('--theta',default='g1');p.add_argument('--order',type=int,default=2)
    p.add_argument('--colon');p.add_argument('--seconds',type=int,default=120)
    call(p.parse_args())
