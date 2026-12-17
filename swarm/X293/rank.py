exec(open('swarm/X293/waxis.py').read().split('M=rows()')[0])
R=rows(6)
for i in [5,6]:
    V=R[[0,1,2,3,4,i],[0,2,3,4,5,6]]
    det=V.det(method='domain-ge')
    print(i,sp.factor(det))
