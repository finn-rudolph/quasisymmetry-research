"""Audit all normalized angular identities in both raw engines and the reflected orientation."""
import sympy as s
from angular_system import angular,w,a,l,f,j
from extra_angular import extra
from stationary_chart import table
from conic_split import ALL

def main():
    full=angular('review',5,2);ex=extra('review',5)
    for engine in ['lane','reflected']:
        chk=angular(engine,5,2);other=extra(engine,5)
        assert set(chk)==set(full) and all(chk[k]==full[k] for k in full),engine
        assert set(other)==set(ex) and all(s.cancel(other[k]-ex[k])==0 for k in ex),engine
        print(engine,'matches all 13 full angular polynomials and three independent weight-five combinations',flush=True)
    for key in ALL:
        for h,l0,b,fac,cf in table('review',key):
            assert not(h>0 and l0==0 and b==0),(key,h,fac)
    print('no surviving positive pure T powers when A=L=0 in any raw row',flush=True)
    keys=['H','W','B','B2','Z','DH','DW','DB','DB2','DZ','DDH']
    gb=s.groebner([full[k].subs({a:1,l:0,j:0}) for k in keys],f,w,order='lex')
    assert list(gb)==[f+12,w]
    print('delta=1,p>2 angular basis without H40 or its derivatives',list(gb),flush=True)
    print('complete',flush=True)
if __name__=='__main__':main()
