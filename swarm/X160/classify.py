"""Classify all seeds at R=0 with comparable or signed components."""
from ends import *
from qslib import singular as sg

def gb(c,fs,targets,verbose=True):
    vs=[name for i,name in enumerate(c.names)
        if any(f.degrees()[i]>0 for f in list(fs)+list(targets))]
    cmd=sg.ring(0,vs,order='dp')+'\n'
    cmd+='ideal II='+',\n'.join(str(p) for p in fs if p)+';\noption(redSB); ideal GG=std(II);\n'
    cmd+=sg.emit('size','size(GG)')+sg.emit('basis','GG')
    for i,p in enumerate(targets):
        for j in [1,2,3,4,6,8,10,12]:
            cmd+=sg.emit('r%d_%d'%(i,j),'reduce(('+str(p)+')^'+str(j)+',GG)')
    out=sg.run(cmd,timeout=45,max_rss_gb=1.5)
    if not out.ok:
        print(out.summary(),out.output[-480:])
        raise SystemExit(3)
    print('Groebner size',out.value('size'),'variables',vs)
    ok=True
    if verbose and len(out.value("basis")) < 200:print(out.value("basis"))
    for i,p in enumerate(targets):
        po=next((j for j in [1,2,3,4,6,8,10,12] if out.value('r%d_%d'%(i,j))=='0'),None)
        print('vanishing power',po,'for',p)
        if po is None:ok=False
    return ok

def verify(c,g):
    ok=True
    A,H,F,T,d,v,y,w=c.get('A H F T l1 l2 y1 y2')
    for kap in (0,1):
        for mode in ('AFT','HA'):
            r=8 if mode=='AFT' else 9
            print('mu,nu,alpha=',(1,0,1),'kappa',kap,'mode',mode,'order',r)
            res,slots=series(c,g,1,0,1,r,mode=mode,kappa=kap)
            g2=2*w+2*d*slots['Q0'][1]+v-kap*c.one/4
            targets=[v-kap*c.one/2,g2 if kap else d*g2]
            if not kap and mode=="HA":targets=[v*(v+H**2/128),v*(d-H/8),v*A,d*g2]
            if 'F' in mode:targets+=[F,T]
            ok=gb(c,list(res.values()),targets) and ok
        print('mu,nu,alpha=',(1,1,1),'kappa',kap)
        res,slots=series(c,g,1,1,1,6,mode='HA',kappa=kap)
        targets=[2*y+d if kap else d*(2*y+d)]
        ok=gb(c,list(res.values()),targets) and ok
        print('mu,nu,alpha=',(1,2,2),'kappa',kap)
        res,slots=series(c,g,1,2,2,6,mode='HA',kappa=kap)
        ok=gb(c,list(res.values()),[c.one] if kap else [A,d,y]) and ok
    return ok

def run():
    a,rows=get_rows()
    c=Chart()
    g=leading(c,c.faces(a,rows,loss=99),False)
    assert verify(c,g)
    print('passed')

if __name__=='__main__':
    try:run()
    except Exception:
        import traceback;traceback.print_exc()
        sys.exit(3)
