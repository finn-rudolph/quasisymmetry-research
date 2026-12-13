from center import *
def check(q):
 q.init()
 M=q.M
 z=sp.Symbol('z')
 for e in (2,4):
    H=M-sp.eye(6)*e*(1+z)
    print('eig',e,'ranks',H.rank(),H.col_join(q.L).rank(),'nonv',H[:,[0,2,3,4,5]].rank(),flush=True)
    for f in H.nullspace():
        print('V projection',f[1],'R',sp.factor((q.L*f)[0]),flush=True)
if __name__=='__main__':check(Center('u'))
