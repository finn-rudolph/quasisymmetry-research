import sys,traceback
sys.path.insert(0,'swarm/X161')
from matrix import *
def diag():
    src=build()
    raw=head(*src,2)
    mat=linear(raw)
    f=mat.subs({R:1,g:-1,F:0,B:0,S:fra(3,5),C:fra(51,6)}).applyfunc(s.factor)
    print('rate3/5',f,f.rank())
    print('minors',s.factor(f[[0,3],:].det()))
    for ss in [1,2,3]:
        print('rate',ss,mat.subs({R:1,g:-1,F:0,B:0,S:ss,C:fra(51,6)}).applyfunc(s.factor))
    print('forcing general R',s.factor(mat.row_join(column(src)).subs(S,2*R-1)[:3,:].det()))
    b1=mat.subs(g,2-9*R/2)
    print('QCM beta',*[s.factor(b1[[0,j],:].det()) for j in [1,2]])
    print('beta resultant',s.factor(s.resultant(*[s.cancel(b1[[0,j],:].det()/(S-3)) for j in [1,2]],S)))
    print('beta forcing',s.factor(mat.row_join(column(src)).subs({S:2*R-1,g:2-9*R/2})[:3,:].det()))
    print('g=0 M U',s.factor(mat[2,0].subs(g,0)))
    print('g=0 forced',s.factor(mat.row_join(column(src)).subs({S:2*R-1,g:0})[[0,2],[0,2]].det()))
    print('done')
if __name__=='__main__':
    try:diag()
    except Exception:traceback.print_exc();raise SystemExit(3)
