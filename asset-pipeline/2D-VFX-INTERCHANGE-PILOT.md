# 2D/VFX Interchange Pilot — Inventory Preflight

**Status:** implemented preflight tests; format decoding and engine interchange remain NOT IMPLEMENTED.

## Purpose

Establish a small, repeatable acceptance boundary before adding image decoders, converters, preview services or engine adapters. This pilot exercises only the existing offline inventory scanner against synthetic signature fixtures.

## Included

- Three lexically numbered PNG-signature fixtures (`smoke_0001.png` through `smoke_0003.png`) verify stable path ordering.
- SHA-256 values are checked against the exact source bytes.
- Source files are hashed before and after inventory to verify the scanner did not alter them.
- License state must remain `unknown`.
- Engine compatibility must remain `not_assessed`.
- Network, extraction, code-execution and source-mutation policy flags must remain false.
- A GIF-signature fixture confirms conservative media classification only; it explicitly verifies that the scanner does not claim frame counts or timing metadata.

These are deliberately synthetic signature fixtures, **not** fully decoded or redistributable image assets. The tests do not prove PNG/GIF validity, alpha correctness, dimensions, color space, frame order inside an animation, frame timing, rendering fidelity or target-engine import behavior.

## Run

From the repository root:

```bash
python3 -m unittest discover -s tests -p 'test_asset_pipeline.py' -v
```

The existing workflow `.github/workflows/asset-pipeline.yml` runs this standard-library test suite on relevant pushes and pull requests.

## Acceptance gates for the next implementation stage

Do not promote a format adapter until it has:

1. Rights-cleared, immutable test fixtures and recorded SHA-256 digests.
2. A pinned decoder/converter version and complete license/dependency review.
3. PNG validation for dimensions, color type/alpha, bit depth and malformed/truncated input.
4. GIF or flipbook validation for frame order, dimensions, disposal behavior and per-frame timing.
5. Color-space and alpha-preservation checks across export/import.
6. Repeated-run determinism checks and explicit failure cases.
7. A sandboxed processing boundary with no network by default and no writes outside a designated output directory.
8. Target-specific import/export tests for each engine/runtime; desktop/browser success does not establish Unrealistic Engine or Dreamcast/KallistiOS/SH-4 compatibility.

## Explicit exclusions

- No external tools, dependencies, repositories, installers, models or MCP servers are installed or executed.
- No model weights or datasets are downloaded.
- No Hunyuan3D-2, AssetFurnace, UniRig or editor MCP workflow is enabled.
- No source assets are imported, converted or modified.
- No commercial rights or production compatibility are inferred from a hash or signature match.

## Evidence record

- Implementation: synthetic signature inventory preflight tests added to `tests/test_asset_pipeline.py`.
- Runtime execution in this work session: **NOT RUN**.
- GitHub Actions result for the new commit: **pending / not yet observed**.
- Full format decoding, alpha/dimension/timing validation and engine integration: **NOT IMPLEMENTED**.
- Legal review and rights clearance: **NOT RUN**.
