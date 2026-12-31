# External Asset Tool Discovery Catalog

Status: discovery candidates only; no third-party code, models, weights, datasets, or assets are vendored or installed by this catalog.

Review date: 2026-12-31

## Decision rules

- A repository URL is a discovery pointer, not an approval to adopt, execute, redistribute, or commercially use its contents.
- Pin an immutable commit/tag and record SHA-256 hashes for downloaded release artifacts and model weights before any reproducible integration.
- Review the repository license, model/weight license, dataset license, bundled assets, fonts, sounds, and transitive dependency notices separately.
- Unknown or conflicting rights remain `review_required`; do not infer commercial permission from a software license or a GitHub topic.
- Do not execute external scripts, installers, MCP servers, converters, or model code during discovery.
- Offline capability is not the same as safe execution. Keep tools isolated and network-denied unless a specific approved workflow requires network access.
- Engine compatibility is `not_assessed` until an adapter passes a version-pinned export/import test on the named target.

## Candidate register

| Project | Canonical repository | Role / pipeline stage | License evidence | Operational notes | Initial disposition |
|---|---|---|---|---|---|
| OpenGameKit | https://github.com/selimagirel/OpenGameKit | Procedural 2D sprites, VFX, tiles, UI and retro audio; authoring/generation | Repository states MIT for software; its README separates supplied character artwork rights and points to third-party notices | Local-first toolkit/CLI/TypeScript SDK/MCP are described by upstream. Inspect every supplied preset, character, sound and notice before redistributing outputs. | `candidate_review`; software license appears MIT, bundled content needs asset-level provenance |
| TsubuNova | https://github.com/HarukiExplorer/tsubunova | Particle/shader VFX authoring; transparent PNG flipbooks and engine exports | Upstream lists MIT license and bundled dependency notices/sound credits | Offline browser editor; upstream documents WebGL 2 and Node.js 22.15+ for local source setup. Export targets include Unreal, Unity, Godot and PNG sheets. | `candidate_review`; strong VFX pilot candidate, test exported assets independently |
| three.quarks | https://github.com/Alchemist0823/three.quarks | Three.js particle runtime, shader/material effects and VFX editor ecosystem | Upstream repository states MIT | TypeScript; WebGL and WebGPU paths are documented. WebGPU and editor features require separate maturity/compatibility checks. | `candidate_review`; useful for web runtime, not a generic engine adapter |
| Pixelorama | https://github.com/Orama-Interactive/Pixelorama | Pixel art, sprite sheets, tiles and animation authoring/export | Upstream repository states MIT | Godot-based authoring application; supports desktop and web according to upstream. Review extension and bundled-resource notices separately. | `candidate_review`; good 2D authoring candidate |
| UniRig | https://github.com/VAST-AI-Research/UniRig | Automated 3D skeleton generation and skinning | Main repository LICENSE is MIT; model checkpoints, datasets, and nested components have separate rights that must be checked | Upstream documents Python 3.11, PyTorch/CUDA dependencies and at least 8 GB VRAM for generation. Model checkpoint availability and component completeness can change. | `research_only`; do not promise portable/offline or Dreamcast suitability |
| Hunyuan3D-2 | https://github.com/Tencent-Hunyuan/Hunyuan3D-2 | Image/text-to-3D model generation | Tencent Hunyuan 3D 2.0 Community License, not a permissive OSI license; NOTICE lists third-party components | License text excludes EU, UK and South Korea from its defined territory. Check current agreement, acceptable-use policy, weights and third-party licenses before any use. | `restricted_review_required`; no adoption or commercial-use assumption |

## Not admitted yet

- AssetFurnace: exact canonical repository URL and license were not independently verified; do not add a guessed URL.
- Eteru VFX: exact canonical repository URL and license were not independently verified; do not add a guessed URL.
- three.quarks-editor: upstream repository is marked archived; prefer the current three.quarks repository/editor path and do not treat the archived editor as maintained.
- SkinTokens: UniRig README identifies it as a successor; evaluate as a separate project only after its exact license, checkpoint, dependency and repository state are reviewed.

## Integration priority

1. Pixelorama + OpenGameKit: 2D sprite/UI/tiles/audio metadata and deterministic export fixtures.
2. TsubuNova: VFX project JSON and PNG flipbook import; preserve frame rate, dimensions, alpha, color space and source project provenance.
3. three.quarks: web runtime adapter only; record Three.js and package version compatibility.
4. UniRig: optional workstation-side rigging research adapter; never a mandatory pipeline dependency.
5. Hunyuan3D-2: blocked pending legal review of the community license, territory, acceptable-use policy, model weights and derivative distribution conditions.

## Required registry fields before adoption

`canonical_url`, `observed_at`, `default_branch`, `pinned_commit`, `release_tag`, `software_license`, `model_license`, `dataset_license`, `asset_notices`, `dependency_lock_hash`, `artifact_sha256`, `network_requirements`, `offline_status`, `execution_boundary`, `hardware_requirements`, `input_formats`, `output_formats`, `engine_targets`, `compatibility_evidence`, `security_review`, `decision`, `reviewer`.

## Evidence links

- OpenGameKit repository and license/content separation: https://github.com/selimagirel/OpenGameKit
- TsubuNova repository, offline editor/export documentation and license notices: https://github.com/HarukiExplorer/tsubunova
- three.quarks repository and MIT license: https://github.com/Alchemist0823/three.quarks
- Pixelorama repository and MIT license: https://github.com/Orama-Interactive/Pixelorama
- UniRig repository, requirements and MIT license: https://github.com/VAST-AI-Research/UniRig
- Hunyuan3D-2 license and NOTICE: https://github.com/Tencent-Hunyuan/Hunyuan3D-2

This document is a preliminary discovery record, not a legal opinion or completed security/compatibility audit.
