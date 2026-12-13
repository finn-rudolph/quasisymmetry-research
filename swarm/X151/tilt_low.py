from tilt_solve import *
from itertools import combinations
def selection(y):
    tags=[('C',j) for j in [-2,-1,0]]+[('M',j) for j in [-1,0,1,2]]
    A,rhs=sy.linear_eq_to_matrix([y[k] for k in tags],[C,H,f])
    print("pivots",tags,flush=True)
    for k,row in zip(tags,A.tolist()):print(k,[sy.factor(v) for v in row],flush=True)
    for ids in combinations(range(len(tags)),3):
        z=sy.factor(A[list(ids),:].det())
        if z:
            print("test",ids,z,flush=True)
            break
    return A.row_join(rhs)
def main():
    su,y,out=pull(verbose=0)
    A=selection(y)
    for j in range(3,7):
        h=sy.factor(A[[0,1,2,j],:].det(method='domain-ge'))
        print("minor",j,len(str(h)),str(h)[:200],flush=True)
if __name__=='__main__':main()
