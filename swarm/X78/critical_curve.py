"""Restrict the weighted first-normal determinants to their invariant level curves."""
from critical_double import double
from flint import fmpq_mpoly_ctx, fmpq as Q

def coefficients(mode):
    model,lists=double()
    src=model.r
    C=fmpq_mpoly_ctx.get(('y','w','g','x','b',*src.names()[9:]))
    y,w,g,x,b=C.gens()[:5]
    ns=dict(zip(C.names(),C.gens()))
    # For g nonzero and J!=0,1: c=g*y, d=g*(y+1)/(1+w*y), w=1-J.
    # For g=0: set g=K=1/c-1/d nonzero, c=y/K, d=y/(K*(1-y)).
    res={}
    for name,fs in lists:
        use=[f for f,k in fs if len(f)>12]
        assert len(use)==1
        f=use[0];mc,md=f.degrees()[0],f.degrees()[2]
        assert not f.degrees()[1] and not f.degrees()[3]
        whole=C.constant(0)
        for e,cf in f.terms():
            ic,id=e[0],e[2]
            if mode=='generic':
                term=(g*y)**ic*(g*(y+1))**id*(1+w*y)**(md-id)*g**e[5]
            else:
                if e[5]:continue
                term=y**(ic+id)*g**(mc+md-ic-id)*(1-y)**(md-id)
            term*=x**e[4]*b**e[8]*cf
            for idx,n in enumerate(src.names()[9:],9):
                if e[idx]:term*=ns[n]**e[idx]
            whole+=term
        # y is transcendental over the residue constants. g is nonzero in
        # both charts, and w is nonzero on the generic chart. Keep every
        # possible profile factor, including powers of x.
        ex=[0]*len(C.names())
        for idx in (0,1,2):
            ex[idx]=whole.term_content().degrees()[idx]
        whole=whole//C.term(exp_vec=tuple(ex))
        co=[]
        for n in range(whole.degrees()[0]+1):
            pol=C.from_dict({(0,*e[1:]):v for e,v in whole.terms() if e[0]==n})
            co.append(pol)
        print(name,'y-deg',whole.degrees()[0], 'constant',co[0].factor(),'leading',co[-1].factor(),flush=True)
        res[name]=co
    return C,res

if __name__=='__main__':
    import sys
    coefficients(sys.argv[1] if len(sys.argv)>1 else 'generic')
