"""Separate the large degree-four terms from the lower solves in R43."""
from gen import balanced,simp
from reduce import defin,unfold,dd,jet,vs

def split_last(j,r,u,p,ps,alt,tags,answer):
    lhs='inR43g'+str(j)
    rhs='vR43g'+str(j)
    name={tag:n for n,xx in alt.items() for tag in xx.values()}
    def atom(n):
        x=n.removeprefix('D')
        if x not in name:return r.g[n]
        f=ps[name[x]][tags[x]]
        return r.D(f) if n!=x else f
    def field(n):
        if n.startswith('Dv'):return 'z.D (z.'+n[1:]+')'
        if n.startswith('v'):return 'z.'+n
        return jet(n)
    material={}
    for m,c in p.terms():
        items={name.get(n.removeprefix('D')) for n,a in zip(u.names,m) if a}
        b=1 if items & {'N04','N13'} else 2 if items & {'L04','L13','L22','W04'} else 0
        material.setdefault(b,{})[m]=c
    rules=r.rules
    r.rules=[]
    inp=[u.ctx.from_dict(material[i]) for i in range(3)]
    sub=[atom(n) if p.degrees()[i]>0 else r.zero for i,n in enumerate(u.names)]
    target=[]
    results=[]
    t=''
    for i,a in enumerate(inp):
        c,v=divmod(a.compose(*sub),r.K*r.r-1)
        print('R43',j,'source group',i,len(a),len(v),len(c))
        target.append(v)
        x=lhs+'s'+str(i)
        y=rhs+'s'+str(i)
        b='co'+y
        t+=defin(x,u,a,field)+defin(y,r,v)+defin(b,r,c)
        use=sorted({n.removeprefix('D') for n,e in zip(u.names,a.degrees()) if e and n.removeprefix('D') in tags})
        t+=f'''set_option maxRecDepth 8192 in
set_option maxHeartbeats 12500000 in -- one group of coefficients in R43
theorem Flow.val_{y} (h : Flow z) : z.{x} = z.{y} := by
'''
        t+=simp(unfold(x)+unfold(y)+sum((unfold(n) for n in use),[])+dd)
        t+='  linear_combination (norm := (simp only ['+', '.join(unfold(b))+']; ring1)) z.'+b+' * h.unit\n\n'
        results.append((x,y))
    assert sum(target,r.zero)==answer
    r.rules=rules
    t+=defin(rhs,r,answer)
    t+=f'''set_option maxRecDepth 8192 in
set_option maxHeartbeats 10500000 in -- recombine the three independent groups
theorem Flow.val_R43g{j} (h : Flow z) : z.{lhs} = z.{rhs} := by
  calc
    z.{lhs} = {balanced(['z.'+x for x,y in results])} := by
'''
    t+=simp(unfold(lhs)+sum((unfold(x) for x,y in results),[]),indent=6)+'      ring\n'
    t+='    _ = z.'+rhs+' := by\n'
    t+=simp(['h.val_'+y for x,y in results]+unfold(rhs)+sum((unfold(y) for x,y in results),[]),indent=6)+'      ring\n\n'
    return t
