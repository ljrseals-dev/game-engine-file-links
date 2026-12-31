# Asset Intelligence Pipeline

Status: initial implementation / evidence-gated foundation.

This subsystem adds a deterministic, offline-first inventory and provenance layer to Game Engine File Links. It does not download assets, execute converters, extract archives, or claim engine compatibility. It records files already present in a user-controlled staging directory.

## Quick start

```bash
python3 tools/asset_pipeline.py scan ./staging --output ./asset-manifest.json
python3 -m unittest discover -s tests -p 'test_asset_pipeline.py' -v
```

The scanner records SHA-256, byte size, extension, detected signature where known, and a conservative licensing state. License status defaults to `unknown`; no commercial-use permission is inferred.

## Safety boundary

- Read-only scan; no asset mutation.
- No network access.
- No archive extraction or script execution.
- Symlinks are not followed.
- Unknown file signatures and licenses remain explicitly unknown.
- Hashes establish byte identity, not authenticity, ownership, or safety.
- Do not mark a format as engine-compatible without adapter-specific tests.

## 2D/VFX interchange pilot

- [2D/VFX interchange pilot preflight](2D-VFX-INTERCHANGE-PILOT.md) — synthetic signature fixtures and deterministic inventory checks. This is not a decoder or engine adapter; alpha, dimensions, animation timing and target-engine compatibility remain unverified.

## Planned stages

1. Inventory and provenance (this foundation).
2. Schema validation and license policy.
3. Sandboxed format-specific processors.
4. Preview services and UI.
5. Engine adapters with evidence-backed compatibility.

See [asset manifest schema](schemas/asset-manifest.schema.json) and [CRO learning integration](../cro-integration/ASSET-PIPELINE-CRO-CYCLE.md).
