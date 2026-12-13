from compact import *
def test():
 q=Chart('x')
 for name,f in {**q.field,'R':q.R}.items():
    if name in ['m','y','z']:continue
    print(name)
    for e,p in q.parts(f,dict(m=-2,c=-1,y=2,z=-3)).items():
        if e<0:break
        print(e,len(p),p if len(p)<130 else 'large')
if __name__=='__main__':test()
