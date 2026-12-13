from spin_series import *
def test(src=None):
    a=Spin(0,2,src,0)
    a.norm()
    a.replace(dict(g=-a.one,gi=-a.one))
    a.gs=a.gi=-a.one
    a.delta=fmpq(3,5)
    a.X.append(a.zero);a.V.append(6*a.one);a.U.append(5*a.one)
    y=a.evaluate(1)
    y.pop("Ric")
    assert not any(y.values()),y
    a.extend()
    a.X[-1]=a.zero
    y=a.evaluate(2)
    y.pop("Ric")
    a.display(y)
    for k,j in [('Q','V'),('C','U')]:
        y=a.solve(y,k,j)
    a.display(y)
    return a,y
if __name__=='__main__':test()
