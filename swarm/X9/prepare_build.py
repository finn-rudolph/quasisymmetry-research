"""Prepare and check the report copy; run only through swarm/sw run X9."""

import hashlib
import json
from pathlib import Path
import re


ROOT = Path(__file__).resolve().parents[2]
LANE = ROOT / "swarm/X9"
report_path = ROOT / "reports/quasisymmetry.tex"
referee_path = ROOT / "swarm/ORCH/referee_round3.md"
section_path = LANE / "round3_section.tex"
report = report_path.read_text()
referee = referee_path.read_text()
section = section_path.read_text()
marker = r"\section{Files}"
assert report.count(marker) == 1, "Expected one insertion point"
assert r"\label{sec:round3}" not in report, "Round 3 already merged; review before rebuilding"
assert 150 <= len(section.splitlines()) <= 250, "Mission length range"
assert section.count(r"\subsection{") == 5
for lane in ("X1", "X7", "X8"):
    assert section.count(f"% TODO {lane}") == 1
for lane in [*(f"M{i}" for i in range(1, 17)), *(f"X{i}" for i in range(2, 7))]:
    assert re.search(rf"\b{lane}\b", section), f"Missing lane {lane}"
assert not re.search(r"\\(?:input|include|includegraphics|bibliography)\b", report), (
    "New external dependency: copy it before compiling"
)

combined = report.replace(marker, section.rstrip() + "\n\n" + marker)
labels = re.findall(r"\\label\{([^}]+)\}", combined)
refs = re.findall(r"\\(?:ref|eqref|pageref)\{([^}]+)\}", combined)
assert len(labels) == len(set(labels)), "Duplicate labels"
assert not (set(refs) - set(labels)), f"Undefined labels: {set(refs) - set(labels)}"

build = LANE / "build"
runs = LANE / "runs"
build.mkdir(exist_ok=True)
runs.mkdir(exist_ok=True)
(build / "quasisymmetry.tex").write_text(combined)
summary = {
    "report_lines_before_insertion": len(report.splitlines()),
    "referee_lines": len(referee.splitlines()),
    "section_lines": len(section.splitlines()),
    "section_start_line_in_build": report[:report.index(marker)].count("\n") + 1,
    "subsections": 5,
    "running_lane_todos": ["X1", "X7", "X8"],
    "undefined_static_references": [],
    "duplicate_labels": [],
    "sha256": {
        str(path.relative_to(ROOT)): hashlib.sha256(path.read_bytes()).hexdigest()
        for path in (report_path, referee_path, section_path)
    },
}
(runs / "build_manifest.json").write_text(json.dumps(summary, indent=2) + "\n")
print(json.dumps(summary, indent=2))
print("Prepared swarm/X9/build/quasisymmetry.tex; static checks PASS")
