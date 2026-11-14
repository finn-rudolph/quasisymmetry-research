import sys,time
from rank_mod import run
cases=[
(4,False,False,14,786433,2),(4,False,False,18,786433,2),(4,False,False,22,786433,2),
(4,False,False,46,786433,2),(4,False,False,50,786433,2),(4,False,False,75,786433,2),
(4,False,False,75,65537,3),
(4,True,False,14,65537,1),(4,True,False,22,65537,1),(4,True,False,75,65537,1),
(4,True,False,75,786433,2),
(5,True,False,18,65537,1),(5,True,False,22,65537,1),(5,True,False,30,65537,1),
(5,True,False,40,65537,1),(5,True,False,60,65537,1),(5,True,False,40,786433,2),
(4,False,True,14,65537,1),(4,False,True,18,65537,1),(4,False,True,22,65537,1),
(4,False,True,60,65537,1),(4,False,True,75,65537,1),(4,False,True,75,786433,2)]
if __name__=='__main__':
    lo=int(sys.argv[1]) if len(sys.argv)>1 else 0
    hi=int(sys.argv[2]) if len(sys.argv)>2 else len(cases)
    for case in cases[lo:hi]:run(*case,save=case[3]>=40)
