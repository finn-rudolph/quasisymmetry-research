"""Classify all seeds at R=0 with comparable or signed components."""
import sys
from ends import series
from faces import get_rows, Chart
from scale import leading
from qslib import singular as sg
from flint import fmpq_mpoly

def certificates(c,fs,targets,powers):
    """Find polynomial representations in Singular, multiply back in FLINT."""
    assert len(powers)==len(targets)
    fs=[f for f in fs if f]
    vs=[name for i,name in enumerate(c.names)
        if any(f.degrees()[i]>0 for f in list(fs)+list(targets))]
    cmd=sg.ring(0,vs,order='dp')+'\n'
    cmd+='ideal II='+',\n'.join(str(p) for p in fs)+';\n'
    cmd+='ideal TT='+',\n'.join(str(p**r) for p,r in zip(targets,powers))+';\n'
    cmd+='matrix UU=lift(II,TT);\n'
    for i in range(len(targets)):
        for j in range(len(fs)):
            cmd+=sg.emit('u%d_%d'%(i,j),'UU[%d,%d]'%(j+1,i+1))
    out=sg.run(cmd,timeout=45,max_rss_gb=1.5)
    if not out.ok:
        print(out.summary(),out.output[-480:])
        raise SystemExit(3)
    print('equations',len(fs),'variables',vs)
    for i,(p,r) in enumerate(zip(targets,powers)):
        coeffs=[fmpq_mpoly(out.value('u%d_%d'%(i,j)),c.R) for j in range(len(fs))]
        assert sum((x*y for x,y in zip(coeffs,fs)),c.z)==p**r
        print('verified identity for power',r,'of',p,'multiplier terms',sum(map(len,coeffs)))

def verify(c,g):
    A,H,F,T,d,v,y,w=c.get('A H F T l1 l2 y1 y2')
    for kap in (0,1):
        for mode in ('AFT','HA'):
            r=8 if mode=='AFT' else 9
            print('mu,nu,alpha=',(1,0,1),'kappa',kap,'mode',mode,'order',r)
            res,slots=series(c,g,1,0,1,r,mode=mode,kappa=kap)
            h=H if mode=='HA' else c.z
            assert slots['Q0'][1]==h/8-d/2
            assert res['M2']==12*(A-10*h*d-96*w+40*d**2-32*v)
            g2=2*w+2*d*slots['Q0'][1]+v-kap*c.one/4
            targets=[v-kap*c.one/2,g2 if kap else d*g2]
            if not kap and mode=="HA":targets=[v*(v+H**2/128),v*(d-H/8),v*A,d*g2]
            if 'F' in mode:targets+=[F,T]
            exps={(0,'AFT'):[6,3,3,2],(0,'HA'):[2,3,2,3],
                  (1,'AFT'):[2,2,2,2],(1,'HA'):[1,1]}
            certificates(c,list(res.values()),targets,exps[kap,mode])
        print('mu,nu,alpha=',(1,1,1),'kappa',kap)
        res,slots=series(c,g,1,1,1,6,mode='HA',kappa=kap)
        assert res['M1']==12*(A-96*y-40*d)
        targets=[2*y+d if kap else d*(2*y+d)]
        certificates(c,list(res.values()),targets,[1 if kap else 2])
        print('mu,nu,alpha=',(1,2,2),'kappa',kap)
        res,slots=series(c,g,1,2,2,6,mode='HA',kappa=kap)
        certificates(c,list(res.values()),[c.one] if kap else [A,d,y],[1] if kap else [4,4,4])

def run():
    a,rows=get_rows()
    c=Chart()
    g=leading(c,c.faces(a,rows))
    verify(c,g)
    print('passed')

if __name__=='__main__':
    try:run()
    except Exception:
        import traceback;traceback.print_exc()
        sys.exit(3)
