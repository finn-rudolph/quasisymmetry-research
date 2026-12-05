"""Infinite-s faces when x_t/beta is a constant r different from +/-1."""
from position_infinity import pieces
from flint import fmpq_mpoly_ctx
K=fmpq_mpoly_ctx.get(('r','u'));r,u=K.gens()
one,zero=K.constant(1),K.constant(0)
du=-3*u*u-2*u
def main():
    s=[one]
    for j in range(6):s.append(s[-1].derivative(1)*du+(j+1)*u*s[-1])
    vals={}
    for key in ('C3','L4_W11','H30','H31','H32','H33','W30','W31','H40','H41','H42','H43','H44'):
        out=zero
        for term,aa,bb,co in pieces(key):
            mon=K.constant(co)
            for j,(n,m) in enumerate(zip(aa,bb)):
                if n+m:mon*=s[j]**(n+m)*r**m
            out+=mon
        vals[key]=out
        print(key,out.factor() if out else '0',flush=True)
    assert not vals['C3']
    print('complete')
if __name__=='__main__':main()
