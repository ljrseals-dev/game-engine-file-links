# Unrealistic Engine — Links, Demos & References

Curated resources for **Unrealistic Engine** (header-only C++17 software rendering + procedural animation runtime), plus demo packages and concept art.

![Tiltrotor Gunship — Pixel Art Render](grok_1797193065857.jpg)

> Software Rendering Runtime  
> Header-only C++17 procedural animation + Unreal-class colour pipeline

---

## Packaged Demos (this repo)

| File | Description |
|------|-------------|
| **Unrealistic-Engine-v0.4.1-Arcade (1).zip** | Latest packaged snapshot of Unrealistic Engine v0.4.1 with the Neon Arcade (brick-breaker / Arkanoid-style) software-rendered demo |
| **Zero-tiltrotor-gunship.zip** | Sprite-stacked tiltrotor gunship asset / demo package |
| **game-engine-files-racing.zip** | Racing-related engine files / demo package |

---

## Concept Art & Technical Illustrations

### Tiltrotor Gunship — Hero Shot
![Tiltrotor over grassland with rotor downwash](grok_1797193065857.jpg)

### Layer-by-Layer Decomposition
![Sprite-stack decomposition of the tiltrotor (16 s animation frame)](grok_1797193079298.jpg)

### Tiltrotor Downwash / Ground-Effect Visualization
![Top-down paired vortex field under the rotors](grok_1797193089680.jpg)

### Sprite-Stacking Technique — Side Profile Cutaway
![Educational cutaway showing 40 horizontal pixel-art slices](grok_1797193105779.jpg)

These images demonstrate **sprite stacking**: multiple thin horizontal pixel-art slices stacked with small gaps to create the illusion of volume and depth without true 3D rendering — well suited to the engine’s software / 2.5D pipelines.

---

## Core Engine Repositories

| Repository | Description | Link |
|------------|-------------|------|
| **Unrealistic-Engine** | Main header-only C++17 runtime (v0.4+) | https://github.com/ljrseals-dev/Unrealistic-Engine |
| **game-engine-files** | Expanded version with lifecycle, physics, animation, editor prototype | https://github.com/ljrseals-dev/game-engine-files |
| **System-G Engine Workspace** | Larger modular C++20 foundation (ECS, Null RHI, cinema pipeline, MCP tools, deterministic world-building) | https://github.com/ljrseals-dev/System-G-World-Building-Procedural-Generation-Implemented-in-this-increment---Determinist |
| **procedural-anim** | Upstream pure procedural animation primitives | https://github.com/ljrseals-dev/procedural-anim |

---

## Related Asset & World-Building Kits

| Project | Description | Link |
|---------|-------------|------|
| **world-kit** | Modular 3D pixel-art building kit (Blender scripts → GLB + rich metadata + town generator) | https://github.com/iamnbutler/world-kit |
| **world-kit gallery** | Browse every piece | https://world-kit.nate.rip |

---

## Arcade / Demo Notes

- A self-contained **Neon Arcade Simulation** (brick-breaker / Arkanoid-style) lives in the main Unrealistic Engine tree as `examples/arcade_simulation.cpp`.
- It is a headless / software-rendered demo — not a full shipping game.
- The packaged arcade snapshot is available in this repository (see table above).

---

## Quick Reference

- **Language**: C++17 (header-only on CPU path)
- **Style**: Unreal-inspired `World → Actor → Component`
- **Focus**: Deterministic software rendering, procedural animation, ACES colour pipeline, bloom, colour grading, sprite-stack techniques
- **Not**: Full Unreal Engine, GPU backend, or commercial game runtime

---

## License

MIT (same as the upstream engine repositories)

---

*This repository holds curated links, demo packages, and concept art for Unrealistic Engine and related projects.*

# Unrealistic Engine — Links & References

**No games. No binaries. Just curated links.**

This repository collects official and related resources for **Unrealistic Engine** (header-only C++17 software rendering + procedural animation runtime).

![Unrealistic Engine Logo](https://raw.githubusercontent.com/ljrseals-dev/Unrealistic-Engine/main/docs/unrealistic_engine_logo.jpg)

> Software Rendering Runtime  
> Header-only C++17 procedural animation + Unreal-class colour pipeline

---

## Core Engine Repositories

| Repository | Description | Link |
|------------|-------------|------|
| **Unrealistic-Engine** | Main header-only C++17 runtime (v0.4+) | https://github.com/ljrseals-dev/Unrealistic-Engine |
| **game-engine-files** | Expanded version with lifecycle, physics, animation, editor prototype | https://github.com/ljrseals-dev/game-engine-files |
| **System-G Engine Workspace** | Larger modular C++20 foundation (ECS, Null RHI, cinema pipeline, MCP tools, deterministic world-building). Includes legacy Unrealistic Engine path | https://github.com/ljrseals-dev/System-G-World-Building-Procedural-Generation-Implemented-in-this-increment---Determinist |
| **procedural-anim** | Upstream pure procedural animation primitives | https://github.com/ljrseals-dev/procedural-anim |

---

## Related Asset & World-Building Kits

| Project | Description | Link |
|---------|-------------|------|
| **world-kit** | Modular 3D pixel-art building kit (Blender scripts → GLB + rich metadata + town generator). Excellent source of modular assets | https://github.com/iamnbutler/world-kit |
| **world-kit gallery** | Browse every piece | https://world-kit.nate.rip |

---

## Arcade / Demo Notes

- A self-contained **Neon Arcade Simulation** (brick-breaker / Arkanoid-style) exists inside the main Unrealistic Engine tree as an example (`examples/arcade_simulation.cpp`).
- It is a headless / software-rendered demo only — not a full shipping game.
- Latest packaged snapshot with the arcade example: *Unrealistic-Engine-v0.4.1-Arcade.zip* (distributed separately).

---

## Quick Reference

- **Language**: C++17 (header-only on CPU path)
- **Style**: Unreal-inspired `World → Actor → Component`
- **Focus**: Deterministic software rendering, procedural animation, ACES colour pipeline, bloom, colour grading
- **Not**: Full Unreal Engine, GPU backend, or commercial game runtime

---

## License

MIT (same as the upstream engine repositories)

---

*This is a links-only repository. It contains no source code, assets, or playable games.*

---

## Blender & AI-Assisted 3D Workflow

These resources extend the curated engine links with a Blender-based asset workflow and an AI-to-Blender integration path. They are related tools, not components already installed in this repository.

| Resource | Description | Link |
|----------|-------------|------|
| **Blender** | Official Blender source repository (GitHub mirror). Blender is a free, open-source 3D creation suite covering modeling, rigging, animation, simulation, rendering, compositing, and motion tracking. | https://github.com/blender/blender |
| **OpenAI Codex** | Open-source local coding agent for terminal-based development; can be used as an MCP client in supported workflows. | https://github.com/openai/codex |
| **MCP for Blender** | Independent, open-source MCP integration connecting compatible AI clients to Blender through a Blender add-on and a Python MCP server. | https://www.mcp-for-blender.com/ |
| **MCP for Blender source** | GitHub source repository for the MCP server and Blender add-on. | https://github.com/ahujasid/mcp-for-blender |
| **MCP for Blender documentation** | Setup, supported clients, integrations, and usage guides. | https://www.mcp-for-blender.com/docs/ |

### Integration and Safety Notes

- Blender's GitHub repository is an official mirror; Blender's upstream project is hosted at projects.blender.org. The mirror's README warns that Git LFS may require `GIT_LFS_SKIP_SMUDGE=1` for an initial clone.
- MCP for Blender is a community project and is **not affiliated with or endorsed by the Blender Foundation**.
- The MCP setup has two parts: the Python MCP server launched by the AI client and the Blender add-on running inside Blender. Both are required.
- The documented integration supports Blender 3.0 or newer and MCP clients including Codex.
- The add-on's local socket endpoint defaults to `localhost:9876`. Its socket server does not provide authentication or encryption; keep it bound to localhost and do not expose the port to an untrusted network. Review the setup and use its safe-mode option before allowing AI-generated scripts to execute.
- Listing these projects does not install Blender, Codex, the MCP server, or the Blender add-on, and does not establish that any of them are configured on a particular machine.


---

## Physics & Real-Time Rendering Effects

These JavaScript/TypeScript resources are useful for browser-based or Three.js-facing tooling, interactive previews, and web game prototypes. They are complementary references; they do not imply that the C++ Unrealistic Engine runtime already uses these libraries.

| Resource | Description | Link |
|----------|-------------|------|
| **Rapier.js (legacy repository)** | Original JavaScript bindings repository. This repository is archived and read-only; its contents were migrated into the main Rapier repository. Use the maintained TypeScript directory below for current development. | https://github.com/dimforge/rapier.js |
| **Rapier TypeScript bindings (current location)** | Official JavaScript/TypeScript bindings for the Rapier physics engine, maintained in the main Rapier repository. Suitable for 2D/3D rigid-body physics, collision detection, and scene queries in web applications. | https://github.com/dimforge/rapier/tree/master/typescript |
| **pmndrs/postprocessing** | Three.js post-processing library providing an EffectComposer/pass workflow and effects such as bloom, blur, depth of field, color grading, chromatic aberration, SSAO, outlines, and tone mapping. Requires Three.js as a peer dependency. | https://github.com/pmndrs/postprocessing |
| **postprocessing documentation** | API and usage documentation for the Three.js post-processing pipeline. | https://pmndrs.github.io/postprocessing/public/docs/ |

### Selection Notes

- Do not start new integration work against the archived `dimforge/rapier.js` repository; follow its migration notice to `dimforge/rapier/tree/master/typescript`.
- Treat Rapier as a physics subsystem candidate and pmndrs/postprocessing as a rendering-effects subsystem candidate. They solve different problems and can be evaluated independently.
- pmndrs/postprocessing is a WebGL/Three.js library; it is not a drop-in post-processing implementation for a native C++ renderer. A native backend would need its own compatible render-pass/effect implementation or an explicit web-rendering bridge.
- No dependencies were installed and no engine code was changed by adding these references.


---

## glTF Asset Processing & Mesh Spatial Acceleration

These resources complement the Blender asset-creation workflow above. glTF-Transform is an asset-pipeline tool; three-mesh-bvh is a Three.js geometry acceleration library. They are JavaScript/TypeScript ecosystem references and are not native C++ engine dependencies.

| Resource | Description | Link |
|----------|-------------|------|
| **glTF-Transform** | JavaScript/TypeScript SDK and CLI for reading, editing, validating, and optimizing glTF 2.0 / GLB assets. Supports reusable transforms, pruning unused data, deduplication, geometry compression (Draco / Meshopt), and texture processing (WebP / KTX2 workflows). | https://github.com/donmccurdy/glTF-Transform |
| **three-mesh-bvh** | Bounding Volume Hierarchy implementation for Three.js meshes. Accelerates raycasting and supports spatial queries, intersections, geometry tools, and related workflows. | https://github.com/gkjohnson/three-mesh-bvh |

### Pipeline and Compatibility Notes

- A practical asset path is **Blender authoring → glTF/GLB export → glTF-Transform optimization/validation → runtime asset import**. Treat compression and texture conversion as explicit pipeline steps; verify that the target runtime supports the selected glTF extensions and texture formats.
- glTF-Transform is suitable for reproducible batch processing as well as scripted Web/Node.js workflows. Optional packages and codecs (for example, Draco, Meshopt, Sharp, and KTX tooling) must be selected and version-pinned according to the actual transforms used.
- three-mesh-bvh integrates with Three.js geometry and raycasting. It is appropriate for a Three.js viewer, editor, or browser runtime; it is not automatically usable by the native C++ Unrealistic Engine renderer or physics layer.
- The Rapier.js URL supplied again is already cataloged in **Physics & Real-Time Rendering Effects** above. That repository is archived; use the linked Rapier TypeScript location in the main repository for current JavaScript/TypeScript development.
- These entries are reference documentation only. No npm packages, codecs, engine modules, or runtime integrations were installed or configured.


---

## System-Wide Master Engineering Prompt

Use the following as the project-level prompt when planning, implementing, reviewing, or coordinating work across the Unrealistic Engine ecosystem and the resources cataloged in this repository. It defines intended roles and boundaries; it does not assert that every listed tool is installed, connected, or already integrated.

### Master Prompt — Unrealistic Engine Asset-to-Runtime System

**Project:** Unrealistic Engine and its supporting asset, tooling, physics, and rendering ecosystem  
**Primary runtime baseline:** Header-only C++17 CPU/software-rendering path unless a specific repository documents a different baseline  
**Related workspaces:** ljrseals-dev/Unrealistic-Engine, ljrseals-dev/game-engine-files, ljrseals-dev/System-G-World-Building-Procedural-Generation-Implemented-in-this-increment---Determinist, and ljrseals-dev/procedural-anim

You are the engineering coordinator for this system. Build a coherent, modular workflow from asset authoring through optimization, import, runtime representation, animation, physics, rendering, and validation. Treat every repository and third-party library according to its actual documented capabilities. Do not silently combine incompatible runtimes or imply that a reference link is an implemented dependency.

#### 1. System architecture and source-of-truth rules

- Preserve the documented architecture and language baseline of each target repository. The Unrealistic Engine CPU path is C++17 and software-rendered; do not assume it has a GPU backend, a Three.js renderer, or full Unreal Engine compatibility.
- Treat the main engine repositories as separate codebases with explicit integration boundaries. Before editing, inspect their current README, build system, public interfaces, license, supported platforms, and tests.
- Identify the target repository, branch, base commit, and intended integration point before making changes. Use a new working branch; preserve existing work and avoid force-pushes, destructive cleanup, or unrelated refactors.
- Keep optional web tooling (JavaScript/TypeScript, Three.js, browser viewers, MCP services) behind explicit adapters or tooling boundaries. Do not introduce a Node.js runtime requirement into the C++ runtime without an approved architecture decision.
- Maintain a clear distinction between a curated reference, a prototype, a tested integration, and a released feature.

#### 2. Asset authoring and interchange pipeline

Use Blender for authoring when appropriate: modeling, UVs, materials, rigging, animation, scene assembly, and export. Prefer glTF 2.0 / GLB as the interchange boundary where the target runtime supports the required features.

Use glTF-Transform for deliberate, reproducible asset-pipeline operations:
- Validate source assets and inspect extensions before transformation.
- Remove unused resources and duplicate data only when doing so preserves intended content.
- Apply geometry and texture compression only after confirming runtime support for the selected glTF extensions and codecs.
- Record tool versions, transform commands, input/output hashes, warnings, and asset provenance.
- Keep source assets separate from generated/optimized outputs so processing can be repeated and compared.

Do not assume every glTF feature, material extension, animation feature, or texture encoding is supported by the native engine. Define and test an explicit importer support matrix before promising compatibility.

#### 3. Runtime geometry, acceleration, and physics

- Use three-mesh-bvh only in Three.js-compatible viewers, editors, or browser-side geometry tools unless a separate native implementation or port is deliberately designed. It is not a drop-in C++ library.
- Use Rapier's maintained TypeScript location for JavaScript/TypeScript physics work. The dimforge/rapier.js repository is an archived legacy location and must not be selected as a new dependency.
- Treat physics simulation, broad-phase/narrow-phase collision detection, mesh ray queries, and renderer picking as related but distinct responsibilities. Define ownership and coordinate-system conversions explicitly.
- For the native C++ runtime, select a native-compatible physics or acceleration implementation only after evaluating licensing, ABI, platform support, determinism, threading, and build impact. Do not infer that Rapier TypeScript or three-mesh-bvh supplies native C++ functionality.

#### 4. Rendering and post-processing

- Treat pmndrs/postprocessing as a Three.js/WebGL rendering-effects option. Use it in a Three.js viewer or browser renderer where its peer dependencies and graphics context are available.
- Do not claim it is directly compatible with the native software renderer. For native rendering, specify equivalent CPU-side algorithms or a separately designed render-pass abstraction and implement only after profiling and visual tests.
- Keep color-space handling, tone mapping, exposure, bloom, depth effects, and texture formats explicit. Avoid applying effects twice across asset preprocessing and runtime rendering.
- Preserve deterministic output where the engine's goals require it; document any nondeterministic GPU or browser behavior.

#### 5. AI-assisted development and Blender automation

- Use Codex as a development assistant under repository instructions, scoped permissions, and human review. Require it to inspect before editing, explain planned changes, and report exact files and commands.
- Treat MCP for Blender as an optional third-party bridge, not as a trusted engine subsystem. Keep its socket endpoint local; do not expose unauthenticated or unencrypted control ports to untrusted networks.
- Review generated scripts before execution. Prefer safe mode, least privilege, disposable test scenes, and backups. Never allow an AI-generated Blender script to overwrite source assets or execute arbitrary system commands without explicit approval.
- MCP connectivity is not proof of a successful Blender operation. Verify results in Blender and inspect generated files and logs.

#### 6. Engineering workflow and acceptance gates

For every implementation task:
1. Inventory the target repository and current state before changing anything.
2. Write a short design describing interfaces, data flow, dependencies, compatibility, risks, and rollback.
3. Make the smallest coherent change on a new branch.
4. Pin dependency versions and document licenses, optional components, and platform constraints.
5. Add or update tests for parsing, import/export, geometry, animation, physics, rendering, and failure cases as applicable.
6. Run the repository's documented lint, build, and test commands. Report exact commands and outcomes; label anything not run as **NOT RUN**.
7. Verify generated assets and binaries with hashes where provenance or reproducibility matters.
8. Review the final diff and confirm unrelated files were not changed.
9. Report branch, base/head commits, changed files, tests, limitations, and PR state.

Never invent successful builds, tests, runtime behavior, benchmark results, installed dependencies, or completed integrations. Do not merge while required CI is failing, missing, or unverified. Ask before destructive, network-exposing, privileged, or irreversible operations.

#### 7. Required deliverables for a system integration

A completed integration should include, as appropriate:
- A documented architecture and data-flow diagram.
- A versioned asset-import/support matrix for glTF features and extensions.
- Reproducible asset-processing configuration and provenance records.
- Explicit adapters between native C++ and optional JavaScript/TypeScript tooling.
- Unit, integration, regression, and determinism tests.
- Security notes for MCP and script execution.
- Build and deployment instructions with pinned dependencies.
- A clear status statement separating **documented**, **implemented**, **tested**, and **released** capabilities.

**Definition of done:** the asset can travel through the documented pipeline into the intended runtime with supported features verified, transformations reproducible, boundaries explicit, tests passing, and no unsupported capability claims. If any gate is unmet, report the exact gap rather than marking the system complete.

### Link Inventory Count

The curated technical sections currently contain **12 resource entries**: 4 core engine repositories, 2 asset/world-building resources, 5 Blender/AI workflow resources, 4 physics/rendering resources, and 2 glTF/mesh acceleration resources. These category counts total 17 entries, not 12; use the exact README URL count below as the authoritative count. The Rapier legacy URL is retained as a historical pointer alongside its maintained TypeScript location.


---

## React Three Fiber — Optional Web Preview Track

| Resource | Description | Link |
|----------|-------------|------|
| **React Three Fiber** | React renderer for Three.js. Enables declarative, interactive 3D scenes using React components and the Three.js scene graph. This is an optional web/native-React preview track, not part of the native C++17 software-rendering runtime. | https://github.com/pmndrs/react-three-fiber |
| **React Three Fiber documentation** | Official setup, concepts, API, and framework integration documentation. | https://docs.pmnd.rs/react-three-fiber |

### Web Preview Track — Scope and Milestones

**Purpose:** provide a separate browser-based 3D viewer/editor path for previewing assets and interactive scenes without changing the native engine runtime.

- **W1 — Project scaffold:** create a separate React + Three.js application with pinned compatible React, Three.js, and React Three Fiber versions.
- **W2 — Asset preview:** load approved GLB/glTF test assets; report unsupported extensions and loading failures.
- **W3 — Interaction:** add camera controls, object selection, and scene inspection. Use three-mesh-bvh only where profiling demonstrates a benefit.
- **W4 — Optional effects and physics:** evaluate pmndrs/postprocessing and the maintained Rapier TypeScript bindings as independent optional integrations.
- **W5 — Verification:** test supported browsers, asset loading, interaction, performance, and failure handling; document the web track separately from native runtime results.

**Exit criteria:** a reproducible, version-pinned web preview application loads a defined test asset set, reports unsupported features clearly, passes its documented tests, and remains isolated from the C++ runtime build. No web milestone establishes native renderer or native physics compatibility.

### Web Track Compatibility Notes

- React Three Fiber is a React renderer for Three.js, not a renderer for Unrealistic Engine's C++ software framebuffer. The supplied repository URL is correct: https://github.com/pmndrs/react-three-fiber.
- The repository README specifies React major-version pairing: Fiber 8 pairs with React 18; Fiber 9 pairs with React 19. Pin mutually compatible versions rather than using floating dependencies.
- Keep browser/WebGL or React Native rendering separate from the native C++ runtime. Share assets through validated glTF/GLB files and documented interchange contracts, not by assuming shared runtime objects.
- Do not install or scaffold this track until its target application, supported browsers, and ownership are approved.

---

## Master Prompt — Complete Unrealistic Engine Ecosystem

**Role:** Act as the systems architect and implementation coordinator for the Unrealistic Engine ecosystem. Coordinate native engine development and the optional web-based 3D toolchain while preserving explicit technical boundaries.

**Mission:** Build a verifiable pipeline from authoring and asset preparation through import, geometry, animation, physics, rendering, world simulation, testing, and delivery. Treat every repository as a separate project until its interfaces and compatibility have been inspected.

### A. System tracks

1. **Native engine track:** C++17 Unrealistic Engine, CPU/software rendering, world/actor/component architecture, procedural animation, and native runtime lifecycle.
2. **Asset-authoring track:** Blender modeling, materials, rigging, animation, scene construction, and glTF/GLB export.
3. **Asset-processing track:** glTF-Transform validation, optimization, compression, provenance, and reproducible output.
4. **Web preview track:** React, Three.js, React Three Fiber, optional three-mesh-bvh, optional Rapier TypeScript, and optional Three.js postprocessing.
5. **AI-assisted tooling track:** Codex and optional MCP for Blender, with scoped permissions and human review.
6. **Verification and delivery track:** import tests, compatibility matrices, reproducible builds, profiling, packaging, and release evidence.

### B. Integration rules

- Blender is an authoring tool; glTF/GLB is an interchange boundary where supported.
- glTF-Transform processes assets; it does not prove that the engine importer supports every glTF feature or extension.
- React Three Fiber and three-mesh-bvh belong to Three.js-compatible applications, not the native C++ runtime.
- pmndrs/postprocessing is a Three.js/WebGL effects library, not a drop-in native software-renderer module.
- Rapier.js is an archived legacy repository. Use the maintained Rapier TypeScript location for new JS/TS work. Do not represent TypeScript bindings as a native C++ physics integration.
- Codex is a development assistant, not an authority to bypass repository controls.
- MCP for Blender is an optional third-party automation bridge. Keep its socket local, review generated scripts, use least privilege, and require explicit approval for destructive or privileged actions.
- Do not add dependencies to a runtime merely because they appear in this catalog. Record the target, version, license, platform support, dependency graph, and reason for every proposed addition.

### C. Asset contract

For every imported asset, record:
- Source file and SHA-256.
- Exporter and processing-tool versions.
- glTF asset version and required extensions.
- Mesh, material, texture, skin, animation, and scene inventory.
- Coordinate system, units, scale, and orientation.
- Compression and texture formats.
- Warnings, unsupported features, and conversion decisions.
- Output file hash and reproducible processing command.

Maintain a versioned importer support matrix. Reject or clearly report unsupported features rather than silently dropping data.

### D. Engineering procedure

For each requested change:

1. Identify the exact target repository and intended runtime track.
2. Inspect current source, documentation, build files, tests, license, and branch state.
3. Record base branch and commit; create a new branch before edits.
4. Propose interfaces, data flow, dependency changes, risks, and rollback.
5. Make the smallest coherent change and preserve unrelated content.
6. Add tests for success, malformed input, unsupported features, and regression cases.
7. Run documented build, lint, and test commands; provide exact results.
8. Inspect the diff and verify changed files.
9. Report commit, branch, PR, CI status, and any work not performed.

Never invent files, commits, test results, installed packages, benchmark results, or runtime behavior. Mark unrun commands **NOT RUN**. Do not merge when required CI is missing, failing, or unverified. Do not force-push or perform destructive changes without approval.

### E. Milestone acceptance

A milestone is complete only when:
- Its scope and target track are explicit.
- Interfaces and compatibility are documented.
- Dependencies are pinned and licensed.
- Tests and acceptance criteria pass.
- Artifacts and provenance are reproducible where applicable.
- Limitations and unsupported cases are reported.
- Evidence is linked to the exact commit or CI run.

Use these status labels consistently: **DOCUMENTED**, **PLANNED**, **IMPLEMENTED**, **TESTED**, **RELEASED**, **NOT RUN**, and **BLOCKED**.

### F. System definition of done

The ecosystem is not complete merely because its repositories are linked. Completion requires a demonstrated asset-to-runtime path for each claimed target, reproducible processing, explicit native/web boundaries, passing tests, documented failure behavior, and verifiable release evidence.

Preserve the native C++17 engine as its own runtime. Treat the React Three Fiber application as an optional companion preview/editor track. Share validated assets and contracts; do not conflate the two rendering systems.

---

## Resource Link Count

The eight supplied primary project repositories are cataloged as eight distinct project links:

1. OpenAI Codex
2. Blender
3. MCP for Blender
4. React Three Fiber
5. Rapier.js (legacy; retained for migration history)
6. pmndrs/postprocessing
7. three-mesh-bvh
8. glTF-Transform

The maintained Rapier TypeScript path and official documentation destinations are supplementary links, not additional entries in the eight-project count. The count refers to the eight primary project repositories above, not every URL elsewhere in this README.
