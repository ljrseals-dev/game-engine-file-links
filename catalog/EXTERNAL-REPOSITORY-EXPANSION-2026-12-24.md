# ljrseals-dev External Repository Expansion Catalog

**Catalog date:** 2026-12-24  
**Catalog repository:** [game-engine-file-links](https://github.com/ljrseals-dev/game-engine-file-links)  
**Catalog branch:** `catalog/external-repository-expansion-2026-12`  
**Scope:** rendering, AI, security, audio, video, embedded, data  
**Policy:** catalog and evidence only; no upstream source import, no mass vendoring, and no modification of destination repositories in this phase.

## 1. Executive decision

This is a curated discovery catalog, not an approval to import code. A candidate is approved only for the stated evaluation/integration boundary. Before implementation, pin a release or commit, inspect the complete license and bundled third-party notices, generate an SBOM, scan dependencies, review build scripts and network behavior, and run the destination repository's tests.

**Inventory result:** GitHub repository search `org:ljrseals-dev` returned 413 result entries across five pages (100 + 100 + 100 + 100 + 13). The deduplicated name inventory below contains 413 unique repository names. This is a search-index inventory, not a claim that every private, archived, unindexed, or permission-restricted repository was exhaustively enumerated. Search metadata did not provide full descriptions for every result. Re-run the query and reconcile with the authenticated repository API before treating this as a compliance-grade census.

## 2. Adoption gates

| Gate | Required evidence | Failure disposition |
|---|---|---|
| Identity/provenance | Canonical upstream, owner, release/tag, immutable commit SHA, signed tag/commit where available | Reject unverified mirrors/forks |
| License | Root and per-file licensing, submodules, generated code, assets, patents, model/data terms | Hold if ambiguous or incompatible |
| Maintenance | Recent commits/releases, maintainer activity, issue/security response, release cadence | Research-only or reject |
| Build/platform | Supported compilers, CMake/build system, target architectures, dependencies, cross-build results | Adapter-only or reject target |
| Security | SECURITY.md, advisories, dependency scan, SBOM, fuzzing, static analysis, supply-chain provenance | Hold until reviewed |
| Offline behavior | No mandatory telemetry, remote runtime services, unpinned downloads, or network-required tests | Reject for offline targets unless optionalized |
| Fit | Measurable capability not already adequately provided in ljrseals-dev | Reject duplication |
| Acceptance | Reproducible build, tests, benchmark, rollback plan, owner approval | No merge |

Scoring is qualitative: **A = evaluate for integration**, **B = useful optional subsystem**, **R = research/reference only**, **H = hold pending license/security/maintenance review**. No candidate has been source-audited or built in this catalog phase.

## 3. Candidate catalog

### 3.1 Rendering, geometry, materials and game technology

| Upstream | License / evidence | Fit and target | Decision |
|---|---|---|---|
| [zeux/meshoptimizer](https://github.com/zeux/meshoptimizer) | MIT; upstream README and LICENSE; release v1.3 observed | C/C++ mesh indexing, simplification, compression and remeshing. Evaluate in `game-engine-files`, `Game-Asset-Pipeline`, `procedural-material`. CPU library; portable source build. | **A** |
| [jrouwe/JoltPhysics](https://github.com/jrouwe/JoltPhysics) | MIT; upstream repository states MIT and documents Windows/macOS/Linux sample/test support | C++ rigid-body physics. Evaluate behind optional adapter in `game-engine-files`, `Fight-Game`, `BlackoutStreet-Hammer`. Not a Dreamcast default; benchmark memory/threading and compiler compatibility. | **A** |
| [RenderKit/embree](https://github.com/RenderKit/embree) | Apache-2.0; verify all bundled dependency notices; v4.4.1 release observed | CPU ray tracing for offline/reference rendering in `game-engine-files`, `engine-cinema`, `modern-cinema`. ISA-specific optimization and build footprint make it desktop/server optional, not SH-4. | **B** |
| [RenderKit/ospray](https://github.com/RenderKit/OSPRay) | BSD-3-Clause project; verify dependency and submodule licenses at pinned revision | High-quality CPU rendering/reference images for `engine-cinema` and `modern-cinema`; substantial dependency stack. | **B** |
| [KhronosGroup/KTX-Software](https://github.com/KhronosGroup/KTX-Software) | Mostly Apache-2.0 for project-authored files, but mixed third-party licenses; Ericsson-licensed ETC decoder exception can be excluded with `LIBKTX_FEATURE_ETC_UNPACK=NO` | Texture container/transcoding for `procedural-material`, `Game-Asset-Pipeline`, `game-engine-files`. Must generate per-file license inventory and exclude restricted component where required. | **A with license exclusions** |
| [BinomialLLC/basis_universal](https://github.com/BinomialLLC/basis_universal) | Apache-2.0 reported; verify current LICENSE and bundled codec components | GPU texture compression for asset pipeline. Optional desktop/browser support; benchmark target GPU formats and wasm build. | **B** |
| [AcademySoftwareFoundation/OpenEXR](https://github.com/AcademySoftwareFoundation/openexr) | BSD-3-Clause | HDR image interchange for `engine-cinema`, `modern-cinema`, `video-maker`. C++ dependency/build review required. | **A** |
| [AcademySoftwareFoundation/OpenColorIO](https://github.com/AcademySoftwareFoundation/OpenColorIO) | BSD-3-Clause expected; verify current root and third-party licenses | Color-management/ACES workflows for `engine-cinema`, `modern-cinema`, rendering tools. Optional pipeline dependency. | **B** |
| [KhronosGroup/glTF-Sample-Assets](https://github.com/KhronosGroup/glTF-Sample-Assets) | Per-asset licensing/credits vary; repository provides individual asset license and credit data | Importer/material/animation acceptance corpus for `procedural-material`, `Game-Asset-Pipeline`, `game-engine-files`. Do not redistribute assets without per-asset rights manifest. | **A as test corpus** |
| [wolfpld/tracy](https://github.com/wolfpld/tracy) | BSD-3-Clause | CPU/GPU profiling for `game-engine-files`, `engine-cinema`, `Suno-music-maker`. Keep profiler server and network capture opt-in; verify no telemetry defaults. | **A** |
| [study-game-engines/spartan](https://github.com/study-game-engines/spartan) | License and dependency tree not fully verified in this pass | Study renderer architecture, temporal AA, ray tracing and GPU-driven rendering; do not import wholesale. | **R/H** |
| [dtrajko/MoravaEngine](https://github.com/dtrajko/MoravaEngine) | License and maintenance not fully verified in this pass | Vulkan/OpenGL/PBR architecture reference; Rust/C++/platform compatibility to be checked at source level. | **R/H** |

**Engine constraint:** Unrealistic Engine remains a header-only C++17 CPU/software-rendering project. Do not silently turn it into a Vulkan-only or desktop-only engine. New renderers and physics libraries must be optional backends with independent builds. Do not couple Dreamcast/SH-4 to Embree, OSPRay, Jolt or desktop GPU assumptions.

### 3.2 AI, local inference and agent infrastructure

| Upstream | License / evidence | Fit and target | Decision |
|---|---|---|---|
| [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp) | MIT; current upstream LICENSE observed | Portable C/C++ local inference, GGUF and server APIs. Evaluate for `Cryptnode`, `offline-llm-cpp`, `maggots`, `Coding-agent`. Model files require separate provenance/license/hash policy. | **A** |
| [ggml-org/whisper.cpp](https://github.com/ggml-org/whisper.cpp) | MIT; confirm current license and model terms separately | Offline speech recognition for `video-maker`, `Suno-music-maker`, `HarmoniaCodec`, `5-Senses-Video-Analyst`. CPU/ARM options; benchmark on target hardware. | **A** |
| [OpenSSF/scorecard](https://github.com/ossf/scorecard) | Apache-2.0; active project/security policy visible | Assess upstream repository security posture for catalog candidates and internal projects. CLI may require network access to query remote metadata; use as audit-time tool, not runtime dependency. | **A for CI/audit** |
| [open-telemetry/opentelemetry-collector](https://github.com/open-telemetry/opentelemetry-collector) | Apache-2.0 expected; verify current module licenses | Optional local observability pipeline for agent/dev infrastructure. Telemetry export must be disabled by default and endpoint allowlisted. | **B/H** |

**Model policy:** software license does not grant model weights, training data, tokenizer, or dataset rights. Pin model revisions and SHA-256; prefer reviewed GGUF/safetensors; inspect serialization formats; prohibit untrusted pickle loading; keep inference offline by default.

### 3.3 Defensive security and software supply chain

| Upstream | License / evidence | Fit and target | Decision |
|---|---|---|---|
| [anchore/syft](https://github.com/anchore/syft) | Apache-2.0; active canonical project; generates SBOMs | SBOM generation for `Cryptnode`, `Shift-Left`, `Coding-agent`, `game-engine-files`, release pipelines. | **A** |
| [anchore/grype](https://github.com/anchore/grype) | Apache-2.0 expected; verify current LICENSE and vulnerability DB update mechanism | Local SBOM/filesystem vulnerability scanning for `Cryptnode` and `Shift-Left`. Offline mode requires pre-fetched, signed and freshness-tracked DB snapshots. | **A** |
| [google/osv-scanner](https://github.com/google/osv-scanner) | Apache-2.0 expected; verify current LICENSE and data access behavior | Dependency vulnerability matching for `Cryptnode`, `pentest_agent`, `Shift-Left`. Network database use should be audit-time/optional; pin cached advisory snapshots for offline work. | **A** |
| [zeek/zeek](https://github.com/zeek/zeek) | BSD license; upstream describes network analysis framework | Defensive network telemetry and protocol analysis for `Cryptnode` and `pentest_agent`; separate sensor deployment, no automatic active response. | **B** |
| [ossf/scorecard](https://github.com/ossf/scorecard) | Apache-2.0 | Supply-chain posture scoring and evidence collection; see AI section. | **A** |

The old `anchore/anchore` repository is deprecated/archived and is **not** a candidate; use the maintained Syft and Grype repositories instead.

### 3.4 Audio, codecs and DSP

| Upstream | License / evidence | Fit and target | Decision |
|---|---|---|---|
| [libsndfile/libsndfile](https://github.com/libsndfile/libsndfile) | LGPL-2.1-or-later or LGPL-3.0-or-later options reported by project; dynamic-linking obligations require review | Audio file I/O for `HarmoniaCodec`, `Suno-music-maker`, `hush-daw`, `audio-jackhammer`. Broad OS support; test codecs and optional format dependencies. | **B** |
| [libsndfile/libsamplerate](https://github.com/libsndfile/libsamplerate) | BSD-2-Clause; latest listed release 0.2.2 | Sample-rate conversion for `HarmoniaCodec`, `Perception-Audio-Codec`, `Suno-music-maker`. Small C library; validate quality/latency and target compiler. | **A** |
| [libretro/libretro-common](https://github.com/libretro/libretro-common) | Permissive, but per-file notices vary; inspect every copied file | Portable C utilities for `dc-sdk`, `embedded-suite`, emulator/console tooling. Cherry-pick only audited helpers; avoid wholesale import. | **B/H** |
| [FFmpeg/FFmpeg](https://github.com/FFmpeg/FFmpeg) | LGPL-2.1-or-later baseline; optional components can switch build to GPL-2.0-or-later; configure flags determine obligations | Media demux/decode/encode for `video-maker`, `modern-cinema`, `engine-cinema`, audio/video analysis. Strict build-configuration and codec patent review; do not assume all codecs are patent-free. | **B/H** |

### 3.5 Video, image and media pipeline

| Upstream | License / evidence | Fit and target | Decision |
|---|---|---|---|
| [FFmpeg/FFmpeg](https://github.com/FFmpeg/FFmpeg) | LGPL/GPL build-option split; see audio section | Core media conversion/transcoding for `video-maker`, `modern-cinema`, `engine-cinema`. Keep GPL components disabled unless explicitly approved. | **B/H** |
| [AOMediaCodec/libavif](https://github.com/AOMediaCodec/libavif) | BSD-2-Clause reported upstream; verify exact revision and bundled libaom license | AVIF image encode/decode for `procedural-material`, `Game-Asset-Pipeline`, `modern-cinema`. CMake and platform package availability; optional codec dependency. | **B** |
| [AcademySoftwareFoundation/OpenEXR](https://github.com/AcademySoftwareFoundation/openexr) | BSD-3-Clause | HDR interchange and compositing for `engine-cinema`, `modern-cinema`. | **A** |
| [AcademySoftwareFoundation/OpenColorIO](https://github.com/AcademySoftwareFoundation/OpenColorIO) | Verify current license/dependencies | ACES and color pipeline for cinema/rendering. | **B** |

### 3.6 Embedded, portability and retro systems

| Upstream | License / evidence | Fit and target | Decision |
|---|---|---|---|
| [libretro/libretro-common](https://github.com/libretro/libretro-common) | Permissive per-file notices; review selected files | Portable utility reference for `dc-sdk`, `embedded-suite`, `refactored-waffle`; cherry-pick only where compiler/runtime constraints permit. | **B/H** |
| [zeux/meshoptimizer](https://github.com/zeux/meshoptimizer) | MIT | Offline asset preprocessing on host for `dc-sdk`; produce compact runtime-ready meshes. Do not require its full toolchain on SH-4. | **A for host tools** |
| [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp) | MIT | Host/portable inference research only; not an assumed Dreamcast runtime. | **R for SH-4** |
| [OpenWrt/openwrt](https://github.com/openwrt/openwrt) | GPL-2.0; large distribution/build system | Reference for firmware build and package security in `embedded-suite`, not a library dependency. | **R/H** |
| [musl libc](https://git.musl-libc.org/cgit/musl/) | MIT | libc portability/reference for isolated Linux targets; not to replace target OS libc without ABI validation. | **R** |

Dreamcast acceptance must use the existing KallistiOS/SH-4 toolchain and explicit target flags. No dependency is accepted merely because it compiles on x86-64 or ARM Linux. For host-side asset processing, build native tools and emit deterministic target assets.

### 3.7 Data, storage and historical corpus

| Upstream | License / evidence | Fit and target | Decision |
|---|---|---|---|
| [sqlite/sqlite](https://github.com/sqlite/sqlite) | Core code/documentation public domain; build scripts/extensions may have separate terms | Local metadata, FTS and provenance stores for `Pre-internet`, `5-Senses-Training`, `flu-game`, `Cryptnode`. Excellent offline fit. | **A** |
| [duckdb/duckdb](https://github.com/duckdb/duckdb) | MIT per DuckDB FAQ | Analytical queries over Parquet/CSV/JSON and corpus snapshots for `Pre-internet`, research pipelines. Optional analytical engine; benchmark memory and binary size. | **A/B** |
| [open-telemetry/opentelemetry-collector](https://github.com/open-telemetry/opentelemetry-collector) | Apache-2.0 expected | Local-only traces/metrics/logs for agent and data pipelines; telemetry exporters disabled unless explicitly configured. | **B/H** |

**Data governance:** retain rights states (unknown, metadata-only, review-required, approved, restricted, prohibited, public-domain-verified, license-verified); never equate a repository's software license with rights to its datasets, models, media, or scraped content. Keep acquisition dry-run and source provenance.

## 4. First-party destination map

The following mapping is based on repository names and known project context. It is a routing proposal, not a source-level finding that a feature is absent.

| Destination | Candidate shortlist | Integration boundary |
|---|---|---|
| `game-engine-files` | meshoptimizer, Jolt, Tracy, Embree (optional) | C++17 adapters; CPU baseline preserved |
| `Unrealistic-Engine` | meshoptimizer, Tracy (optional) | Header-only C++17 core stays dependency-light |
| `procedural-material` | KTX, Basis Universal, glTF samples, libavif | Offline export/import tools and fixture corpus |
| `Game-Asset-Pipeline` | meshoptimizer, KTX, Basis, glTF samples | Host-side deterministic asset processing |
| `engine-cinema` / `modern-cinema` | OpenEXR, OpenColorIO, FFmpeg, Embree/OSPRay | Optional media/rendering adapters |
| `Cryptnode` / `Shift-Left` | Syft, Grype, OSV-Scanner, Scorecard, Zeek | Audit-time tools, signed offline DB snapshots |
| `pentest_agent` | Zeek, OSV-Scanner, Syft/Grype | Defensive analysis and evidence; no unapproved active response |
| `offline-llm-cpp` / `maggots` / `Coding-agent` | llama.cpp, whisper.cpp | Local inference adapters; pinned model artifacts |
| `HarmoniaCodec` / `Perception-Audio-Codec` | libsamplerate, libsndfile | Optional I/O/resampling, codec core remains independent |
| `Suno-music-maker` / `hush-daw` / `audio-jackhammer` | libsndfile, libsamplerate, Tracy | Format I/O, resampling and profiling |
| `video-maker` / `5-Senses-Video-Analyst` | FFmpeg, whisper.cpp, OpenEXR | Optional media adapters; GPL flags disabled by default |
| `dc-sdk` / `embedded-suite` | meshoptimizer host tools, selected libretro-common utilities | Host conversion only; SH-4 runtime dependency budget unchanged |
| `Pre-internet` | SQLite, DuckDB | SQLite metadata ground truth; DuckDB optional analytics |
| `flu-game` / `5-Senses-Training` | SQLite, DuckDB | Persistence/analysis only after schema and trust-boundary review |
| `apple-cider` / `Coding-agent` | Scorecard, Syft, Grype | Evidence gates and SBOMs, not agent authority expansion |

## 5. Explicit holds and exclusions

1. Do not import full game engines to solve isolated rendering/physics needs.
2. Do not add desktop SIMD/GPU requirements to SH-4/Dreamcast.
3. Do not make telemetry or remote API access mandatory in offline systems.
4. Do not enable FFmpeg GPL components without an explicit license decision.
5. Do not use KTX's Ericsson-licensed ETC decoder in a redistributable build unless separately cleared; disable the feature where necessary.
6. Do not redistribute glTF sample assets without per-asset license/credit checks.
7. Do not treat model weights, datasets, fonts, media, or generated assets as covered by the source-code license.
8. Do not adopt archived/deprecated `anchore/anchore`; use maintained Syft/Grype.
9. Do not modify `ljrseals-dev/redesigned-fiesta` (Brute Genius); it is outside this catalog's integration targets.
10. No vendor copy, submodule, package manifest, or build dependency is added to destination repositories in this phase.

## 6. Separate work orders — gated, not yet opened

After the catalog PR is reviewed, create separate work orders in this order:

- **WO-RENDER-01:** meshoptimizer evaluation in `Game-Asset-Pipeline`; benchmark input/output equivalence and deterministic assets.
- **WO-PHYS-01:** Jolt adapter feasibility in `game-engine-files`; preserve native engine interfaces and prove deterministic collision/physics tests.
- **WO-TEX-01:** KTX/Basis format and licensing matrix for `procedural-material`; REUSE/SPDX inventory and no restricted decoder.
- **WO-SEC-01:** Syft + Grype + OSV-Scanner integration design for `Cryptnode`; offline DB freshness, SBOM and vulnerability report evidence.
- **WO-LLM-01:** llama.cpp pinned build and inference adapter assessment for `offline-llm-cpp`; model hashes and serialization threat review.
- **WO-AUDIO-01:** libsamplerate and libsndfile evaluation for `HarmoniaCodec`; LGPL dynamic-linking review and audio-quality tests.
- **WO-MEDIA-01:** FFmpeg build profile for `video-maker`; LGPL-only configuration, codec/patent inventory, offline build.
- **WO-EMBED-01:** host-only meshoptimizer asset conversion for `dc-sdk`; KOS/SH-4 runtime unchanged.
- **WO-DATA-01:** SQLite/DuckDB boundary assessment for `Pre-internet`; reproducible schema, rights metadata and storage benchmarks.

Each work order must name a fresh branch from current `main`, record base/head SHAs, pin upstream commit and hashes, include license/SBOM/security evidence, run relevant CI, and remain unmerged until all required checks pass. Do not create destination PRs before the corresponding work order is accepted.

## 7. Complete discovered first-party repository-name inventory

Source: GitHub repository search `org:ljrseals-dev`, pages 1–5, retrieved 2026-12-24. Names are alphabetized and de-duplicated; repository visibility, archive state, descriptions and default branches must be reconciled with the authenticated API before this becomes a canonical inventory.

- `100-trees`
- `2D-Parallax`
- `5-Senses`
- `5-Senses--defensive-harness`
- `5-Senses-DualBrain`
- `5-Senses-LeWM`
- `5-Senses-Training`
- `5-Senses-Video-Analyst`
- `64-base-encoder`
- `64base-decoder`
- `accursed-specter`
- `aetherion-studio`
- `agent-rattlesnake`
- `Agentic-OS`
- `agentic-os-fork--worker`
- `Agentic-OS-Gate`
- `Agentic-Weather`
- `ai-genius`
- `AI-YOGA`
- `alarming-spooky-mausoleum`
- `analog-character-DSP`
- `angel-knight-rig`
- `AOC-Magic-Studio-Standalone-Edition-5.1.0`
- `aot-llm`
- `apple-cider`
- `Astra-agent-kit`
- `Astra-unreal-pipeline`
- `Attorney`
- `audio-jackhammer`
- `audio-jackhammer-preview`
- `Aura-G-Adapter`
- `Aura-V`
- `Aura-V-2`
- `automatic-octo-carnival`
- `autonomous-music-maker`
- `bang`
- `basic-maths`
- `BiggieFlow`
- `black-church`
- `black-man`
- `blackface-compressor`
- `BlackoutStreet-Hammer`
- `BlackoutStreet-Hammer-Minigame`
- `blowtorch`
- `Body-Education`
- `BOOKS`
- `boy-scouts-agent-audit`
- `Bricks-64`
- `BRICKS-64-MicroVM`
- `Bricks-64-Monster-Baseline`
- `Bricks-64-OS-Rehersal`
- `Bricks-64-OS-Rehersal-Additions`
- `Bricks-Rehearsal-Operating-System`
- `browseros`
- `brute-genius-bench`
- `bug-free-rotary-phone`
- `bug-tracer`
- `Building-an-Agentic-Operating-System`
- `business-plan`
- `cartoon-episode-maker`
- `cautious-fortnight`
- `cautious-octo-memory`
- `cautious-octo-train`
- `cautious-tribble`
- `caverned-spooky-owl`
- `chip-4004`
- `Christmas-card`
- `church`
- `Cipherforge`
- `circle-maze`
- `Circuitforge`
- `City-of-Memphis`
- `Civil-rights`
- `Cmos-console`
- `codex-sandbox`
- `Coding-agent`
- `coding-client`
- `Compression-Progress-AI`
- `conductor`
- `conductor-suite`
- `controller`
- `Cortex.lattice`
- `CPU`
- `crate-smash`
- `creative-tool-agent`
- `crime-solver`
- `crispy-broccoli`
- `Cryptnode`
- `Crystal-Codec-Newton`
- `curly-system`
- `CutSceneForge`
- `DarkMind-Vocoder`
- `Dawchecker`
- `DawChecker_Security`
- `dc-neural-re`
- `dc-sdk`
- `debug-agent`
- `Deforma-stems`
- `didactic-bassoon`
- `didactic-journey`
- `didactic-waddle`
- `display-driver`
- `DNS`
- `DualBrain`
- `effective-chainsaw`
- `effective-octo-system`
- `ElevenX`
- `embedded-suite`
- `endless-engine`
- `engine-cinema`
- `engine-mcp`
- `equal-3`
- `Equation-Solver-TI-84-Companion`
- `Equation-Solver-v2`
- `ergo-mini`
- `ETG`
- `expert-lamp`
- `expert-octo-umbrella`
- `Eyesore`
- `facade`
- `fantastic-guacamole`
- `fantastic-octo-spork`
- `fast-weights`
- `faux-filesystem`
- `fictional-winner`
- `fight-for-life-DEMO`
- `Fight-Game`
- `first-graph`
- `Five-Nines`
- `five-senses-ext`
- `flow-school`
- `flu-game`
- `Foreground`
- `Formula`
- `Frontline`
- `fudd`
- `fuzzy-happiness`
- `fuzzy-octo-lamp`
- `fw-rule-compiler`
- `Game-Asset-Pipeline`
- `Game-Chatbot`
- `Game-chip`
- `game-engine-docs`
- `game-engine-file-links`
- `game-engine-files`
- `game-engine-prompt-links`
- `game-maths`
- `gan-singing-lab`
- `generative-systems`
- `genius_brain_instrument`
- `genius-brain`
- `Gibbs-bare-metal`
- `Github-Zip-Download`
- `gm-helpers`
- `GNU`
- `God-Hand`
- `grim-skull`
- `gsynth`
- `hallowed-cauldron`
- `Halyard-Performers`
- `HarmoniaCodec`
- `HarmoniaCodec-Music`
- `HarmoniaTalkbox`
- `heka-phoneme`
- `helix-bench`
- `hierarchical-memory-agent`
- `homebrew`
- `hush-core`
- `HUSH-Cosmic-Studio-Sculptor-Observatory-and-Archive-Engine`
- `hush-daw`
- `hush-modules`
- `hush-processor`
- `hybrid-pipeline`
- `ib-study-app`
- `ideal-fishstick`
- `iem-fenwal-dac-emulation`
- `impossible-bottle`
- `Impossible-Bottle-2`
- `improved-octo-couscous`
- `improved-tribble`
- `infamous-casket`
- `ising-lattice`
- `jubilant-guide`
- `kjv`
- `Knockout`
- `Knockout-project`
- `LA2A-compressor`
- `leapfrog-filter`
- `legal-research`
- `legendary-octo-broccoli`
- `legendary-pancake`
- `LHP`
- `lifetime-bridge`
- `linear-equation-solver`
- `literate-enigma`
- `literate-octo-waddle`
- `Little-sQrt`
- `llama32-1b-arch`
- `LLM-models`
- `LLM-zip-pdf`
- `loyal-llm-models`
- `lyrical-manager`
- `magenta-realtime-nanolized`
- `maggots`
- `maggots-v2`
- `maggots-v3`
- `Major-Guitar-for-Juncture`
- `Marble-bound`
- `marble-physics`
- `marc-gui`
- `Markov`
- `markov-music`
- `MasterBot`
- `MasterBot-External-Editor`
- `matchbox-eq`
- `matriculation`
- `mcore`
- `MCP-1`
- `MCP-native`
- `meltdown-smooth`
- `memory-solver`
- `Memphis-Dock`
- `METHODS`
- `midi_note_neural`
- `midi-markov`
- `midi-note`
- `MingForge-Design-Lab`
- `miniature-disco`
- `miniature-doodle`
- `Mobius-Canceller`
- `Mobius-Limiter`
- `modern-cinema`
- `motherboard`
- `Motif-Autonomous-Mixer`
- `Motif-Autonomous-Mixing`
- `MSD_musicnn_optimized`
- `Music-forge`
- `musical-invention`
- `Mymodular`
- `N-DX`
- `nametables`
- `nano-tools`
- `NES-Turkey-Bowl`
- `NES-Worldforge-`
- `Neural-Compressor-Script`
- `nightwatch`
- `Northstar`
- `noxious-vampire`
- `NTK-Voltron-LLM`
- `OCR`
- `Octivier`
- `Offline-first`
- `Offline-first-agent-pipeline`
- `Offline-Imagegen`
- `offline-llm-cpp`
- `offline-model`
- `Offline-World-Builder`
- `Open-TTS-Eval`
- `Opensing-aoc`
- `oracle`
- `orb-runner`
- `Paperweight`
- `Parallaxforge`
- `ParallaxForge-V2`
- `paranormal-broomstick`
- `pentest_agent`
- `Perception-Audio-Codec`
- `Phase-Coherence-HarmoniaCodec`
- `phoneme-roll`
- `pinecone`
- `pinecone-neural`
- `pitch-ruler`
- `plasticine`
- `police-enemy`
- `portal2-maths-model`
- `posttrain-agent-kit`
- `Pre-internet`
- `president-speeches`
- `Private`
- `probable-bassoon`
- `procedural-anim`
- `procedural-material`
- `Project-Cortex`
- `Prompt-Playbook-Pro`
- `psychic-succotash`
- `Pxl-2000`
- `Qsl`
- `Qsl-Pro`
- `R-B-Neo-Soul-Markov-Generator`
- `realm-quant`
- `redesigned-fiesta`
- `redesigned-octo-doodle`
- `refactored-spoon`
- `refactored-system`
- `refactored-waffle`
- `reimagined-fishstick`
- `reimagined-pancake`
- `reimagined-spoon`
- `Renaissance-Protocol`
- `renegade`
- `Renegade-Master-Upgrade-Prompt`
- `research`
- `rq-pipeline`
- `savage-graveyard`
- `scaling-octo-winner`
- `schema`
- `schema-extract`
- `Script-Writer`
- `sds-system`
- `Seals`
- `Seals-McInnis-Windsor-Phase-Wrap-Harmonic`
- `secret`
- `secret-voice`
- `secure-llm`
- `Secure-LLM-Construction-Protocol`
- `secure-llm-file-server`
- `self-sealing-apocryphon`
- `Sentinel`
- `shadowy-spooky-poltergeist`
- `Shift-Left`
- `shiny-lamp`
- `shoot-the-star`
- `Silica`
- `Silica-Allah`
- `Silica-Host-2`
- `Silicahost`
- `singerflow`
- `skill-Juncture`
- `Sogitech`
- `solid-disco`
- `solid-octo-telegram`
- `sort-audio`
- `special-eureka`
- `Spectrometry`
- `spindly-spooky-cobweb`
- `sprite-bot`
- `StackAlign`
- `StackAlign-Auto-Update`
- `StackAlign-Baseline-Clean`
- `StackAlign-Email`
- `StackAlign-FCIM`
- `StackAlign-Harness`
- `StackAlign-Music-Research`
- `Storage-Assisted-GPU-Memory-Extension`
- `structured-memory`
- `stunning-happiness`
- `stunning-octo-invention`
- `sturdy-goggles`
- `sturdy-octo-spork`
- `Suno-music-maker`
- `super-duper-potato`
- `super-duper-spoon`
- `super-winner`
- `supreme-goggles`
- `supreme-waffle`
- `svgpp2`
- `symmetrical-adventure`
- `symmetrical-guacamole`
- `symmetrical-octo-barnacle`
- `symmetrical-pancake`
- `synth-wave`
- `System-G-World-Building-Procedural-Generation-Implemented-in-this-increment---Determinist`
- `Talkie-PD`
- `tape`
- `terrible-cackle`
- `Text-to-Image`
- `The-City-of-the-Eye`
- `The-Genre-Prompt-Guide`
- `THE-ORDER-v2`
- `the-versifier`
- `therealla-lite`
- `tools`
- `total-beats-2`
- `TOTAL-BEATS-Adapter`
- `Trapeze`
- `Trapeze-Secure`
- `TreeGen`
- `Triad-Style-DI-Transformer`
- `unreachable-engine`
- `Unrealistic-Engine`
- `upgraded-broccoli`
- `upgraded-memory`
- `upgraded-umbrella`
- `upgraded-waffle`
- `urban-octo-invention`
- `urban-potato`
- `urban-tribble`
- `UtilityLens`
- `Veilpool`
- `verbose-chainsaw`
- `verbose-octo-rotary-phone`
- `video-game-demo`
- `video-maker`
- `video-prompt`
- `vigilant-succotash`
- `vigilant-waffle`
- `vme-tiny-neural`
- `Vocal-AI-Summation`
- `Vocal-Calibration`
- `Vocal-Hi-Fi`
- `vocal-unison`
- `Voltron-lab`
- `Voltron-zero`
- `watchtower-pattern`
- `wdf-claim-bounded-reconstruction`
- `Weights-equation`
- `wireframe`
- `wireframe-pipeline`
- `wolf-3d`
- `yellow-propaganda`
- `YMU765`
- `Zero`
- `zero-qemu`

## 8. Evidence references

- meshoptimizer MIT license and release: https://github.com/zeux/meshoptimizer and https://github.com/zeux/meshoptimizer/releases
- Jolt Physics MIT and supported sample platforms: https://github.com/jrouwe/JoltPhysics
- Embree v4.4.1 release: https://github.com/RenderKit/embree/releases
- KTX license and Ericsson decoder exception: https://github.com/KhronosGroup/KTX-Software/blob/main/LICENSE.md
- llama.cpp MIT license and local C/C++ inference: https://github.com/ggml-org/llama.cpp
- Syft SBOM capabilities: https://github.com/anchore/syft
- FFmpeg LGPL/GPL build split: https://github.com/FFmpeg/FFmpeg/blob/master/LICENSE.md
- OpenEXR BSD-3-Clause: https://github.com/AcademySoftwareFoundation/openexr
- Tracy BSD-3-Clause: https://github.com/wolfpld/tracy/blob/master/LICENSE
- glTF sample asset per-asset credits: https://github.com/KhronosGroup/glTF-Sample-Assets
- libsndfile LGPL options and platform support: https://libsndfile.github.io/libsndfile/
- libsamplerate BSD-2-Clause and release history: https://github.com/libsndfile/libsamplerate
- SQLite public-domain statement: https://www.sqlite.org/copyright.html
- DuckDB MIT license statement: https://duckdb.org/faq
- OpenSSF Scorecard Apache-2.0: https://github.com/ossf/scorecard
- Zeek BSD license and network analysis: https://github.com/zeek/zeek

## 9. Audit limitations and next step

This catalog is evidence-backed at the repository metadata/license-documentation level for the cited candidates, but **no candidate was cloned, built, fuzzed, SBOM-scanned, or security-reviewed at source level** in this phase. Several candidates are deliberately marked B, R or H. Before implementation, refresh release/commit data and run the adoption gates above. Search results can omit private, unindexed, archived or permission-restricted repositories; reconcile the 413 search entries with GitHub's complete repository listing and page/cursor behavior before declaring inventory completeness.


## 10. User-approved candidate set — 2026-12-24

The following candidates were explicitly supplied in the user's shared-conversation export and are **approved for catalog inclusion and engineering evaluation**. This is a user approval of the candidate set, not a source-code import, dependency approval, license clearance, or merge authorization. The adoption gates in Section 2 remain mandatory.

### Rendering, geometry, physics and materials
- [RenderKit/embree](https://github.com/RenderKit/embree) — optional CPU ray-tracing backend; desktop/offline reference rendering only.
- [RenderKit/ospray](https://github.com/RenderKit/OSPRay) — optional offline/reference renderer; large dependency stack.
- [zeux/meshoptimizer](https://github.com/zeux/meshoptimizer) — host-side mesh processing and deterministic asset optimization.
- [jrouwe/JoltPhysics](https://github.com/jrouwe/JoltPhysics) — optional C++ physics adapter; target-specific memory, threading and determinism tests required.
- [KhronosGroup/KTX-Software](https://github.com/KhronosGroup/KTX-Software) — texture containers/transcoding; restricted third-party decoder exclusions remain mandatory.
- [BinomialLLC/basis_universal](https://github.com/BinomialLLC/basis_universal) — optional texture compression/transcoding; review bundled components and target formats.
- [AcademySoftwareFoundation/OpenEXR](https://github.com/AcademySoftwareFoundation/openexr) — HDR interchange.
- [AcademySoftwareFoundation/OpenColorIO](https://github.com/AcademySoftwareFoundation/OpenColorIO) — optional color management and ACES/LUT pipeline.
- [KhronosGroup/glTF-Sample-Assets](https://github.com/KhronosGroup/glTF-Sample-Assets) — importer/material/animation test corpus; each asset's license and attribution remain separate.
- [wolfpld/tracy](https://github.com/wolfpld/tracy) — optional local profiler; network capture/server disabled unless explicitly enabled.
- [study-game-engines/spartan](https://github.com/study-game-engines/spartan) — architecture/research reference only pending license, source and maintenance review.
- [dtrajko/MoravaEngine](https://github.com/dtrajko/MoravaEngine) — rendering architecture reference only pending license and maintenance review.
- [juggrnaute/rayengine](https://github.com/juggrnaute/rayengine) — hardware-ray-tracing research only; no portable/runtime dependency assumed.
- [renew-engine/renew](https://github.com/renew-engine/renew) — Rust/Vulkan architecture reference only; not a direct C++17 dependency.

### AI, speech and defensive supply-chain tools
- [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp) — isolated local-inference benchmark candidate; no replacement of the independent `offline-llm-cpp` engine.
- [ggml-org/whisper.cpp](https://github.com/ggml-org/whisper.cpp) — optional offline speech/transcription evaluation.
- [google/osv-scanner](https://github.com/google/osv-scanner) — audit-time dependency vulnerability analysis with pinned/cached advisory data for offline operation.
- [anchore/syft](https://github.com/anchore/syft) — SBOM generation.
- [anchore/grype](https://github.com/anchore/grype) — SBOM/filesystem vulnerability scanning with signed, freshness-tracked offline database snapshots.

### Audio, video and image pipeline
- [libsndfile/libsamplerate](https://github.com/libsndfile/libsamplerate) — optional sample-rate conversion.
- [libsndfile/libsndfile](https://github.com/libsndfile/libsndfile) — optional audio file I/O; LGPL obligations require explicit linking/distribution review.
- [FFmpeg/FFmpeg](https://github.com/FFmpeg/FFmpeg) — optional media adapters; LGPL-only profile by default, GPL components disabled absent explicit approval.
- [AOMediaCodec/libavif](https://github.com/AOMediaCodec/libavif) — optional AVIF tooling; bundled libaom and codec terms require review.

### Embedded, data and corpus infrastructure
- [libretro/libretro-common](https://github.com/libretro/libretro-common) — selected-file utility evaluation only; per-file notices must be retained.
- [OpenWrt/openwrt](https://github.com/openwrt/openwrt) — firmware/security architecture reference only, not a library dependency.
- [musl libc](https://git.musl-libc.org/cgit/musl/) — portability/libc research reference only.
- [sqlite/sqlite](https://github.com/sqlite/sqlite) — offline metadata and FTS storage candidate; extension/build-script terms reviewed separately.
- [duckdb/duckdb](https://github.com/duckdb/duckdb) — optional offline analytics candidate; memory/binary-size benchmarks required.

### Approved destination routing additions
- `pentest_agent`: OSV-Scanner, Syft/Grype and Zeek as defensive evidence tooling; no unapproved active response.
- `maggots` and `maggots-v2`: llama.cpp/whisper.cpp only as isolated benchmark or optional adapter candidates; preserve existing interfaces.
- `5-Senses-Video-Analyst`: whisper.cpp as an optional offline transcription candidate.
- `game-engine-docs`: Spartan, MoravaEngine, RayEngine and renew as documented research references, not runtime dependencies.
- `procedural-material` and `Game-Asset-Pipeline`: KTX, Basis Universal, libavif and glTF test assets, subject to per-component/per-asset rights checks.

### Approval and execution ledger
- Candidate-list approval: **APPROVED BY USER** (source: conversation text supplied on 2026-12-24).
- Catalog inclusion: **AUTHORIZED**.
- Source-level license/security/build audit: **PENDING**.
- Pinned upstream commits and artifact hashes: **PENDING**.
- Dependency/vendor/import authorization: **NOT GRANTED**.
- Destination implementation and merge authorization: **NOT GRANTED**.
- Dreamcast/SH-4 runtime adoption: **NOT GRANTED**; host-side asset tooling remains separately eligible for evaluation.
- `ljrseals-dev/redesigned-fiesta`: **EXCLUDED — DO NOT MODIFY**.

