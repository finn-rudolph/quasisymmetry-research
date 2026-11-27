# Last updated 2026-11-26 22:50 by X45
"""Does the divided second link give an additional stage-9 pivot on the h=g=0 face?"""
from audit import load, parts, LAST
names,ctx,rows,om=load()
v,F,kap,p3,p5,dk,dl,cf=parts(names,ctx,rows,om)
def at(f):
    j=names.index('ph')
    return ctx.from_dict({m:c for m,c in cf(f).to_dict().items() if m[j]==0})
pairs=[(7,'210','e6_3'),(7,'030','e6_1'),(8,'130','e7_3'),(8,'310','e7_2'),(9,'050','e8_1'),
       (9,'230','e8_4'),(9,'410','e8_3'),(8,'301','e6_0'),(9,'041','e7_0'),
       (9,'401','e6_2'),(9,'212','e6_4'),(9,'203','e6_5')]
pivs=[(n,tuple(map(int,m))) for n,m,k in pairs]
labs=pivs+[l for l in rows if l[0]<10 and l not in pivs]
A=[]
for l in labs:
    f=rows[l]
    row=[at(f.derivative(names.index(k))) for n,m,k in pairs]+[at(cf(dl(f),1))]
    A.append(row)
den=ctx.constant(1)
for j in range(12):
    pv=A[j][j]
    assert pv
    for i in range(j+1,len(A)):
        for k in range(j+1,13):
            A[i][k],rem=divmod(pv*A[i][k]-A[i][j]*A[j][k],den)
            assert not rem
    den=pv
print('short minor',den.factor())
for lab,row in zip(labs[12:],A[12:]):
    if row[12]:
        print('D minor',lab,row[12].factor())
