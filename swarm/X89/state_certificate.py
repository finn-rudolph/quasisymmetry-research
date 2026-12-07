"""Two fixed rational graded algebras and their three finite local quotients."""
import json
from qslib import singular

from generators import HERE,chart
from lifts import sources,corrected
from choose_lifts import cover


def run(src):
    v=singular.run("\n".join(src),timeout=180,max_rss_gb=2)
    print(v.summary(),flush=True)
    if not v.ok:
        print(v.error_lines[:4],v.reason)
        raise SystemExit(3)
    return v.values


def main():
    rels=json.loads((HERE/"lifts.json").read_text())
    for pos in ((1,3,5),(1,2,3)):
        bound,fs=sources(pos)
        cs=[corrected(r,bound,fs) for r in rels]
        print("position",pos,"universal syzygy sizes",list(map(len,rels)),flush=True)
        gs=[cover(f) for f in fs+cs]
        names=gs[0].context().names()
        v=run([singular.ring(0,names),singular.ideal(gs,names),
               "ideal G=std(I);",singular.emit("dim","dim(G)"),
               singular.emit("hilb","hilb(G,2)"),singular.emit("basis","size(G)")])
        print("homogeneous corrected algebra",v,flush=True)
        assert int(v["dim"])==1 and sum(map(int,v["hilb"].split(",")))==42
        for centre,n in (("u",4),("v",4),("a",5)):
            loc=chart(fs,centre)
            R=loc[0].context()
            polys=[R.from_dict({m:c for m,c in f.terms() if sum(m)<=n}) for f in loc]
            cmd=[singular.ring(0,R.names(),order="ds"),singular.ideal(polys,R.names()),
                 f"ideal B=I+maxideal({n+1});",singular.emit("r","vdim(std(B))")]
            for j in (1,2,3):
                cmd.append(singular.emit("h"+str(j),f"vdim(std(B+ideal(h^{j})))"))
            v=run(cmd)
            print("centre",centre,"through degree",n,"quotient dimensions",v,flush=True)
            vals=[int(v[k]) for k in ("r","h1","h2","h3")]
            assert vals==([9,2,4,6] if centre=="a" else [17,10,16,17])


if __name__=="__main__":
    main()
