from slow_gb import *
def calc(j=3,Nmax=5,char=0):
    a=Elim(*get(load(2),j,Nmax,False,True))
    a.easy()
    a.display()
    g=basis(a,char,40)
    if g!='1':basis(a,char,50,guard=True)
if __name__=='__main__':calc(*map(int,sys.argv[1:]))
