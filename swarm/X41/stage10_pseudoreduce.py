# Last updated 2026-11-22 22:18 by X41 (Codex), structural assistant
"""Exact parameter-guarded pseudo-reductions for finite stage10 background covers."""
import gzip,json,time,subprocess,resource,itertools
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
H=Path(__file__).resolve().parent;start=time.time()
d=json.loads(gzip.decompress((H/'runs/stage10_background_probe.json.gz').read_bytes()))
c=fmpq_mpoly_ctx.get(d['names'],ordering=Ordering.lex);A,B,r,z=c.gens();two=fmpq_mpoly_ctx.get(['A','B'],ordering=Ordering.lex)
E=parse(d['polynomials']['E'],c,d['names']);out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip(),'names':d['names'],'reductions':[]}
def coef(f,i,k):
    dd={}
    for m,co in f.to_dict().items():
        if m[i]!=k:continue
        mm=list(m);mm[i]=0;dd[tuple(mm)]=co
    return c.from_dict(dd)
def at(f):
    dd={}
    for m,co in f.to_dict().items():dd[m[:2]]=dd.get(m[:2],0)+co*6**m[2]
    return two.from_dict(dd)
def bound(f,g):
    nf,ng=f.degrees()[1],g.degrees()[1];N=nf+ng;neg=-100000
    def degs(q):return [max((m[0] for m in q.to_dict() if m[1]==k),default=neg) for k in range(q.degrees()[1],-1,-1)]
    ff,gg=degs(f),degs(g);M=[]
    for j in range(ng):M.append([neg]*j+ff+[neg]*(N-j-len(ff)))
    for j in range(nf):M.append([neg]*j+gg+[neg]*(N-j-len(gg)))
    dp={0:0}
    for row in M:
        nd={}
        for mask,v in dp.items():
            for j,t in enumerate(row):
                if mask>>j&1 or t==neg:continue
                mm=mask|1<<j;nd[mm]=max(nd.get(mm,neg),v+t)
        dp=nd
    return dp[(1<<N)-1],M
for label in ['R','S']:
    source=parse(d['polynomials'][label],c,d['names'])
    for i,variable in [(1,B),(0,A)]:
        degree=E.degrees()[i];lc=coef(E,i,degree);f=source;power=0;quot=c.constant(0)
        while f and f.degrees()[i]>=degree:
            k=f.degrees()[i]-degree;lead=coef(f,i,f.degrees()[i]);quot=lc*quot+lead*variable**k;f=lc*f-lead*variable**k*E;power+=1
            assert lc**power*source==quot*E+f
            if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss>200000:raise RuntimeError('Light RSS boundary')
        maximum,matrix=bound(E,f);res=at(E).resultant(at(f),'B');actual=res.degrees()[0]
        out['reductions'].append({'source':label,'variable':str(variable),'leading':str(lc),'power':power,'quotient':str(quot),'remainder':str(f),
                                  'generic_A_bound':int(maximum),'degree_matrix':matrix,'special_resultant':str(res),'special_degree':int(actual)})
        print(label,'reduce',variable,'LC degrees',lc.degrees(),'steps',power,'remainder terms',len(f),'degrees',f.degrees(),
              'A bound',maximum,'special degree',actual,'seconds',round(time.time()-start,3),'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
        raw=gzip.compress(json.dumps(out,separators=(',',':'),default=int).encode(),mtime=0);assert len(raw)<1900000
        (H/'runs/stage10_pseudoreduce.json.gz').write_bytes(raw)
print('DONE',round(time.time()-start,3),flush=True)
