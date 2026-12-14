from reverse import *
def residual(l):
    P=particular(l)
    D0=D(1,1)-D(1,0)
    Q=source(1)-source(0)-P@(np.kron(np.eye(2),D0)+np.kron(D0,np.eye(2)))+np.array([[0,0],[0,-1]])@P
    return P,Q
for g in [.34,.38,.39,.4,.41,.45]:
    P,Q=residual(g)
    print(g,"P",P,"Q",Q,sep="\n")
    for z in [1/12,.0885]:
        print("left",Q[0]-z*Q[1])
    for a in [4.,4.25,4.37]:
        print("right",Q[1]-a*Q[0])

