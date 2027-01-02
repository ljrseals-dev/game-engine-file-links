# Tambora — upstream renderer reference

**Upstream:** [ZDisket/Tambora](https://github.com/ZDisket/Tambora)  
**Category:** Blender renderer / Vulkan ray tracing / temporal reconstruction / animation rendering  
**Observed upstream license:** GPL-3.0-or-later (repository LICENSE; verify full notices at pinned revision)  
**Observed upstream version:** README identifies v0.1.5; pin an immutable commit/release before any build or evaluation.  
**Catalog status:** RESEARCH / EVALUATION CANDIDATE — NOT APPROVED FOR IMPORT

## Summary

Tambora is an independent Blender render engine using Vulkan ray tracing, sparse per-pixel sampling, shared/reused lighting information, and denoising/reconstruction for still images and animation. Its README describes compatibility with existing Blender materials, lights and cameras, and offers viewport, still, preview-animation and fast-animation workflows.

Upstream reports Blender 5.3, Windows 10/11 or Linux (Ubuntu 24.04 or newer), and a GPU/driver with Vulkan ray-tracing support for the full ray-traced path. Its README says NVIDIA and AMD are tested/reported; Intel support is unconfirmed. A Raster quality mode is described for older cards without ray tracing. These are upstream claims, not independently verified compatibility results.

## Potential destination fit

| Destination | Evaluation use | Boundary |
|---|---|---|
| `game-engine-files` | Study Vulkan ray tracing, sampling, denoising and animation render scheduling | Optional desktop backend research only; preserve existing CPU renderer |
| `game-engine-docs` | Document renderer architecture and compare backend requirements | Reference only; no claim of native integration |
| `Unrealistic-Engine` | Research rendering algorithms and temporal reconstruction | Do not convert its header-only C++17 CPU runtime into a mandatory Vulkan engine |
| `Filmtool` / VFX pipeline | Blender rendering and animation workflow candidate | Blender-side tool; evaluate as a separate render worker |
| `procedural-material` | PBR/material and rendered-output compatibility fixtures | Validate material behavior and image differences; no dependency assumption |

## Required review gates

1. Pin an exact upstream release/commit and record its SHA-256 source/archive hashes.
2. Read the complete GPL-3.0-or-later license, `docs/THIRD_PARTY.md`, NVIDIA NRD notices, bundled model/denoiser terms, and all redistributed assets separately. Do not assume Tambora's top-level license covers every component or sample scene.
3. Review the Vulkan backend, shader compilation, downloaded/prebuilt artifacts, model files, build scripts, and network behavior. Establish reproducible offline build behavior.
4. Record Blender version, OS, GPU, driver, Vulkan ray-tracing feature support, memory use and failure behavior.
5. Benchmark representative stills and animations against Cycles using the same scenes, resolution, quality target and denoising conditions. Report image-quality differences as well as speed; upstream explicitly says results are not pixel-identical and quality can vary.
6. Test deterministic/failure handling, unsupported shader features, glass/volume/fog scenes, animation temporal stability, and output integrity.
7. Keep it isolated from the native CPU renderer. No mandatory Vulkan, GPU, Blender, AI model or proprietary driver dependency may enter the core engine.
8. Complete license/security/SBOM review and destination-specific acceptance before any source import or runtime integration.

## Current disposition

**Research/reference only.** Tambora is a useful architecture and Blender workflow candidate, but its GPL-3.0-or-later licensing and bundled third-party components make wholesale copying into MIT-licensed engine repositories inappropriate without a deliberate compatibility and distribution decision. No code, binary, model, scene, or asset is imported by this catalog entry. No destination build or test has been run.
