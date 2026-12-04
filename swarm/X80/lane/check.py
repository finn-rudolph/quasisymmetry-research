"""Run the exact Singular checks referenced in result.md."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parent
CHECKS = {
    "axis_geometry.sing": "Axis-geometry cubic checked.",
    "axis_contact.sing": "Single-point strain test checked.",
    "axis_curvature.sing": "Curvature differential-field identities checked.",
    "axis_angle.sing": "Fixed-angle axis identities checked.",
    "axis_profile_weights.sing": "Profile substitution weights checked.",
    "torsion_profile.sing": "Algebraic torsion profile identities checked.",
    "axis_constant_beta.sing": "Constant mixed normal Hessian checked.",
    "axis_beta_seed.sing": "Variable mixed normal Hessian seed checked.",
    "axis_magnitude.sing": "Quadrupole magnitude identity checked.",
    "axis_dimension.sing": "Axial dimension bound checked.",
    "axis_hessian_field.sing": "Fields of normal Hessian projections checked.",
    "axis_diagonal_hessian.sing": "Vanishing diagonal normal Hessian checked.",
    "axis_equal_torsion.sing": "Exceptional torsion law checked.",
    "axis_slope.sing": "Profile speed equations checked.",
    "axis_slope_series.sing": "Algebraic slope classification checked.",
    "torsion_large_speed.sing": "Torsion field large-speed face checked.",
    "torsion_large_slope.sing": "Torsion field large-slope face checked.",
    "axis_torsion_branch.sing": "Torsion branch exponents checked.",
    "axis_projection.sing": "Differential fields of linear projections checked.",
    "helical_check.sing": "Independent helical field checked.",
}

def verify(filename, expected, options=()):
    result = subprocess.run(
        ["Singular", "-q", *options, filename], cwd=ROOT, text=True,
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=False,
    )
    if result.returncode or result.stdout.strip() != expected:
        raise SystemExit(f"{filename} failed\n{result.stdout}")


def check_angles(interval):
    start, end = interval
    verify("axis_hessian_angle.sing", "Fixed normal Hessian directions checked.",
           [f"--execute=int aaStart={start};int aaEnd={end};"])


def check_fibers(interval):
    start, end = interval
    verify("axis_shape.sing", "Shape equation fibers checked.",
           [f"--execute=int qStart={start};int qEnd={end};"])


for filename, expected in CHECKS.items():
    verify(filename, expected)
    print(expected, flush=True)

with ThreadPoolExecutor(max_workers=3) as executor:
    list(executor.map(check_angles, [(0, 100), (101, 200), (201, 300)]))
    print("Fixed normal Hessian directions checked.", flush=True)
    list(executor.map(check_fibers, [(0, 287), (288, 575), (576, 864)]))
print("Shape equation fibers checked.", flush=True)
