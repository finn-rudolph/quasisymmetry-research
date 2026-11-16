"""Check committed-size bounds and all safe-solver stream hashes in X33."""
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
files = [path for path in HERE.rglob('*') if path.is_file()]
oversized = [(str(path.relative_to(HERE)), path.stat().st_size)
             for path in files if path.stat().st_size >= 2_000_000]
assert not oversized, oversized
reports = []
for path in sorted(HERE.rglob('*.solver.json')):
    manifest = json.loads(path.read_text())
    if 'stream' not in manifest:
        continue
    source = (HERE / manifest['source_manifest']).resolve()
    assert source.is_relative_to(HERE)
    assert hashlib.sha256(source.read_bytes()).hexdigest() == manifest['source_manifest_sha256']
    for part in manifest.get('source_equation_files', []):
        source_part = (source.parent / part['file']).resolve()
        assert source_part.is_relative_to(HERE)
        raw = source_part.read_bytes()
        assert len(raw) == part['bytes']
        assert hashlib.sha256(raw).hexdigest() == part['sha256']
    digest = hashlib.sha256()
    total = 0
    for part in manifest['stream']['parts']:
        target = (path.parent / part['file']).resolve()
        assert target.is_relative_to(HERE)
        raw = target.read_bytes()
        assert len(raw) == part['bytes']
        assert hashlib.sha256(raw).hexdigest() == part['sha256']
        total += len(raw)
        digest.update(raw)
    assert total == manifest['stream']['bytes']
    assert digest.hexdigest() == manifest['stream']['sha256']
    reports.append({'manifest': str(path.relative_to(HERE)), 'bytes': total,
                    'parts': len(manifest['stream']['parts']), 'verified': True})
summary = {'all_files_below_2MB': True, 'files_checked': len(files),
           'largest_file_bytes': max(path.stat().st_size for path in files),
           'all_solver_stream_hashes_verified': True,
           'all_source_manifest_and_equation_hashes_verified': True, 'solver_streams': reports}
(HERE/'runs'/'artifact_audit.json').write_text(json.dumps(summary, indent=2)+'\n')
print('ARTIFACT_AUDIT_PASS', len(files), 'files;', len(reports), 'solver streams', flush=True)
