from iso_x0 import *
def show():
 q=IsoZero('u');q.init()
 for k,h in {**q.ff,'R':q.R}.items():
    print(k,'m terms',h.degrees()[q.idx['m']],'v0',h.subs(dict(v=0)),flush=True)
if __name__=='__main__':show()
