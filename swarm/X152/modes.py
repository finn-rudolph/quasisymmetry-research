from transfer import *
def more():
    r,rows=raw()
    F=reduced(r,rows)
    for s,k in zip('NAB',['43','42','Q4']):
        name='C'+k if k[0]=='4' else k
        F[s]=lower(r,F,rows[name],'drop'+k)
        print(s,len(F[s]),flush=True)
    return r,F

