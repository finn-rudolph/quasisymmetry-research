"""Existing pilot calculations. Even the timing arms prove the common goal."""
from cases import src,rename
from pathlib import Path
from meter import imports
import re


def walk(root,include):
    m={}
    def visit(n):
        if n not in m and include(n):
            t=src(n)
            for i in imports(t):
                visit(i)
            m[n]=t
    visit(root)
    return rename(m)


def match(s,t,rs,r2=None):
    k='Bench0'
    return [('one',{k:t},{k:r2 or rs}),('files',s,{list(s)[-1]:rs})]


def angular(top):
    # The common input already imports Lib.AngularEightMinors via
    # AngularEightJets. Keep that library in the shared prebuild.
    end='Truncated' if top else 'Direct'
    s=src('QS.Lib.AngularEight'+end)
    data='QS.Data.AngularEight'+('Lead' if top else 'Minors')
    coverage=[data,'QS.Lib.AngularEight'+end]
    modules=walk('QS.Lib.AngularEight'+end,lambda x:x in coverage)
    t=s.replace('public import '+data+'\n','')
    # Turn the old documentation of a table into a plain comment. A doc
    # comment cannot be attached to the new scoped set_option command.
    t=t.replace("/-- **The kernel check:**","/- **The kernel check:**").replace(
        "/-- **Kernel check 2:**","/- **Kernel check 2:**")
    lim='set_option maxRecDepth 1000000 in\nset_option maxHeartbeats 240000000 in -- complete Laplace expansion\n'
    if top:
        t=t.replace('theorem tableOk_lead : tableOkH leadFun 8 leadTable leadHints leadDet',
            lim+'theorem tableOk_lead : eqI (detI 8 (fun i j => leadFun i j)) leadDet')
        t=t.replace('det_eq_of_tableOkH (0 : ℚ) leadFun leadTable leadHints leadDet tableOk_lead',
            'det_eq_of_eqI (0 : ℚ) (n := 8) (fun i j => leadFun i j) leadDet tableOk_lead')
        root='topCheck_truncated'
    else:
        t=t.replace('public import QS.Lib.AngularEightMinors\n','')
        t=t.replace('theorem tableOk_rows : tableOkH numFun 8 minorTable minorHints detNum',
            lim+'theorem tableOk_rows : eqI (detI 8 numEntry) detNum')
        t=t.replace('det_eq_of_tableOkH _ numFun minorTable minorHints detNum tableOk_rows',
                    'det_eq_of_eqI _ numEntry detNum tableOk_rows')
        root='det_rowMatrix'
    assert 'eqI (detI 8' in t and 'det_eq_of_eqI ' in t
    return match(modules,t,['QS.AngularEight.'+root])


def row3():
    split=walk('QS.Lib.PressureInputRow3',lambda s:
               s.startswith(('QS.Lib.PressureInputRow3','QS.Data.PressureInputRow3')))
    mono=Path('../swarm/M209/bench/lean/Mono.lean').read_text()
    ns='QS.PressureInput.'
    return match(split,mono,[ns+p+'_input' for p in ['c32','q3']],
                 [ns+'M209Mono.'+p+'_mono' for p in ['c32','q3']])


def row4():
    split=walk('QS.Lib.PressureQuarticKeyChecks',lambda s:
               s.startswith(('QS.Lib.PressureQuartic','QS.Data.PressureQuartic'))
               and s!='QS.Lib.PressureQuarticChainU')
    direct=Path(__file__).with_name('C43.lean').read_text()
    stmt=r'theorem c43_identified_keys : (.+?) :='
    assert re.search(stmt,direct,re.S)[1]==re.search(stmt,list(split.values())[-1],re.S)[1]
    return match(split,direct,['QS.PressureQuartic.c43_identified_keys'])


def links():
    # Workstation smoke test of the applications only. Supply reductions as
    # parameters, no dummy proof and no term admitted. Never a timing arm.
    r={}
    for key,vs in [('top',angular(True)),('full',angular(False)),('four',row4())]:
        s=vs[0][1]['Bench0']
        n='x240Check' if key=='four' else 'tableOk_lead' if key=='top' else 'tableOk_rows'
        pat='set_option maxRecDepth 1000000 in\\nset_option maxHeartbeats 240000000 in[^\\n]*\\ntheorem '+n+' : (.*? = true) := by\\s+decide \\+kernel'
        s,count=re.subn(pat,r'variable ('+n+r' : \1)\ninclude '+n,s)
        assert count==1
        s=s.replace('/-- **The kernel check:**','/- **The kernel check:**').replace('/-- **Kernel check 2:**','/- **Kernel check 2:**')
        if key in ("top","full"):
            goal="det_lead" if key=="top" else "det_numMatrix"
            start=s.index("theorem "+goal+" :")
            s=s[:s.index("variable ("+n+" :")]+s[s.index("variable ("+n+" :"):].split("\n\n")[0]+"\n"+s[start:].split("\n\n")[0]+"\n"
            vs[0][2]["Bench0"]=["QS.AngularEight."+goal]
        r[key]=[('link',{'Bench0':s},vs[0][2])]
    return r

def syntax():
    # Test through the option and declaration on a small hypothesis, with
    # the rest intact up to this point. Never used for measurements.
    r={}
    for name,top in [("lead",True),("det",False)]:
        d,old=angular(top)
        s=d[1]["Bench0"]
        tgt="tableOk_lead" if top else "tableOk_rows"
        pre,post=s.split("theorem "+tgt+" : ")
        pred=post.split(" := by decide +kernel")[0]
        assert pred.endswith(" = true")
        header=pre+f"theorem {tgt} (h : {pred}) : {pred} := h\n"
        r[name]=[("syntax",{"Bench0":header},{"Bench0":["QS.AngularEight."+tgt]}),old]
    return r
