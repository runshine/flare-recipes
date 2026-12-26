from pathlib import Path

path = Path('/workspace/flashinfer/flashinfer/experimental/b12x/norm/mhc/_tuning.py')
source = path.read_text(encoding='utf-8')
old = '''            and not _is_sm121(device)
            and mhc_wave_align_enabled(query, device)
        ):
            return p["fused_tile_m"] == 64'''
new = '''            and not _is_sm121(device)
            and not ada
            and mhc_wave_align_enabled(query, device)
        ):
            return p["fused_tile_m"] == 64'''
if source.count(old) != 1:
    raise SystemExit('Expected exactly one matching fused prefill predicate')
path.write_text(source.replace(old, new, 1), encoding='utf-8')
