"""Verify the completed paired transcripts and the proof bundle's local references."""
from pathlib import Path
import re


base=Path(__file__).resolve().parent
pairs=[
    ("static_equal_review","static_equal_lane"),("static_moments_review","static_moments_lane"),
    ("lower_bound_review","lower_bound_lane"),("short_symbols_review","short_symbols_lane"),
    ("tie_next_review","tie_next_lane"),("first_cubic","first_cubic_lane"),
    ("first_points_review","first_points_lane"),("first_exceptional_review","first_exceptional_lane"),
    ("first_exceptional_transverse","first_exceptional_transverse_lane"),
    ("origin_angular","origin_angular_lane"),("zero_transverse_review","zero_transverse_lane"),
    ("zero_transverse_reflected_review","zero_transverse_reflected_lane"),
    ("second_transverse_review","second_transverse_lane"),("ordinary_scalars_review","ordinary_scalars_lane"),
    ("ordinary_witness","ordinary_witness_lane"),("minor_rur_r","minor_rur_lane"),
    ("minor_field_exact","minor_field_lane")]
for a,b in pairs:
    data=(base/(a+".txt")).read_bytes()
    assert data.splitlines()[-1]==b"complete" and data==(base/(b+".txt")).read_bytes(),(a,b)
    print(a,b,"complete and byte-identical")
for name in ("result.md","ordinary.md","finite.md","lower.md","equal.md"):
    refs=re.findall(r"\]\(([^\s)]+)\)",(base/name).read_text())
    assert all((base/x).is_file() for x in refs),(name,refs)
    print(name,len(refs),"references resolved")
assert all(p.stat().st_size<2_000_000 for p in base.iterdir() if p.is_file())
print("complete")
