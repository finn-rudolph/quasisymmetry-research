from cone import cone

def main():
    r,rows=cone(2)
    o=r.g
    p,T,x,b,I,B,n,k,h,g,pp,b20,b02=(o[s] for s in "p T x b I2 b11 nu k ki g pp b20 b02".split())
    h=h**2
    d=2-4*b20+2*b02-pp
    f=-1+2*b20-4*b02-pp
    E=1+4*g
    expr=(k*k*(2*E*(r.D(p)-3*x*p)+(d+12*g)*x**2+6*n*B*x+n*n*(f-6*g))
          +4*x*(I**2*p+3*B*T)-4*n*g*b-4*n*T*(7*g+d+1)
          +h*(n*n*(16*g+d)+4*n*I**2*T-12*n*B*p)
          -2*n*n*I**2-8*n*g*I+4*n*I-2*pp)
    print("difference",r.red(3*rows["Q2"]-expr))
    assert r.red(3*rows["Q2"]-expr)==0
    print("EXACT_CONE_Q2_PASS")
if __name__=="__main__":main()
