"""Exact identities for the region-I graphs and the forced endpoint."""
from family_order import get,tie
from axial_coeff import base_models
from tie_balance import Q

def verify(engine):
    base_models('review' if engine=='reflected' else engine)
    for branch in ('axial','affine'):
        ch,sub,rows,D=get(engine,branch,3)
        r=ch.r;g=r.g
        S,F,c,d,V,b,k,ic,id_,iV,iF,ib=[g[n] for n in ('S','F','c','d','V','b4','kap','ic','id','iV','iF','ib4')]
        R=c*S
        for key in rows:
            assert not tie(r,rows[key],1)
            if key!='H30':assert not tie(r,rows[key],2),key
        H2=tie(r,rows['H30'],2)
        expect=(F*S*(14*S+ic+4*k*ib)/3 if branch=='axial' else F*S*(175*S+72*k*ib)/54)
        assert not r.red(H2-expect)
        def cubic(key):return tie(r,rows[key],3)
        if branch=='affine':
            plus=r.red(-Q(4608,805)*c*d*V*cubic('H41'))
            minus=r.red(Q(4608,805)*c*d*V*cubic('H42'))
            assert not r.red(plus+minus-32*c*V**2*F*S**3)
        else:
            B=133*R**2+(20*b-21)*R-1
            C=1176*R**2+(192*b-186)*R-9
            G=22400*R**2+(4096*b-3552)*R-176
            a0=r.red(512*c**3*d*V*cubic('H41'))
            a1=r.red(-256*c**3*d*V*cubic('H42'))
            u0=r.red(384*c*V*F*cubic('TP'))
            assert not r.red(a0-F*S*(64*c*V**2*B+d*F*C))
            assert not r.red(a1-F*S*(32*c*V**2*B+d*F*C))
            assert not r.red(u0-S*(c*V**2*G+d*F*C))
            # c is transcendental; B(R)=0 and H2=0 give kap=0 and R=-1/14.
            R0=-Q(1,14);b0=Q(33,40)
            assert 133*R0**2+(20*b0-21)*R0-1==0
            numeric=22400*R0**2+(4096*b0-3552)*R0-176
            assert numeric
            print('axial equal orders: b4',b0,'G(-1/14)',numeric,flush=True)
        print(branch,'verified quadratic H30, vanishing lower rows and cubic identities',flush=True)
    print('complete',flush=True)
if __name__=='__main__':
    import sys
    verify(sys.argv[1])
