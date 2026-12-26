FROM ghcr.io/runshine/flare-ds41-1214-sm89@sha256:845dd260889f8f32e28f42315114665bd5bf8598c6c8dbf62dee53e3d4987b71

USER root
COPY patch_mhc.py /tmp/patch_mhc.py
COPY verify_mhc.py /tmp/verify_mhc.py

# Keep the pinned source and dependencies from the original image. Only the
# SM89-specific tuning predicate is changed; no kernel implementation is changed.
RUN cd /tmp \
    && test "$(git -c safe.directory=/workspace/flashinfer -C /workspace/flashinfer rev-parse HEAD)" = 41340752797f12a52b7647dfd7314d3dbf20d162 \
    && test -z "$(git -c safe.directory=/workspace/flashinfer -C /workspace/flashinfer status --porcelain)" \
    && uv pip install --python /workspace/.venv/bin/python --no-deps 'portalocker==4.4.2' \
    && uv pip check --python /workspace/.venv/bin/python \
    && python /tmp/patch_mhc.py \
    && python /tmp/verify_mhc.py \
    && rm /tmp/patch_mhc.py /tmp/verify_mhc.py

USER flare
