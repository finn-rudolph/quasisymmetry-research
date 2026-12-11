import sys, json
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
import own_fan as of
data = json.loads((of.HERE / "indep_groups.json").read_text())
res, lines = of.run("Z", ["F", "G", "S"], data)
above = [r for r in res if r[1][1] - r[1][0] - 2 > 0]
below = [r for r in res if r[1][1] - r[1][0] - 2 <= 0]
print("NO_DL", of.NO_DL, "cells with q>b+2:", len(above), "excluded among them:", sum(r[5]=="excluded" for r in above))
print("cells with q<=b+2:", len(below), "surviving among them:", [(r[0], r[1]) for r in below if r[5] != "excluded"])
