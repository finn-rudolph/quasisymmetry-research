"""Final-stage necessary conditions Delta(partial_z dot + bracket_z).

All lower-stage equations are retained.  These final equations are
NECESSARY ONLY for the exporter contract; a unit ideal proves exclusion,
but a nonunit ideal is not a completed jet.  Run via swarm/sw run X29.
"""
import argparse
import json
import time
from pathlib import Path
from fractions import Fraction
from restart_compact import CompactProjectedModel


def derivative_monomial(m, axes):
    m=list(m);coefficient=1
    for axis in axes:
        coefficient*=m[axis]
        m[axis]-=1
        if not coefficient:
            return None,0
    return tuple(m),coefficient


def natural_row_map(model,lev):
    """Each target monomial maps full raw row indices to integer weights."""
    target={}
    for row,descriptor in enumerate(model.S.rows):
        if model.S.rowlev[row]!=lev or not model.rm[row]:
            continue
        kind,_,component,monomial=descriptor
        if kind!='dot' and not (kind=='br' and component==2):
            continue
        m=model.S.R.mons[monomial]
        for axis in range(3):
            derivative=(2,axis,axis) if kind=='dot' else (axis,axis)
            output,coefficient=derivative_monomial(m,derivative)
            if not coefficient:
                continue
            assert sum(output)==lev-4 and (output[1]+output[2])%2==1
            weights=target.setdefault(output,{})
            weights[row]=weights.get(row,0)+coefficient
    return dict(sorted(target.items()))


class GenuineFinalModel(CompactProjectedModel):
    def step(self,lev,compatibility_only=False):
        if not compatibility_only:
            return super().step(lev,False)
        start=time.time()
        C=self.ctx
        row_map=natural_row_map(self,lev)
        forms={m:{} for m in row_map}
        inverted={}
        for m,rows in row_map.items():
            for row,coefficient in rows.items():
                inverted.setdefault(row,[]).append((m,coefficient))
        for (row,c,u),value in self.terms.items():
            for m,coefficient in inverted.get(row,[]):
                mon=(min(c,u),max(c,u))
                forms[m][mon]=forms[m].get(mon,C.constant(0))+self.scalar(value*coefficient)
        for row,c,value in self.linear:
            for m,coefficient in inverted.get(row,[]):
                forms[m][(c,)]=forms[m].get((c,),C.constant(0))+self.scalar(value*coefficient)
        self.eqs.extend(self.evaluate_form({key:v for key,v in form.items() if v})
                        for form in forms.values())
        self.X=[f if self.S.collev[j]<=3 else C.constant(0) for j,f in enumerate(self.X)]
        count=self.eliminate(lev)
        self.compact_context()
        info=dict(level=lev,compatibility_only=True,necessary_final_conditions_only=True,
                  genuine_target_rows=len(row_map),equations=len(self.eqs),
                  active=len({j for f in self.eqs for j,d in enumerate(f.degrees()) if d>0}),
                  substitutions=count,max_degree=max([int(f.total_degree()) for f in self.eqs] or [0]),
                  terms=sum(map(len,self.eqs)),Xterms=sum(map(len,self.X)),
                  seconds=time.time()-start,context_variables=len(self.names))
        self.stats.append(info)
        self.final_necessary_scope=dict(
            exact_operator='Delta(partial_z e_dot + e_br,z)',
            normalization='B0=e_z, chi harmonic; parity (x,y,z)->(x,-y,-z)',
            target_degree=lev-4,target_monomials=list(row_map),
            raw_row_weights=[dict(monomial=m,weights={str(r):v for r,v in rows.items()})
                             for m,rows in row_map.items()],
            status='NECESSARY ONLY; unit implies full nonextension; nonunit does not imply completion',
            retained_lower_equations=True)
        print(json.dumps(info),flush=True)
        return info

    def export(self,stem):
        super().export(stem)
        path=Path(stem+'.json');data=json.loads(path.read_text())
        data['final_condition_scope']=self.final_necessary_scope
        path.write_text(json.dumps(data,indent=2))


def symbol_audit(model,lev):
    """Independent coefficientwise operator-times-symbol zero over Q."""
    row_map=natural_row_map(model,lev)
    cols=[j for j,c in enumerate(model.S.cols) if model.S.collev[j]==lev and model.cm[j]]
    colset=set(cols)
    raw={}
    for (row,c,u),value in model.terms.items():
        if model.S.rowlev[row]!=lev:
            continue
        if c in colset and model.S.collev[u]==1:
            scalar=Fraction([0,model.pars[0],1][model.S.cols[u][2]])
            raw[(row,c)]=raw.get((row,c),Fraction(0))+value*scalar
        if u in colset and model.S.collev[c]==1:
            scalar=int(model.S.R.harmonic_basis()[2][model.S.cols[c][2]]==(0,0,1))
            raw[(row,u)]=raw.get((row,u),Fraction(0))+value*scalar
    for row,c,value in model.linear:
        if model.S.rowlev[row]==lev and c in colset:
            raw[(row,c)]=raw.get((row,c),Fraction(0))+Fraction(value)
    products=[sum(Fraction(v)*raw.get((r,c),Fraction(0)) for r,v in rows.items())
              for rows in row_map.values() for c in cols]
    assert not any(products)
    return dict(field='Q',level=lev,conditions=len(row_map),top_columns=len(cols),
                exact_operator_symbol_products=len(products),all_zero=True,
                max_raw_rows_per_condition=max(map(len,row_map.values()),default=0),
                a=model.pars[0],target_monomials=list(row_map))


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--resume')
    ap.add_argument('--tag',default='restart_genuine')
    ap.add_argument('--audit',action='store_true')
    args=ap.parse_args()
    if args.audit:
        model=GenuineFinalModel(11,['1']*5,['s'],prime=0,localize=['s'])
        result=symbol_audit(model,11)
        Path('swarm/X29/runs/'+args.tag+'_audit.json').write_text(json.dumps(result,indent=2))
        print(json.dumps(result,indent=2));return
    if not args.resume:
        ap.error('--resume exact non-final checkpoint required')
    model,kwargs=GenuineFinalModel.restore(args.resume)
    lev=model.stats[-1]['level']+1
    assert lev==model.L and not model.stats[-1]['compatibility_only']
    model.step(lev,True)
    model.export('swarm/X29/runs/'+args.tag+'_L'+str(lev))


if __name__=='__main__':main()
