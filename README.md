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
| [Rapier TypeScript bindings](https://github.com/dimforge/rapier/tree/master/typescript) | JavaScript/TypeScript physics simulation (maintained location) | https://github.com/dimforge/rapier/tree/master/typescript |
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
| Rapier TypeScript bindings | Physics engine bindings for JavaScript/WebAssembly (maintained location) | https://github.com/dimforge/rapier/tree/master/typescript |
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

---

## Repository scope and status

This repository contains curated references plus the packaged demo/artwork files listed above. The presence of a ZIP, image, or external link does not establish that a game is production-ready or that an external project is installed or integrated. The native Unrealistic Engine remains a header-only C++17 CPU/software-rendering runtime; browser tooling is a separate optional track.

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
