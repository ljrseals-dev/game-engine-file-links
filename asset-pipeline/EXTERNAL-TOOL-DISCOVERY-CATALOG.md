# External Game-Asset, Engine & Tool Discovery Catalog

**Review date:** 2026-12-31  
**Status:** Discovery register only. Inclusion is not approval to install, execute, vendor, redistribute or commercially use a project.

## Decision vocabulary

- `candidate_review`: eligible for controlled evaluation; not an approved dependency.
- `research_only`: isolated research only; excluded from the default pipeline.
- `restricted_review_required`: blocked pending license/compliance review.
- `reference_only`: architecture/interoperability reference, not an asset-pipeline dependency.

No entry is currently approved for production integration.

## A. 2D authoring, sprites, tiles and levels

### 1. OpenGameKit
- Repository: https://github.com/selimagirel/OpenGameKit
- Decision: `candidate_review`
- Software license: MIT. Supplied character artwork and third-party content have separate rights/notices.
- Role: local-first procedural 2D toolkit covering sprites, tiles, effects and sound, with CLI/SDK/agent-oriented workflows.
- Pipeline use: evaluate exports as staged assets; preserve preset identity, generation settings, seed and source provenance.
- Gates: inspect third-party notices and each artwork/audio/preset right; test deterministic exports and metadata. MIT software licensing does not blanket-license all supplied content.

### 2. Pixelorama
- Repository: https://github.com/Orama-Interactive/Pixelorama
- Decision: `candidate_review`
- Software license: MIT.
- Role: pixel-art, sprite, tile and animation authoring.
- Pipeline use: ingest exported sprite sheets, frames and tiles rather than coupling to editor internals.
- Gates: test dimensions, frame order, alpha, palette, timing and batch-export reproducibility; review extensions and bundled resources separately.

### 3. LDtk
- Repository: https://github.com/deepnight/ldtk
- Decision: `candidate_review`
- Software license: MIT.
- Role: 2D level editor with structured entities, layers and tile maps.
- Pipeline use: evaluate exported level data as a future importer input.
- Gates: pin editor version; validate JSON fixtures, layer order, grid dimensions, entity identifiers and tileset references.

## B. 3D modeling, rigging and generated assets

### 4. AssetFurnace
- Official upstream repository: https://github.com/Bingeljell/image-to-3dlab
- Website: https://assetfurnace.com/
- Decision: `research_only`
- Application source license: Apache-2.0; selected model backends, encoders, datasets and weights have separate terms.
- Role: image/text-to-3D workflows, GLB outputs, rigging and animation, with agent/MCP automation.
- Pipeline use: study GLB and provenance workflows; do not embed the application as a default dependency.
- Gates: pin source; inventory every backend, encoder and weight; record license and SHA-256 per artifact; inspect installer/bootstrap scripts; sandbox any later execution. Large downloads and hardware needs vary.
- Important: AssetFurnace's Apache-2.0 license does not relicense its model backends. Its Hunyuan backend remains `restricted_review_required`.

### 5. Blockbench
- Repository: https://github.com/JannisX11/blockbench
- Decision: `candidate_review`
- Software license: GPL-3.0-or-later.
- Role: low-poly modeling, animation and game-oriented export.
- Pipeline use: evaluate exported models as external inputs.
- Gates: review GPL obligations before source integration; inspect plugins, bundled resources and third-party content separately.

### 6. UniRig
- Repository: https://github.com/VAST-AI-Research/UniRig
- Decision: `research_only`
- Repository license: MIT; checkpoints, datasets and nested components require separate review.
- Role: automated 3D skeleton generation and skinning research.
- Pipeline use: optional workstation-side rigging research only.
- Gates: pin code/checkpoints; verify model/data rights; inspect dependencies; test reproducibility and rig quality; record GPU and memory requirements. Do not assume the successor project or its weights inherit this repository's license.

### 7. Hunyuan3D-2
- Repository: https://github.com/Tencent-Hunyuan/Hunyuan3D-2
- Decision: `restricted_review_required`
- License: Tencent Hunyuan 3D 2.0 Community License Agreement.
- Role: image/text-to-3D generation.
- Restriction: published terms define a territory excluding the EU, UK and South Korea and include conditions for use, distribution, notices and use of outputs to improve other AI models.
- Pipeline rule: no default enablement, weight download, output distribution or backend use before review of the exact agreement, territory, acceptable-use policy, output rights and distribution obligations. A wrapper application's license does not override this license.

## C. VFX, particles and shaders

### 8. TsubuNova
- Repository: https://github.com/HarukiExplorer/tsubunova
- Decision: `candidate_review`
- Software license: MIT.
- Role: offline-capable browser VFX editor for particles and shaders, with engine exports and transparent PNG flipbooks.
- Pipeline use: first VFX interchange candidate; begin with PNG flipbooks rather than importing editor code or enabling agent integrations.
- Gates: preserve source project, frame rate/order, dimensions, alpha, color space, seed and export settings; inspect dependency, sound and third-party notices.

### 9. Eteru VFX
- Repository: https://github.com/SunneV/Eteru-ThreeJS-VFX
- Decision: `candidate_review`
- Repository license: Apache-2.0.
- Role: Three.js/WebGL 2 procedural VFX studio with runtime, shader-atlas, image and video exports.
- Pipeline use: compare its exports with TsubuNova's flipbook workflow.
- Gates: pin version; inspect dependencies and preset/resource rights; validate exports independently.

### 10. three.quarks
- Repository: https://github.com/Alchemist0823/three.quarks
- Decision: `candidate_review`
- Software license: MIT.
- Role: TypeScript particle-system library for Three.js.
- Pipeline use: possible web preview/runtime adapter only.
- Gates: pin Three.js/package versions; test deterministic simulation and WebGL/WebGPU behavior. Three.js support does not establish native-engine or Dreamcast compatibility.

## D. Engine and rendering references

### 11. Godot
- Repository: https://github.com/godotengine/godot
- Decision: `reference_only`
- Software license: MIT.
- Role: 2D/3D engine and asset-import/export reference.
- Gates: pin engine version and test each format; no compatibility claim without passing target tests.

### 12. Phaser
- Repository: https://github.com/phaserjs/phaser
- Decision: `reference_only`
- Software license: MIT.
- Role: HTML5 game framework; useful browser target for sprite, tile, audio and visual-regression fixtures.
- Gates: validate actual browser runtime behavior; keep web assumptions separate from native/Dreamcast targets.

### 13. Bevy
- Repository: https://github.com/bevyengine/bevy
- Decision: `reference_only`
- Software license: generally MIT or Apache-2.0, with crate/file exceptions and separately licensed example assets.
- Role: Rust ECS game engine and asset-loading architecture reference.
- Gates: inspect crate and asset notices; do not infer compatibility with C++17 or SH-4.

### 14. Babylon.js
- Repository: https://github.com/BabylonJS/Babylon.js
- Decision: `reference_only`
- Software license: Apache-2.0.
- Role: web 3D engine; glTF, material, texture and animation reference.
- Gates: pin package versions and validate imports; review extensions and third-party assets separately.

## E. Physics references

### 15. Rapier
- Repository: https://github.com/dimforge/rapier
- Decision: `reference_only`
- Software license: Apache-2.0.
- Role: Rust 2D/3D physics reference.
- Gates: no drop-in C++ or KallistiOS claim; any binding/port needs separate feasibility and performance evidence.

### 16. Jolt Physics
- Repository: https://github.com/jrouwe/JoltPhysics
- Decision: `reference_only`
- Software license: MIT.
- Role: C++ rigid-body and collision library; desktop engine architecture reference.
- Gates: evaluate compiler, threading, memory and platform constraints; Dreamcast/SH-4 suitability is unproven.

## F. AI-assisted editor control and MCP

All three entries are `research_only`: editor control can modify files or execute project operations. No unattended use or automatic installation.

### 17. Godot MCP
- Repository: https://github.com/Coding-Solo/godot-mcp
- Decision: `research_only`
- Repository license: MIT.
- Role: MCP bridge for launching Godot projects and collecting debug output.
- Gates: project launch is code execution. Require explicit per-action approval, project-root confinement, disposable fixtures, logs and rollback.

### 18. Unity MCP
- Repository: https://github.com/CoplayDev/unity-mcp
- Decision: `research_only`
- Repository license: MIT.
- Role: Unity Editor bridge for asset, scene, script and test operations.
- Gates: least privilege, per-action approval, workspace confinement, audit logs and rollback; no unattended editor writes or execution.

### 19. Blender MCP
- Repository: https://github.com/ahujasid/mcp-for-blender
- Decision: `research_only`
- Repository license: GPL-3.0.
- Role: third-party Blender control through add-on/server integration.
- Gates: review add-on and server source, transport and permissions before isolated testing; account for GPL obligations before source integration.

## G. Testing, audio and multiplayer references

### 20. Playwright
- Repository: https://github.com/microsoft/playwright
- Decision: `candidate_review`
- Software license: Apache-2.0.
- Role: browser automation and end-to-end testing.
- Pipeline use: evaluate browser-game smoke tests, asset-browser UI tests and screenshot regression.
- Gates: pin browser/package versions; use deterministic fixtures; deny network unless a test explicitly needs it.

### 21. Tone.js
- Repository: https://github.com/Tonejs/Tone.js
- Decision: `candidate_review`
- Software license: MIT.
- Role: Web Audio synthesis, scheduling and effects.
- Pipeline use: procedural audio previews and browser sound fixtures.
- Gates: verify offline rendering, sample rate, bit depth, channel layout and source-sample rights.

### 22. Colyseus
- Repository: https://github.com/colyseus/colyseus
- Decision: `reference_only`
- Software license: MIT.
- Role: real-time multiplayer framework.
- Pipeline use: separate game-service reference, not asset ingestion.
- Gates: evaluate networking, server security, persistence and deployment separately.

### 23. Nakama
- Repository: https://github.com/heroiclabs/nakama
- Decision: `reference_only`
- Software license: Apache-2.0.
- Role: multiplayer, matchmaking, leaderboard, chat and social backend.
- Pipeline use: separate game-service reference, outside asset ingestion.
- Gates: evaluate authentication, storage, deployment and dependency security separately.

## Adoption requirements

Before promotion, record:
1. Canonical URL, observed date, default branch, immutable commit and release tag.
2. SHA-256 of source archives, binaries, weights and downloaded artifacts.
3. Separate software, model, checkpoint, dataset, font, audio, image, preset and bundled-asset rights.
4. Source attribution, creator, generation parameters, seed, transformation history and output hashes.
5. Network, installer, executable-script, MCP permission, hardware and offline requirements.
6. Sandboxed converter/code execution with explicit permissions.
7. Format-specific tests and target-engine acceptance evidence.
8. Human approval for promotion.

A hash establishes byte identity, not authorship, ownership, license permission, authenticity or safety.

## Target cautions

- Unrealistic Engine: compatibility is unverified until a pinned adapter and import/export tests pass.
- Dreamcast/KallistiOS/SH-4: independently validate texture dimensions, palettes, audio formats, memory, storage, CPU and renderer limits. Browser or desktop GPU support is not evidence of Dreamcast suitability.
- Godot, Unity, Unreal, Phaser and Three.js: upstream export support is only a starting point; test actual artifacts in pinned target versions.

## Current status

No external repositories cloned, assets imported, scripts/installers/MCP servers executed, models downloaded or dependencies installed. No production compatibility or commercial rights are asserted. Runtime tests and legal clearance are NOT RUN. All candidates remain in their stated review categories.
