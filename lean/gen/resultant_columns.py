"""Check each M164 bivariate resultant at every original grid point.

    swarm/sw run X134 lean/gen/resultant_columns.py
"""
import re
from series_replay import Writer, DATA
from series_windows import parse
from stored_checker_replay import frozen_grid, join_intervals

OPENS = "QS.Cert QS.Cert.BivariateReplay"
ELIM_TERM = re.compile(r"\(Int\.(ofNat|negSucc) \(nat_lit (\d+)\), \[(\d+), (\d+)\]\)")


def inputs(source):
    def operand(name):
        table=parse(re.search(r"^  "+name+r" := (.+)$",source,re.M)[1])
        return [[(v,code%256,code//256%256) for v,code in p] for p in table]
    eliminant=[(int(v) if op=="ofNat" else -1-int(v),int(a),int(b))
               for op,v,a,b in ELIM_TERM.findall(source)]
    return operand("f"),operand("g"),eliminant


def proposal(tables,y):
    def specialize(p):
        dense=[0]*(1+max((a for _,a,_ in p),default=-1))
        for v,a,b in p:
            dense[a]+=v*y**b
        codes=[]
        for v in dense:
            n=2*v if v>=0 else -2*v-1
            codes.append("nat_lit "+str((n<<64) | (n%18446744073709551557) | 1))
        return "["+", ".join(codes)+"]"
    f,g,e=tables
    def family(ps):
        return "["+", ".join(map(specialize,ps))+"]"
    return "("+family(f)+", "+family(g)+", "+specialize(e)+")"


def joined(predicate, intervals):
    # The first parameter of join is the Boolean predicate on grid coordinates.
    return join_intervals("("+predicate+")", intervals)


def columns(writer, mod, group_size=8, width=16):
    source=(DATA/(mod+".lean")).read_text()
    (a,b),_ = frozen_grid(source)
    tables=inputs(source)
    nx,ny = a+1,b+1
    cert = "QS.Cert.Data."+mod+".cert"
    groups=[]
    blocks=[]
    for j in range(1,ny+1,group_size):
        group=mod+"Columns"+str(len(groups))
        groups.append(group)
        data=[]
        proofs=["set_option Elab.async false", "set_option maxRecDepth 32000"]
        stripes=[]
        for y in range(j,min(ny+1,j+group_size)):
            value=f"QS.Cert.Data.{group}.v{y}"
            data.append(f"def v{y} : Column := unpack "+proposal(tables,y))
            proofs.append(f"private theorem c{y} : column {cert} {y} = {value} :=\n"
                          f"  beq_iff_eq.mp (by decide +kernel)")
            pieces=[]
            pred=f"point {cert} {value}"
            for x in range(1,nx+1,width):
                n = min(width,nx+1-x)
                name=f"p{y}x{x}"
                proofs.append(f"private theorem {name} : checks ({pred}) {x} {n} = true := by decide +kernel")
                pieces.append((x,x+n,name))
            name="row"+str(y)
            proofs.append(f"private theorem {name} : checks (goodY {cert} {nx}) {y} 1 = true :=\n"
                          f"  checkedY {cert} {nx} {y} {value} c{y}\n    "+joined(pred,pieces))
            stripes.append((y,y+1,name))
        end=stripes[-1][1]
        pred=f"goodY {cert} {nx}"
        proofs.append(f"theorem block : checks ({pred}) {j} {end-j} = true :=\n  "+joined(pred,stripes))
        writer.write("Data",group,["QS.Lib.CertBivariateReplay","QS.Data."+mod],data,
                     ns="QS.Cert.Data."+group,opens=OPENS)
        writer.write("Proofs",group,["QS.Data."+group],proofs,ns="QS.Cert."+group,opens=OPENS)
        blocks.append((j,end,"QS.Cert."+group+".block"))
    result=mod+"Columns"
    proofs=["set_option maxRecDepth 32000",
            f"private theorem allColumns : checks (goodY {cert} {nx}) 1 {ny} = true :=\n  "
            +joined(f"goodY {cert} {nx}",blocks),
            f"theorem accepted : resHead {cert} = true ∧ ∀ w ∈ resPoints {cert}, resAt {cert} w = true :=\n"
            f"  ⟨by decide +kernel, cover {cert} {a} {b} (by decide +kernel) allColumns⟩"]
    writer.write("Proofs",result,["QS.Proofs."+g for g in groups],proofs,ns="QS.Cert."+result,opens=OPENS)


if __name__=="__main__":
    w=Writer("resultant_columns")
    for name in ["M164RA","M164RB"]:
        columns(w,name)
    w.register()
