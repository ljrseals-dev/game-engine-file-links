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

## Game Development Tool Directory — 20 Additional Projects

This section is a **discovery catalog**, not an install manifest. The projects span different languages, engines, renderers, editors, and workflows. In particular, Flax, Murder, Kaiju, Unity Boss Room, and the other engine-specific projects are alternatives or ecosystem-specific resources; they should not be combined into one runtime without a deliberate integration design.

### 1. Game engines and engine foundations

| Project | What it is | Official repository |
|---|---|---|
| Flax Engine | C#-oriented, open-source 3D game engine and editor | https://github.com/FlaxEngine/FlaxEngine |
| Murder | C# game engine/framework built around an ECS-oriented architecture | https://github.com/isadorasophia/murder |
| Kaiju | Go-based game engine project with a Vulkan-oriented rendering direction | https://github.com/KaijuEngine/kaiju |

### 2. 2D sprites, animation, and game-art generation

| Project | What it is | Official repository |
|---|---|---|
| Agent Sprite Forge | Agent skill/tooling for generating sprite sheets, transparent frames, GIFs, and layered maps | https://github.com/0x0funky/agent-sprite-forge |
| sprite-gen | Sprite and animation-atlas generation tooling | https://github.com/aldegad/sprite-gen |
| Sprite Stacking | Tooling for creating rotatable faux-3D sprites from stacked pixel-art views | https://github.com/danielwh2/sprite-stacking |
| Sprite Glow | Unity sprite glow effect/package | https://github.com/elringus/sprite-glow |

### 3. Maps, terrain, and procedural worlds

| Project | What it is | Official repository |
|---|---|---|
| Fantasy Map Generator | Procedural fantasy map generation and editing | https://github.com/Azgaar/Fantasy-Map-Generator |
| Arnis | Procedural Minecraft world generation from real-world geographic data | https://github.com/louis-e/arnis |
| TerraForge3D | Procedural 3D terrain generation application | https://github.com/Jaysmito101/TerraForge3D |
| ALIEN | GPU-oriented artificial-life / particle simulation environment | https://github.com/chrxh/alien |

### 4. Shaders, audio, and agent workflows

| Project | What it is | Official repository |
|---|---|---|
| shader-skills | Reusable shader-development skills and references for coding agents | https://github.com/gokayfem/shader-skills |
| earshot | Audio/SFX tooling with CLI, Python, and MCP-oriented workflows | https://github.com/Leonxlnx/earshot |
| Audio Studio MCP | MCP server/project for audio-production workflows | https://github.com/kanaworksai-hue/audio-studio-mcp |
| Gamedev Agent Skills | Curated collection of agent skills for game development | https://github.com/gamedev-skills/awesome-gamedev-agent-skills |

### 5. AI-assisted game creation, samples, publishing, and tabletop

| Project | What it is | Official repository |
|---|---|---|
| OpenGame | AI-assisted game-development/studio workflow | https://github.com/nexu-io/opengame |
| OhMyGame | AI-assisted game creation workspace | https://github.com/WhiteTowerAI/ohmygame |
| Unity Boss Room | Unity multiplayer co-op sample project | https://github.com/Unity-Technologies/com.unity.multiplayer.samples.coop |
| itch | Open-source itch.io desktop application | https://github.com/itchio/itch |
| Tabletop Club | Open-source virtual tabletop application | https://github.com/drwhut/tabletop-club |

### Selection and compatibility notes

- Treat the three engine foundations above as separate engine choices. Do not assume a project written for one can be dropped into another.
- Sprite and map-generation tools generally produce assets or intermediate data; confirm export formats, licensing, and runtime compatibility before adopting their output.
- Unity Boss Room is a Unity sample, not a general-purpose multiplayer library.
- Audio and agent tools may require their own runtimes, services, or MCP hosts. Review their READMEs and dependency/security posture before enabling them.
- This catalog records links for evaluation. It does **not** install dependencies, execute third-party code, or imply that any project has been integrated or tested here.
