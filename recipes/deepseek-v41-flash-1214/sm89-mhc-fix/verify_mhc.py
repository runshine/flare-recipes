from b12x.norm.mhc import _tuning
from b12x.preparation import DeviceIdentity, FrozenMapping

q = _tuning.MhcQuery(
    dtype='bfloat16', max_tokens=1024, hidden_size=5120, split_k=80,
    operation='post_pre', has_norm_weight=True, lagged_mix=True,
    rms_eps=1e-20, norm_eps=1e-20, smem_limit=100 << 10,
    controls=FrozenMapping({'B12X_AUTOTUNE_EFFORT': 'default'}),
)

for sms in (114, 128, 142):
    device = DeviceIdentity('nvidia', (8, 9), sms, 'synthetic SM89')
    cfg = _tuning.TUNING.configure(q, device=device)
    candidates = list(_tuning.TUNING.iterate(cfg))
    fused = [config for _, config in candidates if config.backend == 'tf32_fused']
    assert fused, f'No fused candidates for {sms} SMs'
    assert {config.projection_tile_m for config in fused} <= {16, 32}
    print(f'SM89 {sms} SMs: {len(candidates)} candidates, {len(fused)} fused')

print('SM89 mHC candidate regression checks passed')
