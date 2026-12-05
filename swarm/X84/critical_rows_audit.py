"""Both raw Frenet inputs give identical full critical fields and equations before normal elimination."""
from critical_actual import Critical
def main():
    keys=['W30','W31','H30','H31','H32','H33','H41','H42','H43','H44']
    for order,pure in [(3,False),(4,True),(4,False)]:
        a=Critical('lane',order,pure);b=Critical('review',order,pure)
        assert a.field==b.field
        for k in keys:
            p,q=a.row(k),b.row(k)
            assert p==q and a.E(p)==b.E(q),k
        print('identical complete critical field, ten rows, all first derivatives',order,'pure',pure,flush=True)
    print('complete',flush=True)
if __name__=='__main__':main()
