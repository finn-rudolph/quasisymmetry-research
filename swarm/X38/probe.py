# Last updated 2026-11-21 09:56 by X38 (Codex)
"""X38 fixed-support experiments. Run only through swarm/sw run X38.

support SYS SUPP --polyorder nat|rev|xasc|xdesc|wasc|wdesc --weights 2,4,1,3,2,1
struct SYS SUPP STRUCT --order degasc --prime P
series SYS STRUCT PREFIX --N N --prime P
degree SERIES --save D.txt [--tails] [--factor]
convert CORE.pkl OUT.json H G S   (H,G,S affine pairs, e.g. 3,0 -7,2 2,11)

Support generators are permuted only for Singular, then mapped back to original
labels. A modular core is never silently interpreted at a different prime.
"""
import argparse
import datetime
import hashlib
import json
import os
import pickle
import random
import sys
import time
from fractions import Fraction

sys.path.insert(0, 'swarm/M53')
import cert_line as cl
from singrun import run
import numpy as np
from flint import nmod_poly, nmod_mpoly_ctx


def stamp():
    return datetime.datetime.now().strftime('%Y-%m-%d %H:%M')


def support(a):
    S, polys = cl.load_system(a.system)
    P = a.prime
    assert S.get('source', {}).get('modulus', P) == P
    names = S['vars']
    weights = tuple(map(int, a.weights.split(','))) if a.weights else (1,) * len(names)
    assert len(weights) == len(names)
    perm = list(range(len(polys)))
    def degree(i):
        return max(sum(e) for k, e in polys[i])
    def wdegree(i):
        return max(sum(x*y for x, y in zip(e, weights)) for k, e in polys[i])
    if a.polyorder == 'rev':
        perm.reverse()
    elif a.polyorder in ('xasc', 'xdesc', 'wasc', 'wdesc'):
        perm.sort(key=degree if a.polyorder.startswith('x') else wdegree,
                  reverse=a.polyorder.endswith('desc'))
    elif a.polyorder != 'nat':
        raise ValueError(a.polyorder)
    t0 = random.Random(a.seed).randrange(1, P)
    order = 'wp(%s)' % ','.join(map(str, weights)) if a.weighted else 'dp'
    body = ['ring r=%d,(%s),%s;' % (P, ','.join(names), order), 'option(redSB);',
            'ideal I=' + ',\n'.join(cl.sing_poly(cl.at_point_modp(polys[i], t0, P), names)
                                    for i in perm) + ';',
            'int tick=timer; system("--ticks-per-sec",1000); tick=timer;',
            'matrix T=lift(I,ideal(1)); print("LIFT ms "+string(timer-tick));',
            'int i; poly q; poly acc=0;',
            'for(i=1;i<=nrows(T);i++){acc=acc+I[i]*T[i,1];}',
            'print("CHECK "+string(acc));',
            'for(i=1;i<=nrows(T);i++){q=T[i,1]; while(q!=0){'
            'print("SUPP "+string(i)+" "+string(leadexp(q)));q=q-lead(q);}}',
            'print("END");quit;']
    script, out = a.support + '.sing', a.support + '.txt'
    with open(script, 'w') as f:
        f.write('// Last updated %s by X38 (Codex)\n' % stamp() + '\n'.join(body) + '\n')
    rc, elapsed, peak, why = run(script, out, a.seconds, 2.7)
    txt = open(out).read().splitlines()
    assert 'CHECK 1' in txt and 'END' in txt and not any(l.lstrip().startswith('?') for l in txt), \
        (rc, why, txt[:10])
    supp = [set() for _ in polys]
    for line in txt:
        if line.startswith('SUPP '):
            _, i, ex = line.split(None, 2)
            supp[perm[int(i)-1]].add(tuple(map(int, ex.split(','))))
    ss = [sorted(s, key=lambda e: (-sum(e), tuple(-x for x in e))) for s in supp]
    result = dict(system_sha256=cl.sha256_file(a.system), support=ss,
                  points=[dict(P=P,t0=t0,seconds=elapsed,peak_gb=peak)],
                  experiment=dict(polyorder=a.polyorder, monomial_order=order, seed=a.seed))
    json.dump(result, open(a.support, 'w'))
    print('SUPPORT', a.polyorder, order, 'P', P, 't0', t0, 'cols', sum(map(len, ss)),
          'per_cofactor', list(map(len, ss)), 'seconds', round(elapsed, 3),
          'peak_gb', round(peak, 3), 'sha256', cl.sha256_file(a.support), flush=True)


def convert(a):
    D = pickle.load(open(a.core, 'rb'))
    assert D['params'] == ['t','u','v']
    P, names = int(D['p']), D['names']
    jets = [n for n in names if n not in D['params']]
    names2 = jets + ['tt', 'T']
    C = nmod_mpoly_ctx.get(names, P, 'degrevlex')
    C2 = nmod_mpoly_ctx.get(names2, P, 'degrevlex')
    gens = dict(zip(names2, C2.gens()))
    pairs = [tuple(map(Fraction, s.split(','))) for s in (a.h,a.g,a.s)]
    line = {n: C2.constant(cl.mod_coef(b, P)) + cl.mod_coef(c, P)*gens['T']
            for n,(b,c) in zip(D['params'], pairs)}
    image = [line[n] if n in line else gens[n] for n in names]
    polys = []
    for d in D['polys']:
        f = C.from_dict(d).compose(*image, ctx=C2)
        polys.append({(int(m[-1]), tuple(map(int,m[:-1]))): Fraction(int(c))
                      for m,c in zip(f.monoms(),f.coeffs())})
    guard = line['t']*line['u']*line['v']*gens['tt']-1
    polys.append({(int(m[-1]),tuple(map(int,m[:-1]))): Fraction(int(c))
                  for m,c in zip(guard.monoms(),guard.coeffs())})
    # Explicitly verify all eliminated pivot factors are only parameter monomials.
    assert all(len(g)==1 for g in D['guards']), 'non-monomial pivot guard'
    src = dict(modulus=P, core_sha256=cl.sha256_file(a.core),
               line=[a.h,a.g,a.s], meta_description=str(D['meta']))
    cl.write_system(a.output, 't', jets+['tt'], polys,
                    ['core%d'%i for i in range(len(polys)-1)]+['guard'], src)
    print('CONVERT', len(polys), 'polynomials', jets, 'P', P,
          'terms',sum(map(len,polys)), 'sha256',cl.sha256_file(a.output), flush=True)


def degree(a):
    Z=np.load(a.series)
    P,t0,X=int(Z['P']),int(Z['t0']),Z['ser'].astype(np.int64)
    N,n=X.shape
    assert n < 32768
    M=nmod_poly([0]*N+[1],P)
    dd=[]
    for seed in (5,6):
        rng=random.Random(seed)
        w=np.array([rng.randrange(1,P) for _ in range(n)],dtype=np.int64)
        assert n==1 or len(set(map(int,w)))>1
        y=((X@(w>>16))%P*65536+(X@(w&65535))%P)%P
        f=nmod_poly(list(map(int,y)),P)
        num,den=cl.ratrec_poly(f,M,P,(N-a.margin)//2)
        certain=den.degree()>=0 and num.degree()+den.degree()+a.margin<=N
        print('PADE P',P,'N',N,'n',n,'seed',seed,'numerator',num.degree(),
              'denominator',den.degree(),'certain',certain,flush=True)
        assert certain, 'insufficient series length'
        dd.append(den*pow(int(den.coeffs()[-1]),-1,P))
    assert dd[0]==dd[1], 'independent projections disagree'
    den=dd[0]
    if a.tails:
        maxnum=-1
        for j in range(n):
            q=nmod_poly(list(map(int,X[:,j])),P).mul_low(den,N)
            assert q.degree()+a.margin<N, ('non-polynomial tail',j,q.degree(),N)
            maxnum=max(maxnum,q.degree())
        print('ALL_NUMERATOR_TAILS_OK',n,'maximum_degree',maxnum,flush=True)
    D=den.compose(nmod_poly([-t0%P,1],P))
    D=D*pow(int(D.coeffs()[-1]),-1,P)
    if a.save:
        with open(a.save,'w') as f:
            f.write('Last updated %s by X38 (Codex)\nP %d\n'%(stamp(),P))
            f.write(' '.join(map(str,map(int,D.coeffs())))+'\n')
    print('DENOMINATOR degree',D.degree(),'sha256',
          hashlib.sha256(str(list(map(int,D.coeffs()))).encode()).hexdigest(),flush=True)
    if a.factor:
        _,fs=D.factor()
        print('FACTORS',sorted((f.degree(),e) for f,e in fs),flush=True)
        print('ROOTS',sorted((-int(f[0])*pow(int(f[1]),-1,P)%P,e)
                             for f,e in fs if f.degree()==1),flush=True)


def prune(a):
    """Discover active canonical columns, checking the entire polynomial identity.

    Samples are evidence only; final support must be checked over the function field.
    An optional --other system is an off-line specialization with the same labels.
    """
    from flint import nmod_mat
    S, polys, st, pu, ent, one, n = cl.load_struct(a.system,a.structure)
    P=a.prime
    assert S.get('source',{}).get('modulus',P)==P
    if a.other:
        S2,polys=cl.load_system(a.other)
        assert S2['vars']==S['vars']
        assert [p['label'] for p in S2['polys']]==[p['label'] for p in S['polys']]
        assert S2.get('source',{}).get('modulus',P)==P
    rowpos={tuple(e):i for i,e in enumerate(st['pivot_monomials'])}
    active=set()
    rng=random.Random(272+a.seed)
    for trial in range(a.points):
        t=rng.randrange(1,P)
        fs=[cl.at_point_modp(f,t,P) for f in polys]
        M=[[0]*n for _ in range(n)]
        for c,(i,m) in enumerate(pu):
            for e,v in fs[i].items():
                mu=tuple(x+y for x,y in zip(m,e))
                if mu in rowpos:
                    M[rowpos[mu]][c]=v
        start=time.time()
        x=nmod_mat(M,P).solve(nmod_mat([[int(j==one)] for j in range(n)],P))
        x=[int(x[j,0]) for j in range(n)]
        del M
        residual={(0,)*len(S['vars']):-1}
        nz=[]
        for c,((i,m),v) in enumerate(zip(pu,x)):
            if not v:continue
            nz.append(c);active.add(c)
            for e,fc in fs[i].items():
                mu=tuple(x+y for x,y in zip(m,e))
                residual[mu]=(residual.get(mu,0)+v*fc)%P
        bad=sum(v%P!=0 for v in residual.values())
        print('PRUNE_SAMPLE',trial,'P',P,'t',t,'n',n,'nonzero',len(nz),
              'full_rows',len(residual),'bad_rows',bad,'solve_seconds',round(time.time()-start,2),flush=True)
        assert bad==0,'non-pivot coefficient equations fail'
    supp=[[] for _ in polys]
    for c in sorted(active):
        i,m=pu[c];supp[i].append(m)
    json.dump(dict(system_sha256=cl.sha256_file(a.system),support=supp,
                   pruning=dict(source=cl.sha256_file(a.structure),points=a.points,
                                prime=P,other=a.other)),open(a.support,'w'))
    print('PRUNED_SUPPORT',n,'to',len(active),'per_cofactor',list(map(len,supp)),flush=True)


def peel(a):
    """Delete columns forced to zero by homogeneous singleton coefficient rows.

    Exact over the parameter function field: each singleton has a nonzero polynomial
    coefficient. Full-row reconstruction is still required for the eventual certificate.
    """
    from collections import deque
    S,polys,st,pu,ent,one,n=cl.load_struct(a.system,a.structure)
    supp=[[] for _ in polys]
    for i,m in pu:supp[i].append(m)
    L=cl.Linear(polys,supp)
    rows=[set() for _ in L.rows]
    cols=[set() for _ in L.cols]
    for r,c,tp in L.entries:
        if tp:
            rows[r].add(c);cols[c].add(r)
    queue=deque(r for r,s in enumerate(rows) if r!=L.one and len(s)==1)
    zero=set();proof=[]
    while queue:
        r=queue.popleft()
        if len(rows[r])!=1:continue
        c=next(iter(rows[r]))
        if c in zero:continue
        zero.add(c);proof.append([r,c])
        for rr in cols[c]:
            rows[rr].discard(c)
            if rr!=L.one and len(rows[rr])==1:queue.append(rr)
    assert rows[L.one], 'support cannot produce 1 over the function field'
    ss=[[] for _ in polys]
    for c,(i,m) in enumerate(L.cols):
        if c not in zero:ss[i].append(m)
    json.dump(dict(system_sha256=cl.sha256_file(a.system),support=ss,
                  peeling=dict(source=cl.sha256_file(a.structure),zeros=len(zero),steps=proof)),
              open(a.support,'w'))
    print('PEELED',n,'to',n-len(zero),'zero_columns',len(zero),
          'per_cofactor',list(map(len,ss)),flush=True)


def verify(a):
    """Full coefficient identity in F_p[s,x], independent of the sparse recurrence.

    All coefficient rows are included; use --fault to exercise the checker.
    """
    S,polys,st,pu,ent,one,n=cl.load_struct(a.system,a.structure)
    Z=np.load(a.series)
    P,t0,X=int(Z['P']),int(Z['t0']),Z['ser'].astype(np.int64)
    assert S.get('source',{}).get('modulus',P)==P, 'system/series modulus mismatch'
    assert X.ndim==2 and X.shape[1]==n, 'series/pivot dimension mismatch'
    lines=open(a.denominator).read().splitlines()
    if lines[0].startswith('Last updated'):lines=lines[1:]
    assert lines[0]=='P %d'%P
    D=nmod_poly(list(map(int,lines[1].split())),P)
    assert D, 'zero denominator is not a certificate'
    ds=D.compose(nmod_poly([t0,1],P))
    N=X.shape[0]
    ns=[nmod_poly(list(map(int,X[:,j])),P).mul_low(ds,N) for j in range(n)]
    assert all(q.degree()+20<N for q in ns)
    if a.fault:ns[0]+=1
    byx=[]
    for f in polys:
        entries={}
        for (k,e),q in f.items():
            entries.setdefault(e,{})[k]=cl.mod_coef(q,P)
        byx.append({e:nmod_poly([c.get(k,0) for k in range(max(c)+1)],P).compose(
                    nmod_poly([t0,1],P)) for e,c in entries.items()})
    residual={(0,)*len(S['vars']):-ds}
    for j,(i,m) in enumerate(pu):
        if not ns[j]:continue
        for e,c in byx[i].items():
            mu=tuple(x+y for x,y in zip(m,e))
            z=ns[j]*c
            residual[mu]=residual[mu]+z if mu in residual else z
    bad=sum(bool(f) for f in residual.values())
    print('FULL_IDENTITY','FAIL' if bad else 'PASS','P',P,'rows',len(residual),
          'bad_rows',bad,'active_columns',sum(bool(q) for q in ns),'D_degree',D.degree(),
          'system_sha256',cl.sha256_file(a.system),
          'structure_sha256',cl.sha256_file(a.structure),
          'denominator_sha256',cl.sha256_file(a.denominator),flush=True)
    assert not bad,'full polynomial certificate identity fails'
    return P,t0,ns


def rebind(a):
    """Reuse the same pivots under a new line, never reselecting them."""
    st=json.load(open(a.structure))
    S,_=cl.load_system(a.system)
    st['rebound_from']=st['system_sha256']
    st['system_sha256']=cl.sha256_file(a.system)
    st['specialization']=S['source']
    json.dump(st,open(a.output,'w'))
    print('REBIND n',len(st['pivot_unknowns']),'system_sha256',st['system_sha256'],flush=True)


def gcd_degree(a):
    pol=[]
    for filename in a.files:
        lines=open(filename).read().splitlines()
        if lines[0].startswith('Last updated'):lines=lines[1:]
        p=int(lines[0].split()[1])
        if pol:assert p==P
        P=p
        pol.append(nmod_poly(list(map(int,lines[1].split())),P))
    G=pol[0]
    for f in pol[1:]:G=G.gcd(f)
    _,fs=G.factor()
    print('GCD P',P,'degrees',[f.degree() for f in pol],'gcd_degree',G.degree(),
          'factors',sorted((f.degree(),e) for f,e in fs),flush=True)
    print('ROOTS',sorted((-int(f[0])*pow(int(f[1]),-1,P)%P,e) for f,e in fs if f.degree()==1),flush=True)


def rank_support(a):
    """Full fixed-support fibre consistency, retaining all coefficient rows."""
    from flint import nmod_mat
    S,polys=cl.load_system(a.system)
    supp=json.load(open(a.support))['support']
    P=a.prime
    assert S.get('source',{}).get('modulus',P)==P
    L=cl.Linear(polys,supp)
    M=L.dense_modp(a.point,P)
    nc=len(L.cols)
    R,rk=nmod_mat([r+[int(k==L.one)] for k,r in enumerate(M)],P).rref()
    piv=[];row=0
    for c in range(nc+1):
        if row<rk and int(R[row,c]):piv.append(c);row+=1
    inconsistent=nc in piv
    print('SUPPORT_RANK P',P,'point',a.point,'shape',len(L.rows),nc,
          'rank_A',rk-int(inconsistent),'rank_aug',rk,'consistent',not inconsistent,
          'system_sha256',cl.sha256_file(a.system),
          'support_sha256',cl.sha256_file(a.support),flush=True)


def main():
    ap=argparse.ArgumentParser()
    sp=ap.add_subparsers(dest='mode',required=True)
    p=sp.add_parser('support');p.add_argument('system');p.add_argument('support')
    p.add_argument('--polyorder',default='nat');p.add_argument('--weighted',action='store_true')
    p.add_argument('--weights');p.add_argument('--seed',type=int,default=1)
    p.add_argument('--seconds',type=int,default=180);p.add_argument('--prime',type=int,default=2147483647)
    p=sp.add_parser('struct');p.add_argument('system');p.add_argument('support');p.add_argument('structure')
    p.add_argument('--order',default='degasc');p.add_argument('--prime',type=int,default=2147483647)
    p=sp.add_parser('series');p.add_argument('system');p.add_argument('structure');p.add_argument('prefix')
    p.add_argument('--N',type=int,required=True);p.add_argument('--prime',type=int,default=2147483647)
    p=sp.add_parser('degree');p.add_argument('series');p.add_argument('--save');p.add_argument('--tails',action='store_true')
    p.add_argument('--factor',action='store_true');p.add_argument('--margin',type=int,default=20)
    p=sp.add_parser('convert');p.add_argument('core');p.add_argument('output')
    for x in ('h','g','s'):p.add_argument(x)
    p=sp.add_parser('prune');p.add_argument('system');p.add_argument('structure');p.add_argument('support')
    p.add_argument('--other');p.add_argument('--points',type=int,default=2)
    p.add_argument('--seed',type=int,default=1);p.add_argument('--prime',type=int,default=2147483647)
    p=sp.add_parser('peel');p.add_argument('system');p.add_argument('structure');p.add_argument('support')
    p=sp.add_parser('verify');p.add_argument('system');p.add_argument('structure');p.add_argument('series')
    p.add_argument('denominator');p.add_argument('--fault',action='store_true')
    p=sp.add_parser('rebind');p.add_argument('structure');p.add_argument('system');p.add_argument('output')
    p=sp.add_parser('gcd');p.add_argument('files',nargs='+')
    p=sp.add_parser('rank');p.add_argument('system');p.add_argument('support')
    p.add_argument('--point',type=int,default=1234567);p.add_argument('--prime',type=int,default=2147483647)
    a=ap.parse_args()
    print('START',stamp(),a.mode,flush=True)
    if a.mode=='support':support(a)
    elif a.mode=='convert':convert(a)
    elif a.mode=='degree':degree(a)
    elif a.mode=='prune':prune(a)
    elif a.mode=='peel':peel(a)
    elif a.mode=='verify':verify(a)
    elif a.mode=='rebind':rebind(a)
    elif a.mode=='gcd':gcd_degree(a)
    elif a.mode=='rank':rank_support(a)
    else:
        S,_=cl.load_system(a.system)
        assert S.get('source',{}).get('modulus',a.prime)==a.prime
        cl.PRIMES=[a.prime]
        if a.mode=='struct':cl.struct(a.system,a.support,a.structure,a.order)
        else:cl.series(a.system,a.structure,a.prefix,0,1,a.N,2)

if __name__=='__main__':main()
