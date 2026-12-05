"""Transverse equations about an affine pair for arbitrary frozen L=e/t.

Retain actual F=L(U+V)-16UV+n and subtract its derivative to form D n.
"""
from functools import lru_cache
from collections import defaultdict
from itertools import combinations
from flint import fmpq as Q, fmpq_mpoly_ctx
from fast_chart import chart,NAMES

def model(maxdeg=1,include_t=False):
    names=('c','ic','d','id','U','V','L','n','z','A','T','o','h','g','b','hff','lfg','lgg','lff','mffg','mfgg','mggg','hfff','hffff','mfff')
    K=fmpq_mpoly_ctx.get(names)
    c,ic,d,id_,U,V,L,n,z,A,T,o,h,g,b,hff,lfg,lgg,lff,mffg,mfgg,mggg,hfff,hffff,mfff=K.gens()
    zero,one=K.constant(0),K.constant(1)
    if not include_t:T=zero
    profiles={'omF':o,'omG':g,'hF':h,'hFF':hff,'lFG':lfg,'lGG':lgg,'lFF':lff,'b':b,'mFFG':mffg,
              'mFGG':mfgg,'mGGG':mggg,'hFFF':hfff,'hFFFF':hffff,'mFFF':mfff}
    def red(f):
        terms=defaultdict(lambda:Q(0))
        for e,val in f.terms():
            if sum(e[7:11])>maxdeg:continue
            k=list(e)
            for i in (0,2):
                v=min(k[i],k[i+1]);k[i]-=v;k[i+1]-=v
            terms[tuple(k)]+=val
        return K.from_dict(terms)
    eps=T*L
    F=L*(U+V)-16*U*V+n
    # For o=4 with chi unbounded H30 and H40 must be separately guarded.
    dL=red(2*L*(A-eps*(c+d)))
    field=[U,red(-ic**2*U),V,red(-id_**2*V),z,zero,dL,zero,zero,
           red(-A**2+eps**2*(h+2*b*T*(c-d)-b*b*T*T)),red(2*T*(eps*(c+d)-A))]
    dF=red(-2*eps*(c+d)*F+2*(4-o)*A*T*L**2*(h+2*b*T*(c-d)-b*b*T*T))
    def E(f):
        return red(sum((f.derivative(i)*v for i,v in enumerate(field) if v),zero))
    def evalrows(keys):
        jets=dict(profiles)
        for sg,sign in [('s',1),('y',-1)]:
            p=c+sign*d
            jets[sg]=p
            for j in range(1,7):
                p=E(p)
                jets[sg+str(j)]=p
        out={}
        for name in keys:
            total=zero
            for (h0,l,a),f in chart(name).items():
                if h0<0:
                    if name=='C3':total+=F
                    elif name=='H32':total+=2*F*jets['s1']
                    elif name in ('H30','H40'):pass
                    elif name in ('H41D','H42D','H43sum','H44sum'):
                        # Only a multiple of 4-o remains after the H30 subtraction.
                        assert h0==-1 and a>=2 and not f.subs({'omF':4})
                        mon=F*T**0*L**l*A**(a-2)
                        for ex,co in (f.subs({'omF':0})/4).terms():
                            v0=K.constant(co)
                            for var,i in zip(NAMES,ex):
                                if i:v0=red(v0*jets[var]**i)
                            total+=red(v0*mon)
                    else:assert False
                    continue
                if h0+a>maxdeg or h0 and not include_t:continue
                mon=T**h0*L**l*A**a
                for ex,co in f.terms():
                    b0=K.constant(co)
                    for var,i in zip(NAMES,ex):
                        if i:b0=red(b0*jets[var]**i)
                    total+=b0*mon
            out[name]=red(total)
        return out
    def update_n():
        field[7]=red(dF-dL*(U+V)-L*(z+field[5])+16*(V*z+U*field[5]))
    update_n()
    field[5]=red(-evalrows(('C3',))['C3']*ic/8)
    update_n()
    field[8]=red(-evalrows(('L4_W11',))['L4_W11']*id_/32)
    assert all(not p for p in evalrows(('C3','L4_W11')).values())
    return K,red,E,evalrows

def main():
    K,red,E,rows=model()
    c,ic,d,id_,U,V,L,n,z,A,T=K.gens()[:11]
    zero=K.constant(0)
    fs=rows(('H30','W30','W31','H41','H42','H41D','H42D','H43sum','H44sum'))
    def check(f):
        assert red(f-n*f.derivative(7)-z*f.derivative(8)-A*f.derivative(9))==zero
        return [f.derivative(i) for i in (7,8,9)]
    def det(m):
        b,d,e=m
        return red(b[0]*(d[1]*e[2]-d[2]*e[1])-b[1]*(d[0]*e[2]-d[2]*e[0])+b[2]*(d[0]*e[1]-d[1]*e[0]))
    cols={k:check(f) for k,f in fs.items()}
    for ks in combinations(fs,3):
        f=det([cols[k] for k in ks])
        if f:
            print(ks,f.factor(),flush=True)
        else:print(ks,'zero',flush=True)
    if len(sys.argv)>1:
        for key,f in fs.items():print(key,f,flush=True)
    print('complete')
if __name__=='__main__':
    import sys
    main()
