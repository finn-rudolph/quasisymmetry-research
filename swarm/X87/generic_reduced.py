"""Recover both odd lower strengths on the generic chart with nonzero B."""
from flint import fmpq_mpoly_ctx,Ordering
from natural_scalars import rows
from physical_cert import clean
from exceptional_core import single,reduce_rows

CTX=fmpq_mpoly_ctx.get(["c","b","d","s","i","N","Y"],Ordering.degrevlex)
c,b,d,s,i,N,Y=CTX.gens()
B=3*s**2-4*(s+i)*N-N**2
GUARDS=[N,Y,Y-1,B]


def native(depth):
    # Y=1/A and s=p-2i. All changes here are invertible at a generic pole.
    source=rows(depth)
    ps={}
    for key,p in source.items():
        top=p.degrees()[2]
        assert top>=0
        blocks={}
        for (j,k,a,l,pe,ir,n),v in p.to_dict().items():
            m=(j,k,l,0,ir,n,top-a)
            block=blocks.setdefault(pe,{})
            block[m]=block.get(m,0)+v
        p=sum((CTX.from_dict(block)*(s+2*i)**pe for pe,block in blocks.items()),CTX.constant(0))
        ps[key]=clean(p,[N,Y,Y-1])
    return ps


def reduced(depth,do_reduce=False):
    ps=native(depth)
    single(ps,"C53_h5","c",GUARDS)
    single(ps,"Q4_h4","b",GUARDS)
    if do_reduce:return reduce_rows(ps,GUARDS,4)
    return ps


if __name__=="__main__":
    import sys
    ps=reduced(int(sys.argv[1]),'reduce' in sys.argv)
    for k,p in ps.items():
        print(k,len(p),p.total_degree(),list(p.degrees())[2:],flush=True)
