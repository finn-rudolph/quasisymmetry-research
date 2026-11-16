"""Find constant directional pivots one equation at a time, exactly over Q.

No guard is added: polynomial shears plus solving a constant-coefficient
linear equation preserve the full zero set. Other equations may have
arbitrary degree in the eliminated variable. Run via swarm/sw run X34.
"""
import argparse,json,sys,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,fmpq_mpoly,fmpq_mat,fmpq
sys.path.insert(0,'swarm/X34')
from x33_certify import primitive_scale


def candidates(f,active,names):
    table={}
    derivatives={j:f.derivative(j) for j in active}
    for col,j in enumerate(active):
        for mon,c in derivatives[j].to_dict().items():
            if any(mon):table.setdefault(mon,[fmpq(0)]*len(active))[col]=c
    mat=fmpq_mat(list(table.values()) or [[0]*len(active)])
    rr,rank=mat.rref();piv=[]
    for i in range(rank):piv.append(next(j for j in range(len(active)) if rr[i,j]))
    found=[]
    for kk in range(len(active)):
        if kk in piv:continue
        k=active[kk];v=[fmpq(0)]*len(names);v[k]=1
        for i,j in enumerate(piv):v[active[j]]=-rr[i,kk]
        c=sum((v[j]*derivatives[j] for j in active),f.context().constant(0))
        if not c:continue
        assert c.total_degree()==0
        cc=c.to_dict()[(0,)*len(names)]
        complexity=sum(abs(int(q.numerator)).bit_length()+int(q.denominator).bit_length() for q in v if q)
        found.append((complexity,k,v,cc))
    return sorted(found,key=lambda q:(q[0],q[1]))


def main():
    ap=argparse.ArgumentParser();ap.add_argument('model');ap.add_argument('--tag',required=True)
    ap.add_argument('--max-steps',type=int,default=8);ap.add_argument('--term-cap',type=int,default=100000)
    ap.add_argument('--degree-cap',type=int,default=9);a=ap.parse_args();start=time.time()
    assert a.tag.replace('_','').isalnum()
    d=json.loads(Path(a.model).read_text());assert not d['prime']
    names=d['variables'];C=fmpq_mpoly_ctx.get(names,ordering='degrevlex');g=C.gens()
    fs=[fmpq_mpoly(s,C) for s in d['equations']];steps=[];stop='no constant directional pivot'
    for iteration in range(a.max_steps):
        active=[j for j in range(len(names)) if any(f.degrees()[j]>0 for f in fs)]
        if not active:stop='no active variable';break
        chosen=None
        for i in sorted(range(len(fs)),key=lambda i:(fs[i].total_degree(),len(fs[i]),i)):
            cs=candidates(fs[i],active,names)
            if cs:
                complexity,k,v,c=cs[0];chosen=(i,k,v,c);break
        if chosen is None:break
        pivot,k,v,c=chosen
        sub=[z+v[j]*g[k] if j!=k else g[k] for j,z in enumerate(g)]
        new=[f.compose(*sub) for f in fs];assert new[pivot].derivative(k)==C.constant(c)
        rhs=-(new[pivot]-c*g[k])/c;assert rhs.degrees()[k]<=0
        sub2=list(g);sub2[k]=rhs;out=[];count=0;maxdegree=0;exceeded=False
        for i,f in enumerate(new):
            h=f.compose(*sub2)
            if i==pivot:assert not h;continue
            assert h.degrees()[k]<=0
            if h:
                count+=len(h);maxdegree=max(maxdegree,int(h.total_degree()))
                if count>a.term_cap or maxdegree>a.degree_cap:
                    exceeded=True;break
                out.append(h*primitive_scale(h))
        if exceeded:
            stop=f'candidate declined before mutation: terms>{a.term_cap} or degree>{a.degree_cap}'
            print('BOUND',stop,flush=True);break
        rec=dict(direction=[str(z) for z in v],coordinate=k,pivot=pivot,
                 coefficient=str(c),rhs=str(rhs),direction_scope='pivot',
                 pivot_input_degree=int(fs[pivot].total_degree()),
                 output_terms=count,output_max_degree=maxdegree)
        fs=out;steps.append(rec)
        print('PIVOT',iteration,'equation',pivot,'coordinate',names[k],
              'remaining_variables',len(active)-1,'equations',len(fs),
              'terms',count,'degree',maxdegree,flush=True)
    else:stop='max steps'
    active=sorted({j for f in fs for j,e in enumerate(f.degrees()) if e})
    fs.sort(key=lambda f:(f.total_degree(),len(f),str(f)))
    out=dict(d);out.update(variables=[names[j] for j in active],equations=list(map(str,fs)),
        affine_source=a.model,affine_source_variables=names,affine_steps=steps,
        affine_method='pivot-specific constant directional derivative',affine_stop=stop)
    path=Path('swarm/X34/runs')/(a.tag+'.json');payload=json.dumps(out,indent=2)+'\n'
    assert len(payload.encode())<1900000,'Output needs chunking; no oversized artifact written'
    path.write_text(payload)
    print('EXPORTED',path,'vars',len(active),'eqs',len(fs),'steps',len(steps),
          'seconds',time.time()-start,flush=True)
if __name__=='__main__':main()
