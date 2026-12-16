"""Source census, no evaluation or regeneration. Run in the repository root."""
import hashlib, re, subprocess, tarfile
from collections import defaultdict
from pathlib import Path

base = "4bcb1c657e858f3abb777c834040192eec6b5be3"
half = "54830432b243ebbfb0060cfe10508890216a7c57"
end = "be732a73c6b9fa0e4a48f8b399a1a42fbe265faf"
pr = "lean-pressure/QS/Proofs/"
lib = "lean-pressure/QS/Lib/"
data = "lean-pressure/QS/Data/"
groups = defaultdict(dict)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def archive(r, *paths):
    with subprocess.Popen(["git", "archive", r, *paths], stdout=subprocess.PIPE) as proc:
        with tarfile.open(fileobj=proc.stdout, mode="r|") as t:
            for f in t:
                if f.isfile():
                    yield f.name, t.extractfile(f).read()
    assert proc.returncode == 0


def cited(r, file, prefix=""):
    src = subprocess.check_output(["git","show",r+":swarm/"+file]).decode()
    return {prefix+f:h for h,f in re.findall(r"^([0-9a-f]{64}) +([^ \n]+\.lean)$",src,re.M)}


def put(grp,p,b):
    assert p not in groups[grp]
    groups[grp][p] = (sha(b),len(b))


def digest(grp):
    return sha("".join(h+"  "+p+"\n" for p,(h,_) in sorted(grp.items())).encode())


def check(grp, files):
    assert {p:h for p,(h,_) in groups[grp].items()} == files


def totals(grp,n,size):
    d = groups[grp]
    assert (len(d),sum(s for _,s in d.values()))==(n,size),grp


x209 = cited(base,"X209/generated.txt")
x190 = cited(base,"X190/generated.sha256",pr)
x226 = cited(base,"X226/checks.txt")
x225 = cited(half,"X225/generated.txt")
proofs = library = 0
mixed = {}
ranges = {}
part = []
for p,b in archive(base,pr,lib,data,"lean-pressure/gen"):
    f = Path(p).stem
    if p.startswith("lean-pressure/gen/"):
        put("gen",p,b)
        continue
    if not p.endswith(".lean"):
        continue
    if f.startswith("MixedArc"):
        mixed[p]=(sha(b),len(b))
    if p.startswith(data):
        k = next(k for k in ("AngularEight","PressureInputRow3","PressureQuarticKey",
                 "PressureQuartic","RankMixedRow","RowLift") if f.startswith(k))
        put("Data."+k,p,b)
    elif p.startswith(lib):
        library+=1
        if re.fullmatch(r"RowLift(Rates|Steps\w+|Row[CMN])",f):
            put("Lib.RowLift",p,b)
        if re.fullmatch(r"RankRows(Coeff(3|31|4)|Ring3(1)?Elem|Src[34]b?)",f):
            put("Lib.M245",p,b)
        if re.fullmatch(r"ParticularAlg(Band[CM]|SlopeData)",f):
            put("Lib.X199",p,b)
    elif p.startswith(pr):
        proofs+=1
        if p in x209:
            put("Proofs.X209",p,b)
            name = f.removeprefix("QuarticRigidity")
            if b"cover (Tables.join" in b: ranges[name]=1
            if re.search(r"Part\d+$",name): part.append(name)
        if p in x190: put("Proofs.X190",p,b)
        for tag in ("X201","X204","X226"):
            if ("swarm/"+tag+"/").encode() in b: put("Proofs."+tag,p,b)
        if f in ("AlgSignedLimit"+k for k in ("Roots","Diff","Matrix","Rank")):
            put("Proofs.X222",p,b)
        if f in ("RankMixedLowThree","RankMixedLowThreeOne","RankMixedLowSlice"):
            put("Proofs.M245",p,b)
        if f in ["MomentFieldState","RankMixedFourSliceJets","RankSliceRows"]:
            put("Proofs.mixed",p,b)
for p,b in archive(half,pr):
    if p in x225: put("Proofs.X225",p,b)
    elif "QuarticRigidityHalfSplit" in p: put("Proofs.X225-hand",p,b)
    elif p in x209 and sha(b)!=x209[p]: put("X209.changed-at-X225",p,b)
for p,b in archive(end,pr):
    if b"swarm/X227/rows.py" in b: put("Proofs.X227",p,b)
for tag,m in (("X209",x209),("X225",x225),("X226",x226),("X190",x190)):
    check("Proofs."+tag,m)
x204_hash=sha("".join(h+" "+Path(p).name+"\n" for p,(h,_) in sorted(groups["Proofs.X204"].items())).encode())
assert x204_hash=="c1606f1d08f950c289e6f16b81ba42c6bd3c4fec3bfae667d97d857888fc89ad"
assert digest(mixed)=="d8ac7107533ee52278baa7b0f7f84afc071ba9657baa9afa6574cdbedc7920b2"
for tag,n,size in (("X209",322,74328538),("X225",69,79065340),("X204",141,5447342),
    ("X201",40,524433),("X227",142,9062386),("X226",21,1622985),
    ("X190",12,428294),("X222",4,37442),("M245",3,66233)):
    totals("Proofs."+tag,n,size)
print("Base",base,"Proofs",proofs,"Lib",library)
print("X225",half)
print("X227",end)
print("X204 filename digest",x204_hash)
print(len(mixed),"MixedArc digest",digest(mixed))
print("Family files bytes SHA256(sha256sum lines sorted by path)")
for name,g in sorted(groups.items()):
    print(name,len(g),sum(size for _,size in g.values()),digest(g))
print("X209 parts including last range in each final file")
for p in part:
    k = p.split("Part")[0]
    if k not in ranges: print("independent derivatives" if k=="HalfLong" else "unjoined",p)
    else: ranges[k]+=1
for k,n in sorted(ranges.items()): print(k,n)
print("Source details. Family, original sha256, byte count, path.")
for name,g in sorted(groups.items()):
    for p,(h,s) in sorted(g.items()):
        print(name,h,s,p)
