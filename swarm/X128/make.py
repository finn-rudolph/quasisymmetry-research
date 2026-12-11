"""Choose small exact fan and ideal witnesses. check.py does not import this file."""
from fractions import Fraction
from itertools import combinations, product
import json
import sys
import traceback
import sympy as sp
from qslib import singular
from rows import HERE,groups
from geometry import SY,EX,m,b,q,X,L,P,R,hF,dl, poly,expr,vector,encode,Cell,chart,branch
from algebra import State,goal_domain,check_closing,same
from linear_search import Solver,hull_proof

Q=sp.Rational

def leaf(label,pt,rows,steps='',kind='exclude'):
    return dict(label=label,pt=pt,rows=rows,steps=steps.split(),kind=kind)

def split(form,lo,eq,hi):
    return (form,(lo,eq,hi))

def definition(mode):
    if mode=='regular':
        def at(label,v,rows,steps='',kind='exclude'):
            return leaf(label,(0,0,v),rows,steps,kind)
        return split(q-1,
            split(q,None,at('bounded',0,'SB','S:hF scale','bounded'),
                  at('subwall',Q(1,2),'SWAB','S:hF scale')),
            at('wall',1,'SWAB','S:hF scale','wall'),
            split(q-2,at('above wall',Q(3,2),'SFWA','S:hF scale'),
                  at('slope tie',2,'SFWA','S:hF'),at('slope strict',3,'S')))
    if mode=='iiX':
        return split(m+1,None,leaf('vanishing mean',(-1,1,0),'S','S:hF','iiX'),
                     leaf('shallow mean',(Q(-1,2),1,0),'S'))
    if mode=='iiSpin':
        return split(q+1,None,leaf('spin at threshold',(0,1,-1),'W'),
                     leaf('shallow spin',(0,1,Q(-1,2)),'W'))
    if mode=='fast':
        return split(q-m-b-2,leaf('derivative dominates',(1,2,0),'S'),
                    leaf('derivative-spin tie',(1,2,5),'F'),
                    leaf('spin dominates',(1,2,6),'S'))
    if mode in ('C','D'):
        def quad(label,v,rows):
            return leaf(label,(Q(3,2),Q(3,2),v),rows,'cross:X')
        return split(q+m-2,quad('small quadrupole',-1,'W'),quad('quadrupole tie',Q(1,2),'WB'),
                     quad('large quadrupole',1,'F'))
    assert mode=='polar'
    def at(label,M,Qq,rows,kind='exclude'):
        return leaf(label,(M,M,Qq),'S'+rows,'S:X',kind)
    u=Q(1,2)
    small=split(q-1,at('small pole, below wall',u,u,'B'),
                at('small pole, wall',u,1,'WAB'),at('small pole, large spin',u,2,'W'))
    unit=split(q-1,split(q,None,at('unit pole, bounded spin',1,0,'B','iiiBound'),
                         at('unit pole, subwall',1,u,'WB')),
               at('unit pole, wall',1,1,'WB','iiiWall'),at('unit pole, large spin',1,2,'W'))
    large=split(q-m,at('large pole, lower spin',2,1,'F'),at('quadrupole cancellation',2,2,'F','transfer'),
                at('large pole, higher spin',2,3,'W'))
    return split(q-2*m-2,split(m-1,small,unit,large),
                 leaf('polar slope tie',(2,2,6),'SFWA','S:dl scale'),
                 leaf('polar slope strict',(2,2,7),'S'))

def try_prove(solver,f):
    return solver.witness(solver.cell.vec(f),True)

def factor_rule(f,state,solver):
    for i,k in enumerate(state.known):
        if k!=0 and sp.denom(sp.cancel(k/f)).is_Rational:
            return {'by':'known','index':i,'quotient':encode(sp.cancel(k/f))}
    if f.free_symbols<=set(EX):
        for sign in (1,-1):
            try:
                return {'by':'affine','sign':sign,'weights':try_prove(solver,sign*f)}
            except (AssertionError,ValueError):
                pass
        variables=sorted(f.free_symbols,key=str)
        for offsets in product((0,1,-1,2,-2),repeat=len(variables)):
            shifts=[]
            for z,a in zip(variables,offsets):
                try:
                    w=try_prove(solver,z-a)
                except ValueError:
                    break
                shifts.append([str(z),str(a),w])
            if len(shifts)!=len(variables):
                continue
            expr=f.xreplace({z:z+a for z,a in zip(variables,offsets)})
            cf=sp.Poly(expr,*variables).coeffs()
            for sign in (1,-1):
                if all(sign*c>0 for c in cf):
                    return {'by':'positive','sign':sign,'shifts':shifts}
    raise ValueError(f'unguarded {f}')

def proof(f,state,solver):
    c,fs=sp.factor_list(f)
    if not c:
        raise ValueError('zero')
    return {'scalar':str(c),'factors':[[encode(a),int(e),factor_rule(a,state,solver)] for a,e in fs]}

def strip(name,state,solver,steps):
    f=state.eq[name]
    if f==0:
        return
    c,fs=sp.factor_list(f)
    guard=c
    for a,e in fs:
        try:
            factor_rule(a,state,solver)
            guard*=a**e
        except ValueError:
            pass
    if guard!=1:
        rec={'op':'divide','row':name,'factor':encode(guard),'proof':proof(guard,state,solver),
             'quotient':encode(sp.cancel(f/guard))}
        state.step(rec)
        steps.append(rec)

def lift(eq,target,power):
    T=sp.expand(target**power)
    if T==0:
        return {'power':power,'cofactors':{}}
    nz={k:f for k,f in eq.items() if f!=0}
    for k,f in nz.items():
        quot=sp.cancel(T/f)
        if sp.denom(quot).is_Rational:
            return {'power':power,'cofactors':{k:encode(quot)}}
    vs=sorted(set().union(*(v.free_symbols for v in [*nz.values(),T])),key=str)
    names=list(map(str,vs))
    script=singular.ring(0,names)+'\n'
    script+=singular.ideal(list(nz.values()),names)+'\n'
    script+=singular.ideal([T],names,name='J')+'\nmatrix U=lift(I,J);\n'
    for i in range(len(nz)):
        script+=singular.emit(str(i),f'U[{i+1},1]')+'\n'
    res=singular.run(script,timeout=60)
    if not res.ok:
        raise ValueError(res.output+res.errors)
    cfs={k:res.value(str(i)) for i,k in enumerate(nz) if res.value(str(i))!='0'}
    assert same(sum(poly(co)*eq[k] for k,co in cfs.items()),T)
    return {'power':power,'cofactors':cfs}

def close(state,kind,solver,data):
    nz=[f for f in state.eq.values() if f!=0]
    variables=sorted(set().union(*(f.free_symbols for f in [*nz,*state.goals])),key=lambda z:(z in EX,str(z)))
    if kind=='exclude':
        # Try the rows before computing an elimination ideal.
        def try_one(f):
            try:
                witness=proof(f,state,solver)
            except ValueError:
                return False
            data.update(obstruction=encode(f),nonzero=witness,identities=[lift(state.eq,f,1)])
            return True
        if any(try_one(f) for f in nz):
            return
        ideal=sp.groebner(nz,*variables,order='lex',domain=sp.QQ)
        for f in reversed(ideal.polys):
            if try_one(f.as_expr()):
                return
        known=[f for f in state.known if f.free_symbols and f.free_symbols<=set(variables)]
        for size in range(1,len(known)+1):
            for subset in combinations(known,size):
                f=sp.prod(subset)
                for e in range(1,5):
                    if ideal.reduce(sp.expand(f**e))[1]==0:
                        data.update(obstruction=encode(f),nonzero=proof(f,state,solver),
                                    identities=[lift(state.eq,f,e)])
                        return
        raise ValueError(('unclosed',ideal))
    basis=None
    data['identities']=[]
    for f in state.goals:
        if f==0:
            data['identities'].append(lift(state.eq,f,1))
            continue
        if basis is None:
            basis=sp.groebner(nz,*variables,order='grevlex',domain=sp.QQ)
        for e in range(1,6):
            if basis.reduce(sp.expand(f**e))[1]==0:
                data['identities'].append(lift(state.eq,f,e))
                break
        else:
            raise ValueError(('unproved',f,basis))

def build_leaf(spec,cell,solver,rows):
    label=spec['label']; kind=spec['kind']
    print(' ',label,flush=True)
    subs=dict(zip(EX,spec['pt']))
    assert all((f.subs(subs)>0 if gt else f.subs(subs)>=0)
               for v,gt in cell.prem for f in [expr(v)])
    assert all(z.subs(subs)==f.subs(subs) for z,f in cell.sub.items())
    faces={}
    parts={}
    for name in spec['rows']:
        row=rows[name]
        weights={k:sum(a*z for a,z in zip(k,(*spec['pt'],1))) for k in row}
        top=sorted(k for k,v in weights.items() if v==max(weights.values()))
        comparisons=[]
        for k in sorted(row):
            diff=cell.vec(expr([a-c for a,c in zip(top[0],k)]))
            if k in top:
                assert not any(diff), (label,name,k,'split needed',diff)
                comparisons.append([])
            else:
                try:
                    comparisons.append(solver.witness(diff))
                except ValueError as err:
                    raise ValueError((label,name,k,top,diff)) from err
        f=cell.on(poly(str(sum(row[k] for k in top))))
        parts[name]=dict(top=top,comparisons=comparisons,face=encode(f))
        faces[name]=f
    strict={}
    for name,form,eligible in [('X',m+1,cell.mode=='iiX'),('P',q,cell.mode in ('regular','polar','fast'))]:
        if eligible:
            try:
                strict[name]=try_prove(solver,form)
            except ValueError:
                pass
    data={'label':label,'kind':kind,'hull':cell.hull,'faces':parts,'strict':strict,'steps':[]}
    if kind!='exclude':
        data['domain_proofs']=[try_prove(solver,f) for f in goal_domain(kind)[2]]
    st=State(cell,faces,kind,strict)
    for op in spec['steps']:
        if op=='scale':
            rec={'op':'scale','proof':proof(X,st,solver)}
        else:
            row,z=op.split(':')
            strip(row,st,solver,data['steps'])
            rec={'op':'solve','row':row,'variable':z,'proof':proof(st.eq[row].coeff(SY[z]),st,solver)}
        st.step(rec)
        data['steps'].append(rec)
    for n in list(st.eq):
        strip(n,st,solver,data['steps'])
    close(st,kind,solver,data)
    check_closing(data,cell,faces)
    return data

def tree(node,mode,extra,rows):
    if isinstance(node,tuple):
        form,ch=node
        return {'split':list(map(int,vector(form))),
                'children':[tree(child,mode,extra+[branch(form,s)],rows) for s,child in zip((-1,0,1),ch)]}
    cell=Cell(mode,extra,hull_proof(mode,extra))
    solver=Solver(cell)
    if node is None:
        return {'empty':solver.witness(cell.vec(0),True),'hull':cell.hull}
    return build_leaf(node,cell,solver,rows)

def main():
    for mode in sys.argv[1:] or ['regular','iiX','iiSpin','fast','C','D','polar']:
        print(mode,flush=True)
        tr=tree(definition(mode),mode,[],groups(chart(mode)))
        (HERE/f'cert_{mode}.json').write_text(json.dumps({'mode':mode,'tree':tr},separators=(',',':'))+'\n')

if __name__=='__main__':
    try:
        if not __debug__:
            raise RuntimeError('generation requires assertions')
        main()
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)
