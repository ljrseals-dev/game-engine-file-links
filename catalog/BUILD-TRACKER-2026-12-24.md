# Repository Expansion Build Tracker — 2026-12-24

**Catalog branch:** `catalog/external-repository-expansion-2026-12`  
**Execution mode:** audit-first, separate draft work-order PRs, no mass import  
**Status:** work orders created; implementation builds have NOT started.

## Current work-order PRs

| Scope | Target | Work order | Draft PR | Commit |
|---|---|---|---|---|
| Security | Cryptnode | `WO-SEC-01` Syft/Grype offline SBOM and vulnerability evidence | https://github.com/ljrseals-dev/Cryptnode/pull/30 | `c1b895dc3b0e019ae5d22e73b60c7d337f344fb6` |
| Rendering | Game-Asset-Pipeline | `WO-RENDER-01` host-side meshoptimizer evaluation | https://github.com/ljrseals-dev/Game-Asset-Pipeline/pull/1 | `a99044d521fae24b97eff4b9bce211881b8fd4a9` |
| Audio | HarmoniaCodec | `WO-AUDIO-01` optional libsamplerate adapter | https://github.com/ljrseals-dev/HarmoniaCodec/pull/2 | `65793b0d8bbf382e8cbba7c9d4761dfc9e55a1cd` |
| Video | video-maker | `WO-MEDIA-01` optional LGPL-only FFmpeg profile | https://github.com/ljrseals-dev/video-maker/pull/27 | `36c49e750dc47b3f0840c41519a101050c517df2` |
| Data | Pre-internet | `WO-DATA-01` optional offline DuckDB analytics | https://github.com/ljrseals-dev/Pre-internet/pull/6 | `77c0bf018ecf375d42798d3ebe96d0fb1ccfee39` |

All five PRs contain documentation-only work orders. No external source, binary, dependency manifest or runtime code was imported. These PRs are draft and await review.

## Additional scope decisions

### AI — HOLD / separate benchmark only

Inspected `offline-llm-cpp/README.md`: it defines a dependency-free C++17 inference engine with its own OLLM format, offline build/test harness, and documented platform verification gaps. `llama.cpp` is MIT-licensed and supports a broad CPU/backend build matrix, but replacing or linking it into this project would undermine the current independence and custom-format contract. Do not add it as a dependency. If useful, create a separate comparative benchmark using isolated binaries and explicitly licensed model artifacts; this needs a separate target decision and source-level audit.

### Embedded — no new runtime dependency approved

Inspected `dc-sdk/README.md`: Dreamcast runtime is SH-4 + KallistiOS and shared engine interfaces are C++17. No candidate in this pass has demonstrated SH-4/KOS compatibility. meshoptimizer remains a host-side asset preprocessing candidate only, as defined in WO-RENDER-01. No x86, SIMD, GPU, Linux, or desktop-only library may enter the SH-4 runtime without a separate cross-build and hardware acceptance result. KOS submodule state and missing engine/docs gitlinks remain independent issues; no submodule was changed.

## Evidence gathered

- Cryptnode: `README.md`, `package.json`, `docs/audit/FOUNDATION_COMPLETION_03.md`, `LICENSE`. README documents Node 22 build/typecheck and 18 tests in CI run 51506673224, while noting a current retained SBOM is not established and several architecture milestones remain incomplete.
- Game-Asset-Pipeline: `README.md`, `environment.yml`, `src/occt_export.py`, `LICENSE`. Python 3.12 / pythonocc-core 8.0.1.2; existing GLB writer is direct and does not currently show meshoptimizer integration.
- HarmoniaCodec: `README.md`, `LICENSE`. README explicitly distinguishes round-trip plumbing from codec quality; model training/serialization and measured competitor quality remain open.
- video-maker: `README.md`, `LICENSE`. C++17 CPU path with optional FFmpeg/OpenEXR/JPEG XL compile-time adapters.
- Pre-internet: `README.md`, `LICENSE`. Metadata-first historical corpus; source material retains independent rights.
- offline-llm-cpp: `README.md`. Independent dependency-free C++17 inference engine with explicit offline and cross-platform evidence gaps.
- dc-sdk: `README.md`. SH-4/KOS separation and deployment verification policy.

## External upstream evidence

- meshoptimizer: MIT; C/C++ source and CMake build support; v1.3 release page: https://github.com/zeux/meshoptimizer and https://github.com/zeux/meshoptimizer/releases/tag/v1.3
- Syft: CycloneDX/SPDX SBOM generation: https://github.com/anchore/syft
- Grype: SBOM/filesystem vulnerability scanning; offline scanning after database acquisition: https://github.com/anchore/grype and https://anchore.com/grype/
- libsamplerate 0.2.2: BSD-2-Clause, signed release: https://github.com/libsndfile/libsamplerate/releases/tag/0.2.2
- FFmpeg: LGPL-2.1-or-later baseline; optional GPL components require explicit build options and alter licensing: https://github.com/FFmpeg/FFmpeg/blob/master/LICENSE.md
- DuckDB: MIT: https://duckdb.org/faq
- llama.cpp: build/backend options: https://github.com/ggml-org/llama.cpp/blob/master/docs/build.md

## Execution status

| Activity | Status |
|---|---|
| Repository search inventory | Search-index discovery; complete authenticated census not yet reconciled |
| Destination source inspection | Focused README/license/build/exporter inspection for listed targets |
| External license/maintenance review | Repository metadata and upstream docs reviewed; full per-file/license scan pending |
| Source clone and dependency tree review | NOT RUN |
| SBOM generation | NOT RUN |
| Vulnerability scan | NOT RUN |
| External build from pinned source | NOT RUN |
| Offline tests | NOT RUN |
| Benchmarks | NOT RUN |
| Target hardware tests | NOT RUN |
| Integration code | NOT WRITTEN |
| Draft work-order PRs | 5 created |

## Next gated sequence

1. Review and accept/reject the five work-order PRs.
2. Execute WO-SEC-01 first because it establishes SBOM/provenance evidence needed for subsequent integrations.
3. Execute WO-RENDER-01 as a separate host-only asset-pipeline integration.
4. Execute audio, media and data work orders in isolated PRs after their dependency/license pins are approved.
5. Keep AI and embedded decisions on hold until a distinct target boundary and measurable need are approved.
6. For every implementation PR, record branch/base/head SHA, pinned upstream SHA and archive/binary hash, license/SBOM, exact build/test commands, CI run IDs, benchmarks and `NOT RUN` items. Never merge with red or missing required CI.


## 2026-12-24 user-approved candidate reconciliation

The user supplied the complete approved candidate shortlist in the conversation. The catalog now records those candidates as approved for inclusion/evaluation. This does not waive source-level gates or authorize dependency imports.

### Additional isolated work orders to prepare after the current five

| Work order | Destination | Scope | Gate |
|---|---|---|---|
| WO-PHYS-01 | `game-engine-files` | Jolt feasibility and optional adapter; deterministic collision tests, memory/threading limits, C++17 compatibility | No engine replacement; no Dreamcast target assumption |
| WO-TEX-01 | `procedural-material` / `Game-Asset-Pipeline` | KTX + Basis Universal + libavif format, license and deterministic export matrix | Exclude restricted KTX ETC decoder; per-component license/SBOM |
| WO-LLM-BENCH-01 | `offline-llm-cpp` | Isolated llama.cpp comparison using pinned, rights-cleared models and identical benchmark prompts | Do not link or replace the custom OLLM engine |
| WO-SPEECH-01 | `video-maker` / `5-Senses-Video-Analyst` | whisper.cpp offline transcription evaluation | Model weights independently licensed and hashed |
| WO-CINEMA-01 | `engine-cinema` / `modern-cinema` | OpenEXR/OpenColorIO and optional Embree/OSPRay reference-render pipeline | Optional adapters; no mandatory desktop dependency |
| WO-RESEARCH-01 | `game-engine-docs` | Technical reference matrix for Spartan, MoravaEngine, RayEngine and renew | Research-only until license, maintenance and source review |
| WO-EMBED-01 | `dc-sdk` | Host-only deterministic mesh/texture asset preprocessing | KOS/SH-4 runtime remains unchanged absent cross-build and hardware evidence |

### Current execution boundary
- User-approved catalog candidates: recorded.
- Existing five destination work-order PRs: still draft; documentation-only.
- New work orders above: planned, not yet opened as destination PRs.
- Implementation code, vendored source, package manifests and submodules: NOT WRITTEN / NOT ADDED.
- External clone/build, SBOM, vulnerability scan, fuzzing, offline tests and benchmarks: NOT RUN.
- No PR merged; no destination repository modified by this reconciliation.
- Next implementation candidate remains WO-RENDER-01 host-side meshoptimizer, after its draft work order is reviewed and the source is pinned/audited.
