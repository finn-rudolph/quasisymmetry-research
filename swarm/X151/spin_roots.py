from spin_kill import *
def see(j):
    p=kg(j)
    print("v",s.factor(p),flush=True)
    for x,mu in s.intervals(p,eps=rat(1,10**8)):
        print(x,mu,float(x[0]),flush=True)
if __name__=='__main__':
    see(0)
    see(1)
