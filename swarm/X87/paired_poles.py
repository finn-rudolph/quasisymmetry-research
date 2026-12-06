"""The zero-pressure/current degeneracy for a pair of opposite full-speed residues."""
from natural_scalars import rows as generic
from physical_cert import clean
from slope_scalars import rows as special


def check():
    for case,ps in (("generic",generic(5,True)),("X=1",special(1,5,True)),("X=-1",special(-1,5,True))):
        ctx=next(iter(ps.values())).context()
        sub=[ctx.constant(0) if name in ("d","p","i") else x for name,x in zip(ctx.names(),ctx.gens())]
        n=ctx.gen(ctx.names().index("N"))
        hits=[]
        for k,p in ps.items():
            q=p.compose(*sub)
            if q and clean(q,[n])==1:hits.append((k,str(q)))
        assert hits,(case,"no N-unit")
        print(case,"d=p=i=0, b=c=0:",hits[0][0],"=",hits[0][1])
    print("OPPOSITE_RESIDUE_DEGENERACY_EXCLUDED")


if __name__=="__main__":check()
