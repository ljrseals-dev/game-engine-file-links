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
