"""Lower-profile columns left in the two horizontal diagonal-strain charts."""
from aligned_pure import build
for branch,n in [('axis',7),('tilt',6)]:
    names,rows=build(n,0,branch,'diagonal')
    print(branch,names,flush=True)
    for m,k,j,f in rows:
        msg=[]
        for z in names:
            if z[0] not in 'sv':continue
            col=f.derivative(names.index(z))
            if col and not any(col.degrees()[i] for i,v in enumerate(names) if v[0] in 'sv'):
                msg.append((z,str(col.factor())[:400]))
        print(m,k,j,msg,flush=True)
print('PASS')
