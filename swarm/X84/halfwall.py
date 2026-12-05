"""Third-order nonradial obstructions on the intermediate half-wall with both rates free.
Use U=(1+r)/16, V=(1+h)/16, F0=(1-rh)/16. The ordinary L is 1 after
differentiation. T=tau*A^2 with tau=(4-o)/F0 at residue. The two W normals
are eliminated coefficient by coefficient; all coefficients are rational functions.
"""
from critical_jets import Rat
from affine_vanish import Free
from flint import fmpq, fmpq_mpoly_ctx
from math import comb

def run(engine,model,extra=False):
    ch=Free(engine,3,pure=(model=='pure'));r=ch.r
    fs={k:ch.row(k) for k in ('W30','W31','H30','H31','H32','H33','H41','H42','H43','H44')}
    for k in ('W30','W31','H41','H42','H43','H44'):fs['D'+k]=ch.E(fs[k])
    if extra:
        for k in ('H30','DW30','DW31'):fs['D'+k]=ch.E(fs[k])
        fs['DDH30']=ch.E(fs['DH30'])
    prof=[k for k in ch.profile if k not in ['omF','lFG']]
    names=['c','ic','d','id','r','h','tau','omF']+prof
    K=fmpq_mpoly_ctx.get(tuple(names));g=dict(zip(names,K.gens()))
    one=K.constant(1);zero=K.constant(0);O=Rat(one,one);Z=Rat(zero,one)
    proj=dict(g);proj.update({'L':one,'U':(one+g['r'])/16,'V':(one+g['h'])/16,'lFG':-g['omF']*g['omG']/2})
    F0=(1-g['r']*g['h'])/16
    if model=='four':
        proj['omF']=4*one;proj['lFG']=-2*g['omG']
    tau=Rat(4-g['omF'],F0) if model=='full' else (Z if model=='pure' else Rat(g['tau'],one))
    sub=[proj.get(v,zero) for v in r.names]
    def convert(p):
        z=p.compose(*sub,ctx=K)
        if not z:return Z
        shift=[int(z.degrees()[names.index(v)]) for v in ('ic','id')]
        den=g['c']**shift[0]*g['d']**shift[1]
        co={}
        for ex,v in z.terms():
            ee=list(ex)
            for k,num in zip(('c','d'),shift):
                i,k0=names.index(k),names.index('i'+k)
                ee[i]+=num-ee[k0];ee[k0]=0
            ee=tuple(ee);co[ee]=co.get(ee,fmpq(0))+v
        return Rat(K.from_dict(co),den)
    idx=[r.names.index(k) for k in ('n','z','A','T')]
    cs={}
    for k,val in fs.items():
        sets={}
        for ex,v in val.terms():
            ee=list(ex);i,j,a,t=tuple(ee[i] for i in idx)
            if i+j+a+2*t>3:continue
            for ii in idx:ee[ii]=0
            sets.setdefault((i,j,a,t),{})[tuple(ee)]=v
        tab={}
        for (i,j,a,t),pol in sets.items():
            term=convert(r.K.from_dict(pol))
            if t:term=term*(tau**t)
            # At fixed U,V on the W graph the exact F is F0+n. Substituting
            # T=(4-o)A^2/(F0+n) also supplies the n*A^2 term of its Taylor series.
            lim=3-i-j-a-2*t if t and model=='full' else 0
            for b0 in range(lim+1):
                key=(i+b0,j,a+2*t)
                corr=term if not b0 else term*Rat(one*((-1)**b0)*comb(t+b0-1,b0),F0**b0)
                tab[key]=tab.get(key,Z)+corr
        cs[k]=tab
    n,z=(1,0,0),(0,1,0)
    get=lambda k,mon:cs[k].get(mon,Z)
    w,b='W30','W31';det=get(w,n)*get(b,z)-get(w,z)*get(b,n)
    def reduce(x):
        dn=(get(w,z)*x[b]-get(b,z)*x[w])/det;dz=(get(b,n)*x[w]-get(w,n)*x[b])/det
        return dn,dz,{k:v+get(k,n)*dn+get(k,z)*dz for k,v in x.items()}
    n1,z1,v1=reduce({k:get(k,(0,0,1)) for k in fs})
    assert all(not v.n for v in v1.values())
    def deg(k,h):
        v=Z
        for (i,j,a),p in cs[k].items():
            if i+j+a==h:v=v+p*n1**i*z1**j
        return v
    n2,z2,v2=reduce({k:deg(k,2) for k in fs})
    print('H2 numerator terms',len(v2['H30'].n),'denominator terms',len(v2['H30'].d),flush=True)
    assert all(not v.n for k,v in v2.items() if k!='H30')
    v3={}
    for k in fs:
        if k=='H30':continue
        v=deg(k,3)
        for (i,j,a),p in cs[k].items():
            if i+j+a!=2:continue
            if i:v=v+Rat(i*p.n,p.d)*n1**(i-1)*z1**j*n2
            if j:v=v+Rat(j*p.n,p.d)*n1**i*z1**(j-1)*z2
        v3[k]=v
    _,_,v3=reduce(v3)
    for k,v in v3.items():
        if v.n:
            symbols=[n for n,i in zip(names,v.n.degrees()) if i]
            print(k,'terms',len(v.n),'vars',symbols,flush=True)
    print('complete',flush=True)
    return K,v2['H30'],v3
if __name__=='__main__':
    import sys
    run(sys.argv[1],sys.argv[2])
