"""Referee: the timing tables of result.md and measurements.md from the jobs' own stdout lines,
cross-checked against the per-run JSON written by bench.py."""
import json, re, sys
from pathlib import Path
out = Path(sys.argv[1])
pat = re.compile(r"^(\S+) ([0-9a-f]{64}) rc (\d+) wall user sys KiB ([\d.]+) ([\d.]+) ([\d.]+) (\d+) import (\S+) tc (\S+) kernel (\S+)$", re.M)
res = {"bench_33812014.txt": "bench/results", "families_33815018.txt": "families/results", "weights_33835183.txt": "weights/weights/results"}
for log, d in res.items():
    print("==", log)
    rows = {m[0]: m for m in pat.findall((out / log).read_text())}
    for name, m in rows.items():
        j = json.loads((out / d / (name + ".json")).read_text())
        same = (abs(j["wall"] - float(m[3])) < 1e-9 and abs(j["user"] - float(m[4])) < 1e-9 and abs(j["sys"] - float(m[5])) < 1e-9
                and j["rss_KiB"] == int(m[6]) and j["sha256"] == m[1] and j["rc"] == 0 and j["ok"])
        tc = j["profile"].get("typeclass inference")
        print(f"  {name:28s} wall {float(m[3]):8.2f} cpu {float(m[4])+float(m[5]):8.2f} tc {tc!s:>8} imp {j['profile'].get('import')!s:>5} rss {int(m[6])/2**20:6.2f} GiB host {j['host']} cpus {j['cpus']} json==log {same}")
    # same host and same cpus within each pair
    for name in rows:
        if name.endswith("-orig"):
            a = json.loads((out / d / (name + ".json")).read_text())
            b = json.loads((out / d / (name[:-5] + "-typed.json")).read_text())
            ok = a["host"] == b["host"] and a["cpus"] == b["cpus"]
            print(f"  pair {name[:-5]:24s} same host+cpus {ok}  wall ratio {a['wall']/b['wall']:6.1f}  cpu ratio {(a['user']+a['sys'])/(b['user']+b['sys']):6.1f}")
