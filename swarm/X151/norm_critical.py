from norm_ends import *
l=sy.Symbol("l")
def critical(F):
    env={y:0}
    W=-2+l/g
    def E(f):return -2*(g+rat(1,4))*f.diff(g)
    r,q=sy.S.One,g
    for j in range(1,8):
        r,q=sy.cancel(E(r)+j*W*r),sy.cancel(E(q)+(2+(j-2)*W)*q)
        env[sy.Symbol(f'r{j}')]=r
        env[sy.Symbol(f'f{j}')]=q
    for key in F:
        z0=sy.factor(F[key].xreplace(env))
        print(key,str(z0)[:400],flush=True)
if __name__=='__main__':critical(get())
