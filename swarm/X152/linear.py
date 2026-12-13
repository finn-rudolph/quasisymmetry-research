from ordinary import Lift
from logharm import Harm


def extra(h,src):
    a=Lift(1,3,src)
    a.step(0)
    a.step(1)
    f=a.step(2)
    m=a.solve(f['M'],'I4')
    n2=a.red(a.n**2*a.sub(f['N'],I4=m))
    # Substitute Delta, W, b20, c12 and n^4 in a Laurent numerator.
    def pull(v):
        p=h.z
        e=a.idx['n']
        for mm,c in v.to_dict().items():
            assert mm[e]%4==0
            t=h.one*c*h.F**(mm[e]//4)
            for d,k in zip(mm,a.names):
                if not d or k=='n':continue
                assert k in ('E','W','b20','c12'),(k,d)
                t*=dict(E=h.Delta,W=h.g['W'],b20=h.params['b20'],c12=h.params['c12'])[k]**d
            p+=t
        return h.red(p)
    return pull(n2),pull(a.red(a.n*a.sub(m,d=a.z)))
