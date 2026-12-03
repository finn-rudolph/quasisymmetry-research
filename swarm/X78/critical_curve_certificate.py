"""Only two highest-position coefficients are needed on the integral curves."""
from critical_double import double

def main():
    m,allrows=double()
    c,ic,d,id_,x,g=m.r.gens()[:6]
    fs=dict(allrows)
    for n,expected in [('W31',4*d+x+2*g),('H40',68*d+19*x+46*g)]:
        known={str(c-d+g):1,str(c+g):2,str(d-g):2}
        if n=='H40':known[str(c+d)]=1
        other=[]
        for factor,power in fs[n]:
            if str(factor) in known:
                assert known.pop(str(factor))==power
            else:
                other.append((factor,power))
        assert not known and len(other)==1 and other[0][1]==1
        f=other[0][0]
        assert f.degrees()[0]==5 and f.degrees()[1]==0 and f.degrees()[3]==0
        leading=m.r.from_dict({(0,*e[1:]):v for e,v in f.terms() if e[0]==5})
        assert leading==expected,(n,leading,expected)
        print(n,'remaining factor has c-degree 5, leading coefficient',leading)
    print('H40 minus 19 W31 gives 8(g-d_infinity)=0, incompatible with J nonzero or g=0.')
if __name__=='__main__':main()
