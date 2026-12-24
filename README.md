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

## Open-Source Web 3D Game Development Stack

A curated technology menu for building browser-based 3D games and interactive worlds with AI-assisted development. These projects are **not** intended to be installed all together: choose one primary engine/rendering approach and add only compatible supporting libraries.

### Recommended starter stack

Start with these four components for a small WebGL/WebGPU-oriented project:

| Component | Role | Official repository |
|---|---|---|
| [Three.js](https://github.com/mrdoob/three.js) | Browser 3D rendering foundation | https://github.com/mrdoob/three.js |
| [Rapier.js](https://github.com/dimforge/rapier.js) | Physics simulation | https://github.com/dimforge/rapier.js |
| [Blender MCP](https://github.com/ahujasid/mcp-for-blender) | Blender automation and asset workflow through MCP | https://github.com/ahujasid/mcp-for-blender |
| [Playwright](https://github.com/microsoft/playwright) | Browser automation and regression testing | https://github.com/microsoft/playwright |

### 1. Official Codex stack

| Project | Purpose | Repository |
|---|---|---|
| Codex CLI | Coding agent command-line interface | https://github.com/openai/codex |
| Codex Plugins | Plugin ecosystem | https://github.com/openai/plugins |
| OpenAI Skills | Reusable agent skills | https://github.com/openai/skills |

### 2. 3D worlds and game engines

These are alternative engine/rendering choices, not a single combined runtime. Select the one that fits the project.

| Project | Purpose | Repository |
|---|---|---|
| Three.js | JavaScript 3D library for the web | https://github.com/mrdoob/three.js |
| React Three Fiber | React renderer for Three.js | https://github.com/pmndrs/react-three-fiber |
| Drei | Helpers and abstractions for React Three Fiber | https://github.com/pmndrs/drei |
| PlayCanvas | Web-first 3D engine and editor | https://github.com/playcanvas/engine |
| Babylon.js | Full-featured web 3D engine | https://github.com/BabylonJS/Babylon.js |
| Godot | General-purpose open-source game engine; web export is one deployment option | https://github.com/godotengine/godot |
| Phaser | 2D HTML5 game framework | https://github.com/phaserjs/phaser |
| PixiJS | 2D WebGL/WebGPU rendering engine | https://github.com/pixijs/pixijs |

### 3. Physics, shaders, UI, and 3D assets

| Project | Purpose | Repository |
|---|---|---|
| Rapier.js | Physics engine bindings for JavaScript/WebAssembly | https://github.com/dimforge/rapier.js |
| Postprocessing | Post-processing effects for Three.js | https://github.com/pmndrs/postprocessing |
| uikit | 3D user-interface components for Three.js | https://github.com/pmndrs/uikit |
| Blender MCP | MCP integration for controlling Blender | https://github.com/ahujasid/mcp-for-blender |

### 4. Multiplayer, audio, state, and automated playtesting

| Project | Purpose | Repository |
|---|---|---|
| Colyseus | Multiplayer game server and room framework | https://github.com/colyseus/colyseus |
| Tone.js | Web Audio framework for interactive music and sound | https://github.com/Tonejs/Tone.js |
| ZzFX | Compact procedural sound-effects library | https://github.com/KilledByAPixel/ZzFX |
| Playwright | Browser automation and end-to-end regression testing | https://github.com/microsoft/playwright |
| Zustand | Lightweight state management for React applications | https://github.com/pmndrs/zustand |

### Integration guidance

- Do not combine multiple full engines by default. Three.js, PlayCanvas, Babylon.js, and Godot represent different primary runtime choices; Phaser and PixiJS are primarily 2D-oriented alternatives.
- React Three Fiber and Drei belong together in a React-based Three.js application; they are not required for a vanilla Three.js project.
- Rapier.js, Playwright, Tone.js, Colyseus, and Zustand are supporting technologies whose usefulness depends on the architecture.
- Blender MCP is an asset-authoring workflow integration, not a runtime dependency shipped to players.
- Pin versions, document licenses, verify browser support, and run automated tests against the exact versions selected for each project.

The practical starting point is **Three.js + Rapier.js + Blender MCP + Playwright**. Expand only when a concrete project requirement justifies another dependency.


---

## ljrseals-dev External Engineering Ecosystem Expansion

This repository also maintains an evidence-gated catalog of independently maintained upstream projects relevant to the wider `ljrseals-dev` portfolio. The catalog is a discovery and evaluation registry, **not** an instruction to install every project or import code wholesale.

- [External repository expansion catalog](catalog/EXTERNAL-REPOSITORY-EXPANSION-2026-12-24.md) — candidate projects, destination mapping, license caveats, platform boundaries and adoption decisions.
- [Build tracker and work-order status](catalog/BUILD-TRACKER-2026-12-24.md) — separate evaluation PRs, evidence gathered, CI status and work not yet performed.

Coverage: rendering and game technology; procedural materials; local AI and agent infrastructure; defensive security and software supply chain; audio/DSP; video/media; embedded and Dreamcast/SH-4; data, historical corpora and memory systems.

**Adoption rule:** no integration is approved by catalog inclusion alone. Pin upstream commits, verify complete licensing and notices, inspect build scripts/dependencies/network behavior, generate an SBOM, run security checks and destination tests, and preserve offline/platform constraints. Keep full-engine alternatives mutually exclusive unless a concrete architecture justifies them. Dreamcast runtime changes require KallistiOS/SH-4 evidence. The `redesigned-fiesta` repository is explicitly out of scope.
