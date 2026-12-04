"""Real-aligned first horizontal Jordan strains at general elliptic magnetic axes."""
import argparse
from fractions import Fraction as Q
from math import comb
from pathlib import Path
import sys
from round_shear import HERE
sys.path.insert(0,str(HERE.parent/'X79'/'modes'))
from nonzero_jordan import Local,Poly,mon,setup,lower,action,poisson,gs_base

def make(n,prime,fixed=None):
    fixed=fixed or {}
    profnames=[('v' if m%2 else 's')+str((m-2)//2) for m in range(3,n+1)]
    names=[k for k in ['u','w','d','ell','tau']+profnames if k not in fixed]
    raw,roots=setup(names,prime)
    rr=dict(zip(names,roots))
    rr.update((k,raw(v)) for k,v in fixed.items())
    circle=rr['u']**2+rr['w']**2-1
    Local.modulus=circle if circle else None
    Local.units=[(names.index('d'),rr['d'])] if 'd' in names else []
    Local.cast_base=staticmethod(raw)
    cast=Local.cast;Poly.scalar=staticmethod(cast);Poly.degree=n
    u,w,d,ell,t=(cast(rr[k]) for k in ['u','w','d','ell','tau'])
    tilt=t*d
    A=ell*d
    # At i, both zero axis values are subtracted by Killing fields.
    # A_y(0)=w-i D_s W2, while Z_x(0)=w+i D_s W2.
    D2=u*(A-d)+2*w*tilt
    W=mon(A/2,2)+mon(tilt,1,1)+mon(d/2,0,2)
    fields=[mon(u,1)+mon(w,0,1),mon(-D2,0,1),mon(w,1)-mon(u,0,1),mon(D2,1)]
    ss=[cast(0)]*n;vv=ss.copy();ss[0]=-A-d
    out=[];z=cast(0)
    for m in range(3,n+1):
        Poly.degree=m
        j=m-2
        fields,cr,ci=lower(m,W,fields,u,w,-D2)
        def at(f,k):return f.get((j-k,k),z)
        hi=-at(ci,1)/((m-1)*j*d)
        hr=-at(ci,0)/(m-1)-m*tilt*hi
        ci+=mon((m-1)*(hr+m*tilt*hi),j)+mon((m-1)*j*d*hi,j-1,1)
        cr+=mon((m-1)*(m*tilt*hr-hi),j)+mon((m-1)*j*d*hr,j-1,1)
        assert not at(ci,0) and not at(ci,1)
        (vv if m%2 else ss)[j//2]=cast(rr[profnames[m-3]])
        top=poisson(-gs_base(W,ss,vv,j),m)
        re=cr+action(top,u,w)*2
        fx=-(u*at(re,0)-w*at(re,1)/j)/(4*m*(m-1))
        fy=-(w*at(re,0)+u*at(re,1)/j)/(4*m*(m-1))
        harm=Poly()
        for k in range(m+1):
            harm+=mon((fx if k%2==0 else fy)*((-1)**(k//2)*comb(m,k)),m-k,k)
        W+=top+harm
        re+=action(harm,u,w)*2
        assert not at(re,0) and not at(re,1)
        fields[2]+=mon(hr,m-1);fields[3]+=mon(hi,m-1)
        for kind,eq in [('imag',ci),('real',re)]:
            for (_,k),v in sorted(eq.items()):
                out.append((m,kind,k,v.f,v.e))
    return names,rr,circle,out,(W,fields,ss,vv)

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('n',type=int)
    ap.add_argument('--prime',type=int,default=0)
    ap.add_argument('--fixed',default='')
    ap.add_argument('--factor',type=int,default=4)
    a=ap.parse_args()
    fixed={k:Q(v) for k,v in (s.split('=') for s in a.fixed.split(',') if s)}
    names,rr,circle,rows,_=make(a.n,a.prime,fixed)
    print('names',names)
    for m,kind,j,f,shift in rows:
        print(m,kind,j,len(f),int(f.total_degree()),shift,flush=True)
        if m<=a.factor:print(f.factor(),flush=True)
    print('PASS')
