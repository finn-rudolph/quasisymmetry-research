# Last updated 2026-11-21 10:01 by X38 (Codex)
"""Gated h=3 campaign. All output belongs below swarm/X38/work/.

prepare builds/prunes a fixed section and calibrates its coordinate degrees.
block samples eight independent vertical lines, retaining verified numerators.
reduce streams interpolation validation, then assembles a globally certified D.
Large cofactor samples are regenerable scratch, never git evidence.
"""
import argparse
import hashlib
import json
from pathlib import Path
import pickle
import time
from types import SimpleNamespace as NS
import numpy as np
from flint import nmod_poly
import probe
import plane_samples as ps

def write(path,data):
    path=ps.owned(path)
    path.write_text('Last updated %s by X38 (Codex)\n'%probe.stamp()+json.dumps(data,sort_keys=True)+'\n')

def read(path):return json.loads(Path(path).read_text().split('\n',1)[1])

def one(core,st,out,tag,axis,fixed,N,nums=False):
    ps.sample(NS(core=str(core),structure=str(st),outdir=str(out),tag=tag,
                 axis=axis,fixed=fixed,N=N,numerators=nums))

def prepare(a):
    out=ps.owned(a.outdir);out.mkdir(parents=True,exist_ok=True)
    planpath=out/'plan.txt'
    if planpath.exists():
        plan=read(planpath)
        assert plan['core_sha']==probe.cl.sha256_file(a.core) and plan['order']==a.order
        print('PREPARED EXISTS',planpath,flush=True);return
    core=pickle.load(open(a.core,'rb'));P=int(core['p']);probe.cl.PRIMES=[P]
    original=out/'full.st';off=out/'off.json';support=out/'pruned.supp';st=out/'pruned.st'
    probe.cl.struct(a.system,a.support,str(original),a.order)
    probe.convert(NS(core=a.core,output=str(off),h='3,0',g='0,1',s='2,0'))
    probe.prune(NS(system=a.system,structure=str(original),support=str(support),
                   other=str(off),points=2,seed=1,prime=P))
    probe.cl.struct(a.system,str(support),str(st),a.order)
    stdata=json.load(open(st));used={i for i,m in stdata['pivot_unknowns']}
    gi=core['names'].index('u')
    amax=max([1]+[int(e[gi]) for i in used if i<len(core['polys']) for e in core['polys'][i]])
    del core
    one(a.core,st,out,'h2','g',2,3300)
    one(a.core,st,out,'h3','g',3,3300)
    one(a.core,st,out,'v101','s',101,2700,True)
    _,H=ps.load_den(out/'h2.D.txt');vmeta=read(out/'v101.meta.txt')
    dg,ds=H.degree(),vmeta['degree']
    assert dg<=1600 and ds<=1300,'coordinate degree resource gate exceeded'
    assert vmeta['seconds']['total']<=50,'per-line time gate exceeded'
    # Original core degrees are a conservative bound after h=3, even if terms cancel.
    L=dg+1;extra=max(10,amax);nodes=[];x=101
    while len(nodes)<L+extra:
        if x not in (0,6,P-12) and int(H(x)):nodes.append(x)
        x+=1
    assert nodes[0]==101
    plan=dict(P=P,core=a.core,core_sha=probe.cl.sha256_file(a.core),structure=str(st),
              structure_sha=probe.cl.sha256_file(st),order=a.order,directory=str(out),
              deg_g=dg,deg_s=ds,entry_deg_g_bound=amax,train=L,extra=extra,nodes=nodes,
              N=max(2300,100*((2*max(ds,vmeta['numerator_width']-1)+199)//100)),
              calibration_N=2700,horizontal_sha=probe.cl.sha256_file(out/'h2.D.txt'),
              estimated_sampling_cpu_hours=(L+extra)*vmeta['seconds']['total']/3600,
              sample_seconds=vmeta['seconds']['total'],sample_peak_KiB=vmeta['maxrss_kb'])
    write(planpath,plan)
    print('PLAN',json.dumps({k:v for k,v in plan.items() if k!='nodes'},sort_keys=True),flush=True)

def block(a):
    plan=read(a.plan);out=Path(plan['directory'])
    assert plan['core_sha']==probe.cl.sha256_file(plan['core'])
    assert plan['structure_sha']==probe.cl.sha256_file(plan['structure'])
    nodes=plan['nodes'][8*a.index:8*a.index+8]
    for x in nodes:
        N=plan.get('calibration_N',plan['N']) if x==101 else plan['N']
        one(plan['core'],plan['structure'],out,'v%d'%x,'s',x,N,True)
    print('BLOCK COMPLETE',a.index,nodes,flush=True)

def product(roots,P):
    lv=[nmod_poly([-x%P,1],P) for x in roots]
    while len(lv)>1:lv=[lv[i]*lv[i+1] if i+1<len(lv) else lv[i] for i in range(0,len(lv),2)]
    return lv[0]

def weights(train,check,P):
    Q=product(train,P);Qp=Q.derivative();den=[int(Qp(x)) for x in train]
    return [[int(Q(b))*pow((b-x)*v%P,-1,P)%P for x,v in zip(train,den)] for b in check]

def combine(acc,N,scales,P):
    # Reduce after each sample; accumulating many products first would overflow int64.
    for j,w in enumerate(scales):acc[j]=(acc[j]+N*w)%P

def reduce(a):
    t=time.time();plan=read(a.plan);P=plan['P'];out=Path(plan['directory'])
    assert plan['core_sha']==probe.cl.sha256_file(plan['core'])
    assert plan['structure_sha']==probe.cl.sha256_file(plan['structure'])
    assert plan['horizontal_sha']==probe.cl.sha256_file(out/'h2.D.txt')
    L=plan['train'];nodes=plan['nodes'];train=nodes[:L];check=nodes[L:]
    assert len(check)>=plan['entry_deg_g_bound'] and len(nodes)==len(set(nodes))
    metas=[read(out/('v%d.meta.txt'%x)) for x in nodes]
    assert len({(m['signature']['core'],m['signature']['structure']) for m in metas})==1
    assert all(m['signature']['core']==plan['core_sha'] and m['P']==P and m['full_line_identity'] for m in metas)
    st=json.load(open(plan['structure']));basis=dict(pivot_unknowns=st['pivot_unknowns'],pivot_monomials=st['pivot_monomials'])
    bsha=hashlib.sha256(json.dumps(basis,sort_keys=True).encode()).hexdigest()
    assert metas[0]['signature']['structure']==bsha
    nc=len(st['pivot_unknowns']);width=max(m['numerator_width'] for m in metas)
    center=metas[0]['numerator_center'];W=weights(train,check,P)
    acc=np.zeros((len(check),nc,width),dtype=np.int64)
    _,H=ps.load_den(out/'h2.D.txt')
    assert plan['deg_g']==H.degree() and L==H.degree()+1
    core=pickle.load(open(plan['core'],'rb'));assert P==int(core['p'])
    used={i for i,m in st['pivot_unknowns']};gi=core['names'].index('u')
    amax=max([1]+[int(e[gi]) for i in used if i<len(core['polys']) for e in core['polys'][i]])
    assert amax==plan['entry_deg_g_bound']
    del core
    for i,(x,m) in enumerate(zip(nodes,metas)):
        assert m['fixed']==x and m['axis']=='s'
        nf=out/m['numerator_file'];df=out/m['D_file']
        assert probe.cl.sha256_file(nf)==m['numerator_sha256'] and probe.cl.sha256_file(df)==m['D_sha256']
        _,D=ps.load_den(df);assert int(D(2)) and int(H(x))
        scale=int(H(x))*pow(int(D(2)),-1,P)%P
        z=np.load(nf);assert int(z['P'])==P
        N=z['N'].astype(np.int64);assert N.shape[0]==nc
        if int(z['t0'])!=center:
            shift=nmod_poly([(center-int(z['t0']))%P,1],P)
            N=np.array([[int(q) for q in nmod_poly(row.tolist(),P).compose(shift).coeffs()]+[0]*(width-nmod_poly(row.tolist(),P).degree()-1) for row in N],dtype=np.int64)
        elif N.shape[1]<width:N=np.pad(N,((0,0),(0,width-N.shape[1])))
        N=N*scale%P
        if i<L:combine(acc,N,[W[j][i] for j in range(len(check))],P)
        else:assert np.array_equal(acc[i-L],N),'global numerator interpolation validation failed'
        if i%100==0:print('STREAM',i,'/',len(nodes),'seconds',time.time()-t,flush=True)
    # Assembly checks D at ALL validation nodes and independently at s=3;
    # its final monic normalization scales the implicit N by the same nonzero scalar.
    ps.assemble(NS(horizontal=str(out/'h2.D.txt'),directory=str(out),output=str(out/'D.npz'),
                   anchor=2,check_horizontal=[str(out/'h3.D.txt'),'3']))
    manifest=dict(status='GLOBAL_POLYNOMIAL_IDENTITY_PASS',P=P,plane='h=3',
        core_sha=plan['core_sha'],basis_sha=bsha,D_sha=probe.cl.sha256_file(out/'D.npz'),
        degree_bound_residual=L-1+plan['entry_deg_g_bound'],distinct_full_line_checks=len(nodes),
        train=L,extra=len(check),numerators=nc,width=width,common_center=center,
        sample_hashes=[m['numerator_sha256'] for m in metas],seconds=time.time()-t)
    write(out/'global_identity.txt',manifest)
    print('GLOBAL POLYNOMIAL IDENTITY PASS',json.dumps({k:v for k,v in manifest.items() if k!='sample_hashes'}),flush=True)

def main():
    p=argparse.ArgumentParser();s=p.add_subparsers(dest='cmd',required=True)
    q=s.add_parser('prepare')
    for n in ('core','system','support','outdir'):q.add_argument(n)
    q.add_argument('--order',required=True)
    q=s.add_parser('block');q.add_argument('plan');q.add_argument('index',type=int)
    q=s.add_parser('reduce');q.add_argument('plan')
    a=p.parse_args();{'prepare':prepare,'block':block,'reduce':reduce}[a.cmd](a)
if __name__=='__main__':main()
