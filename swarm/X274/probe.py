"""Produce small same-input cost probes in lean-pressure/scratch.
Run at the repo root with SW_MEM_GB=3 swarm/sw run X274 swarm/X274/probe.py.
The cell residues for the probe are unchecked Python inputs. The probes
measure only the part of the proof after forming the cells.
"""
from pathlib import Path
import sys
sys.path.insert(0,"lean-pressure/gen")
from clock_profile import problem, red

path = Path("lean-pressure/scratch")
path.mkdir(exist_ok=True)
data = Path("lean-pressure/QS/Data/ClockSylvesterTests.lean").read_text()
section = data[data.index("def fastData"):data.index("-- Each minor")]
mat,_=problem(3)
cols = 0
rows=[]
for row in mat:
    cells=[]
    for cell in row:
        cols+=len(cell)
        cells.append("["+",".join(f"({i},{j},{red(c)})" for (i,j),c in sorted(cell.items()))+"]")
    rows.append("["+",\n    ".join(cells)+"]")
print("cell terms", cols)
traces = ",\n   ".join(rows)
shared = f"""module
import QS.Lib.ClockSylvesterChecks
open QS.ClockProfile QS.ClockProfile.Kind QS.ClockProfile.Modular
noncomputable section
set_option maxRecDepth 32768
{section}

abbrev L := List (ℕ × ℕ × ℕ)
def rows : List (List L) := [
   {traces}]

def evalCell (x y : ℕ) (l : L) :=
  (l.foldr (fun t a => t.2.2 * x^t.1 * y^t.2.1 + a) 0) % fast.prime

def trial (x y : ℕ) :=
  let v := value fast.prime y (Modular.specialize fast.prime x fastData.f)
  let a := (rows.take 20).map fun row => row.map (evalCell x y)
  confirms fast.prime v (detLoop fast.prime 20 1 1 a)
"""
def test(name, proposition):
    (path / ("X274"+name+".lean")).write_text(shared+f"""
-- Measure the indicated part of the complete modular grid.
set_option maxHeartbeats 1000000000 in
example : {proposition} = true := by decide +kernel
end
""")
test("Baseline", "true")
test("One", "trial 1 1")
test("Row", "allThrough 25 (trial 1)")
test("Res", "allThrough 25 (fast.resultPoint 25 25 fastData.f fastData.h fastData.P)")
test("Minor", "allThrough 37 fun x => allThrough 25 (trial x)".replace("fun x =>", "(fun x =>")+")")
test("Result", "fast.resultTest 25 25 1248 fastData.f fastData.h fastData.P")
test("Gcd", "fast.lastTest fastData.P fastData.Q")
