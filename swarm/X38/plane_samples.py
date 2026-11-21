# Last updated 2026-11-21 10:04 by X38 (Codex)
"""Restartable denominator-curve sampler for the plane h0=3 (X38, mod p).

Run via swarm/sw run X38. Sample writes D plus a completion manifest only after
two independent Pade projections, every numerator tail, and the FULL polynomial
identity on the sampled line pass. Transients live in swarm/X38/work/.

sample CORE STRUCT OUTDIR TAG --axis g|s --fixed VALUE --N LENGTH
assemble HORIZONTAL_D SAMPLE_DIR OUT.npz [--check-horizontal DFILE FIXED_S]

Assembly is interpolation evidence, NOT a complete bivariate certificate or a
plane decision. It retains ten spare lines and can check a second horizontal
restriction. A separate common-zero closure is still necessary. See cluster/README.md.
"""
import argparse
import datetime
import hashlib
import json
import os
from pathlib import Path
import pickle
import resource
import shutil
import time
from types import SimpleNamespace as NS

import numpy as np
from flint import nmod_mat, nmod_poly
import probe


def load_den(path):
    ls=Path(path).read_text().splitlines()
    if ls[0].startswith('Last updated'):ls=ls[1:]
    p=int(ls[0].split()[1])
    return p,nmod_poly(list(map(int,ls[1].split())),p)


def owned(path):
    p=Path(path).resolve()
    assert p.is_relative_to(Path('swarm/X38').resolve()), 'output outside X38'
    return p


def sample(a):
    start=time.time()
    ru=resource.getrusage(resource.RUSAGE_SELF);cpu_start=ru.ru_utime+ru.ru_stime
    out=owned(a.outdir);out.mkdir(parents=True,exist_ok=True)
    assert all(c.isalnum() or c in '_-.' for c in a.tag)
    st=json.load(open(a.structure))
    basis=dict(pivot_unknowns=st['pivot_unknowns'],pivot_monomials=st['pivot_monomials'])
    basis_sha=hashlib.sha256(json.dumps(basis,sort_keys=True).encode()).hexdigest()
    signature=dict(core=probe.cl.sha256_file(a.core),structure=basis_sha,
                   axis=a.axis,fixed=a.fixed,N=a.N)
    keep=getattr(a,'numerators',False)
    if keep:signature['numerators']=True
    key=hashlib.sha256(json.dumps(signature,sort_keys=True).encode()).hexdigest()
    df=out/(a.tag+'.D.txt');mf=out/(a.tag+'.meta.txt')
    if mf.exists() and df.exists():
        old=json.loads(mf.read_text().split('\n',1)[1])
        assert old['key']==key and old['D_sha256']==probe.cl.sha256_file(df)
        if keep:assert old['numerator_sha256']==probe.cl.sha256_file(out/old['numerator_file'])
        print('EXISTS VERIFIED',a.tag,key,flush=True);return
    tmp=owned('swarm/X38/work/sample_'+a.tag+'_'+key[:12]);tmp.mkdir(parents=True,exist_ok=True)
    P=int(pickle.load(open(a.core,'rb'))['p'])
    h='3,0';g='0,1' if a.axis=='g' else '%d,0'%a.fixed
    s='%d,0'%a.fixed if a.axis=='g' else '0,1'
    sysf=str(tmp/'system.json');stf=str(tmp/'structure.json');prefix=str(tmp/'series')
    probe.convert(NS(core=a.core,output=sysf,h=h,g=g,s=s))
    probe.rebind(NS(structure=a.structure,system=sysf,output=stf))
    conversion=time.time()-start
    probe.cl.PRIMES=[P]
    t=time.time();probe.cl.series(sysf,stf,prefix,0,1,a.N,2);series_time=time.time()-t
    ser=prefix+'_%d.npz'%P
    tempd=str(tmp/'D.txt')
    t=time.time();probe.degree(NS(series=ser,margin=20,tails=True,factor=False,save=tempd))
    _,t0,ns=probe.verify(NS(system=sysf,structure=stf,series=ser,denominator=tempd,fault=False))
    checking=time.time()-t
    _,D=load_den(tempd)
    os.replace(tempd,df)
    meta=dict(key=key,signature=signature,P=P,axis=a.axis,fixed=a.fixed,
              structure_file_sha256=probe.cl.sha256_file(a.structure),
              degree=D.degree(),D_file=df.name,D_sha256=probe.cl.sha256_file(df),
              seconds=dict(convert=conversion,series=series_time,checking=checking,total=time.time()-start),
              maxrss_kb=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
              full_line_identity=True)
    if keep:
        nf=out/(a.tag+'.N.npz');width=max(q.degree() for q in ns)+1
        nums=np.array([[int(q[i]) for i in range(width)] for q in ns],dtype=np.uint32)
        np.savez_compressed(nf,P=P,t0=t0,N=nums)
        meta.update(numerator_file=nf.name,numerator_sha256=probe.cl.sha256_file(nf),
                    numerator_width=width,numerator_count=len(ns),numerator_center=t0)
    meta['seconds']['total']=time.time()-start
    ru=resource.getrusage(resource.RUSAGE_SELF)
    meta['seconds']['cpu']=ru.ru_utime+ru.ru_stime-cpu_start
    meta['maxrss_kb']=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    mt=mf.with_suffix('.tmp')
    mt.write_text('Last updated %s by X38 (Codex)\n'%probe.stamp()+json.dumps(meta,sort_keys=True)+'\n')
    os.replace(mt,mf)
    shutil.rmtree(tmp)
    print('SAMPLE COMPLETE',json.dumps(meta,sort_keys=True),flush=True)


def assemble(a):
    P,H=load_den(a.horizontal)
    records=[]
    for f in Path(a.directory).glob('*.meta.txt'):
        m=json.loads(f.read_text().split('\n',1)[1])
        if m['axis']!='s':continue
        assert m['P']==P and m['full_line_identity']
        df=f.parent/m['D_file']
        assert probe.cl.sha256_file(df)==m['D_sha256']
        p,D=load_den(df);assert p==P
        records.append((m['fixed']%P,D,m))
    assert len(records)>=H.degree()+11, 'need at least ten spare vertical lines'
    assert len({x for x,d,m in records})==len(records)
    assert len({(m['signature']['core'],m['signature']['structure']) for x,d,m in records})==1
    assert len({d.degree() for x,d,m in records})==1, 'vertical degree drops: regenerate those lines'
    L=len(records);K=max(d.degree() for x,d,m in records)+1
    Y=[]
    for x,D,m in records:
        dv=int(D(a.anchor%P));hv=int(H(x))
        assert dv and hv, 'normalization point singular: replace this vertical line'
        scale=hv*pow(dv,-1,P)%P
        Y.append([int(c)*scale%P for c in D.coeffs()]+[0]*(K-D.degree()-1))
    V=nmod_mat([[pow(x,j,P) for j in range(L)] for x,d,m in records],P)
    C=V.solve(nmod_mat(Y,P))
    Dco=np.array(C.tolist(),dtype=np.int64)
    assert not Dco[H.degree()+1:].any(), 'spare-line interpolation coefficients nonzero'
    Dco=Dco[:H.degree()+1]
    if a.check_horizontal:
        file,b=a.check_horizontal;p,F=load_den(file);assert p==P
        b=int(b)%P
        vals=[sum(int(Dco[i,j])*pow(b,j,P) for j in range(K))%P for i in range(Dco.shape[0])]
        G=nmod_poly(vals,P)
        assert G and F
        assert G*pow(int(G.coeffs()[-1]),-1,P)==F*pow(int(F.coeffs()[-1]),-1,P), \
            'independent horizontal restriction disagrees'
    nz=np.argwhere(Dco)
    top=max(map(tuple,nz.tolist()));Dco=Dco*pow(int(Dco[top]),-1,P)%P
    out=owned(a.output);out.parent.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(out,P=P,D=Dco.astype(np.uint32),spare=L-H.degree()-1)
    print('ASSEMBLED INTERPOLATION CLAIM P',P,'bidegree',Dco.shape[0]-1,Dco.shape[1]-1,
          'total_degree',max(int(i+j) for i,j in nz),'terms',len(nz),
          'spare',L-H.degree()-1,'independent_horizontal',bool(a.check_horizontal),
          'sha256',probe.cl.sha256_file(out),flush=True)


def main():
    p=argparse.ArgumentParser();sub=p.add_subparsers(dest='cmd',required=True)
    q=sub.add_parser('sample')
    for n in ('core','structure','outdir','tag'):q.add_argument(n)
    q.add_argument('--axis',choices=['g','s'],required=True);q.add_argument('--fixed',type=int,required=True)
    q.add_argument('--N',type=int,required=True)
    q.add_argument('--numerators',action='store_true')
    q=sub.add_parser('assemble');q.add_argument('horizontal');q.add_argument('directory');q.add_argument('output')
    q.add_argument('--anchor',type=int,default=2);q.add_argument('--check-horizontal',nargs=2)
    a=p.parse_args();sample(a) if a.cmd=='sample' else assemble(a)

if __name__=='__main__':main()
