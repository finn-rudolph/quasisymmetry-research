"""Exact row balancing with powers of the existing inverse DaDb on cd=S."""
from collections import defaultdict
from flint import nmod_mpoly_ctx


def normalize(f,S):
    if not f:return f
    ctx=f.context();p=ctx.modulus();coeff=defaultdict(int)
    for (a,c,d,u,v,e),value in f.terms():
        common=min(c,d)
        coeff[a,c-common,d-common,u,v,e]+=int(value)*pow(S,common,p)
    return ctx.from_dict({k:v%p for k,v in coeff.items() if v%p})


def balanced(eq,guard,S,weight):
    ctx=guard.context(); names=ctx.names()
    assert names==('a','c','d','u','v','e') or names==('a','y','iy','u','v','e')
    p=ctx.modulus(); extended=nmod_mpoly_ctx.get((*names,'z'),modulus=p)
    one=ctx.constant(1);zero=ctx.constant(0)
    h=normalize(guard,S)
    assert h.degrees()[0]==4 and next(iter(h.terms()))[0]==(4,0,0,0,0,0) and h.leading_coefficient()==1
    def image(f,k,j):
        # k is the shift in the torus parameter, j the actual Rabinowitsch exponent.
        out={}
        for (a,c,d,u,v,e),cf in f.terms():
            n=c-d-k
            out[a,max(0,n),max(0,-n),u,v,e,j]=int(cf)*pow(S,d+min(n,0),p)%p
        return extended.from_dict(out)
    out={'chart':extended.gen(1)*extended.gen(2)-S,
         'recovery_guard':image(h,0,0)*extended.gen(6)**weight-1}
    for key,original in eq.items():
        if key=='cd':continue
        f=normalize(original,S); blocks=[];cur=f
        while cur:
            q,r=divmod(cur,h)
            r=normalize(r,S)
            assert r.degrees()[0]<=3
            blocks.append(r);cur=normalize(q,S)
        powers=[one]
        for _ in blocks:powers.append(normalize(powers[-1]*h,S))
        all_choices=[]
        for j in range(len(blocks)):
            parts=[(blocks[k],weight*(j-k)) for k in range(j)]
            pos=normalize(sum((blocks[k]*powers[k-j] for k in range(j,len(blocks))),zero),S)
            parts.append((pos,0))
            high=-10**8;low=-10**8
            for part,z in parts:
                for (a,c,d,u,v,e),_ in part.terms():
                    m=a+u+v+e+z;n=c-d
                    high=max(high,m+n);low=max(low,m-n)
            shift=(high-low)//2
            ff=sum((image(row,shift,z) for row,z in parts),extended.constant(0))
            all_choices.append(((ff.total_degree(),len(ff),j),j,shift,ff,parts))
        score,j,shift,ff,parts=min(all_choices,key=lambda x:x[0])
        recovered=normalize(sum((part*powers[j-z//weight] for part,z in parts),zero),S)
        assert recovered==f
        # Undo the shift and z substitution on the *emitted* polynomial as a second check.
        bypower=defaultdict(dict)
        for (a,c,d,u,v,e,z),coef in ff.terms():
            assert z%weight==0 and z//weight<=j
            n=c-d+shift
            bypower[z//weight][a,max(n,0),max(-n,0),u,v,e]=int(coef)*pow(S,d+min(n,0),p)%p
        inverse=normalize(sum((ctx.from_dict(vv)*powers[j-l] for l,vv in bypower.items()),zero),S)
        assert inverse==f,(key,j,shift)
        out[key]=ff
        print('balanced guard',key,'degree',ff.total_degree(),'terms',len(ff),'guard power',j,'position shift',shift,flush=True)
    return extended,out
