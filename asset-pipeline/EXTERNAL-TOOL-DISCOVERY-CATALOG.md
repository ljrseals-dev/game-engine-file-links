# External Asset, Engine & Tool Discovery Catalog

Status: discovery and evaluation register. Inclusion is not adoption, approval, installation, execution, or commercial-use clearance.
Review date: 2026-12-31
Scope: asset creation, asset processing, game engines, rendering, physics, audio, multiplayer, MCP/agent workflows, and automated testing.

## 1. Decision policy

Use exactly these dispositions:
- `candidate_review`: promising first-party project candidate; not yet approved for integration.
- `research_only`: retain as a research/reference lead; do not integrate or execute until required checks are complete.
- `restricted_review_required`: licensing, territory, acceptable-use, or other restrictions require explicit legal/security review before any use.
- `not_admitted_unverified`: exact repository identity, current status, or source evidence is insufficient; do not add as an actionable dependency.
- `approved_for_pilot`: reserved for a later human-approved, pinned, tested pilot. No entry in this document currently has this status.

For every candidate:
1. Pin an immutable commit or release before testing.
2. Review software, model, weights, dataset, bundled asset, font, sound, and transitive dependency terms separately.
3. Record SHA-256 for downloaded artifacts and model weights; hashes identify bytes, not authenticity, ownership, safety, or truth.
4. Inspect install/build scripts, network access, telemetry, executable payloads, MCP permissions, and dependency supply chain.
5. Prefer offline operation, but still use a disposable sandbox and least privilege.
6. Do not execute external code or install dependencies during discovery.
7. Engine compatibility remains `not_assessed` until a version-pinned adapter test passes on the named target.
8. Unknown rights remain unresolved; never infer commercial-use permission from an MIT software license when the asset/model/data terms differ.

## 2. Asset authoring, procedural generation & VFX

| Project | Repository / source | Purpose and pipeline role | Rights / technical notes | Disposition |
|---|---|---|---|---|
| OpenGameKit | https://github.com/selimagirel/OpenGameKit | Local-first pixel-art/retro asset studios: effects, sprites, tiles, UI and procedural audio; SDK/CLI/agent workflow. | Upstream identifies MIT software but separates supplied character artwork rights and third-party notices. Review presets, characters, sounds and notices per asset. | `candidate_review` |
| TsubuNova | https://github.com/HarukiExplorer/tsubunova | Browser VFX authoring with particles/shaders; JSON project and transparent PNG flipbook/engine exports. | Upstream describes offline editing and engine exports. Review current license, dependency notices, sound credits and release bundle before use. | `candidate_review` |
| Pixelorama | https://github.com/Orama-Interactive/Pixelorama | Pixel-art, sprites, tiles, animation and batch/export workflow. | Upstream states MIT for software; inspect extensions and bundled resources separately. | `candidate_review` |
| Blockbench | https://github.com/JannisX11/blockbench | Low-poly model and pixel-texture authoring; exports standardized 3D formats and game-specific formats. | Plugin and exported content rights require separate checks; pin application and plugin versions. | `research_only` |
| LDtk | https://github.com/deepnight/ldtk | 2D level editor and structured level data export. | Treat editor, extensions, sample content and export schema as separate review items. | `research_only` |
| three.quarks | https://github.com/Alchemist0823/three.quarks | Three.js particle/VFX runtime; browser preview and web runtime integration candidate. | MIT noted upstream; version-pin Three.js and test renderer/API compatibility. Not a native C++ or Dreamcast adapter. | `candidate_review` |
| three.quarks-editor (archived) | https://github.com/Alchemist0823/three.quarks-editor | Historical particle editor for three.quarks. | Upstream marks this repository archived; do not choose it for new production integration. | `research_only` |
| Sprite Stacking | https://github.com/danielwh2/sprite-stacking | Faux-3D sprite-stack authoring/processing. | Confirm current maintenance, export contract, code license and sample asset rights before use. | `research_only` |
| Sprite Glow | https://github.com/elringus/sprite-glow | Unity sprite glow effect/package. | Unity-specific; verify package license, Unity version, render-pipeline compatibility and sample asset rights. | `research_only` |
| Agent Sprite Forge | https://github.com/0x0funky/agent-sprite-forge | Agent-assisted sprite-sheet and frame generation workflow. | Review prompts, model/provider requirements, generated asset provenance, tool permissions and license before execution. | `research_only` |
| sprite-gen | https://github.com/aldegad/sprite-gen | Sprite and animation-atlas generation. | Verify repository state, implementation, license and reproducible export behavior. | `research_only` |
| OpenGame | https://github.com/nexu-io/opengame | AI-assisted game-development/studio workflow. | Broad toolchain; evaluate exact modules and external service/network dependencies separately. | `research_only` |
| OhMyGame | https://github.com/WhiteTowerAI/ohmygame | AI-assisted game-creation workspace. | Verify project status, license, agent execution boundaries and asset rights. | `research_only` |
| TerraForge3D | https://github.com/Jaysmito101/TerraForge3D | Procedural terrain creation. | Review build/runtime dependencies, generated terrain data provenance and target export formats. | `research_only` |
| Fantasy Map Generator | https://github.com/Azgaar/Fantasy-Map-Generator | Procedural fantasy map authoring. | Review source license, generated map/data terms, assets and export formats before commercial reuse. | `research_only` |

## 3. 3D generation, rigging & geometry

| Project | Repository / source | Purpose and pipeline role | Rights / technical notes | Disposition |
|---|---|---|---|---|
| UniRig | https://github.com/VAST-AI-Research/UniRig | Automated 3D skeleton generation and skinning. | Main repository lists MIT; model checkpoints, datasets and nested components require separate rights review. Upstream documents CUDA and at least 8 GB VRAM for generation. README identifies SkinTokens as successor research. | `research_only` |
| SkinTokens | https://github.com/VAST-AI-Research/SkinTokens | Successor research lead for unified rigging/skinning. | Add only after verifying exact repository availability, license, model/checkpoint/data terms, requirements and pinned release. | `research_only` |
| Hunyuan3D-2 | https://github.com/Tencent-Hunyuan/Hunyuan3D-2 | Image/text-to-3D asset generation. | Tencent Hunyuan 3D 2.0 Community License is not MIT/Apache. Its defined Territory excludes the EU, UK and South Korea. Review current license, acceptable-use policy, distribution/derivative clauses, model weights and NOTICE. | `restricted_review_required` |
| Blender | https://github.com/blender/blender | 3D modeling, rigging, animation, simulation, rendering and conversion authoring. | Official GitHub mirror; review Blender release, bundled components, add-ons and asset licenses. Not a runtime dependency by default. | `research_only` |
| glTF-Transform | https://github.com/donmccurdy/glTF-Transform | glTF/GLB validation, editing and optimization pipeline. | Pin CLI/SDK and optional codecs; validate extensions and output against the target importer. | `research_only` |
| three-mesh-bvh | https://github.com/gkjohnson/three-mesh-bvh | BVH acceleration for Three.js geometry and spatial queries. | Three.js/web-specific library; not a native C++ engine dependency without a separate implementation. | `research_only` |
| world-kit | https://github.com/iamnbutler/world-kit | Modular 3D pixel-art building kit and Blender-to-GLB workflow. | Review individual model/texture rights and output metadata; do not assume all bundled assets have identical terms. | `research_only` |

## 4. Engine, renderer & runtime alternatives

These are alternatives or separate runtime families, not a combined engine stack.

| Project | Repository | Role | Disposition |
|---|---|---|---|
| Godot | https://github.com/godotengine/godot | General-purpose game engine; 2D/3D and multiple export targets. | `research_only` |
| Phaser | https://github.com/phaserjs/phaser | 2D HTML5 game framework. | `research_only` |
| Bevy | https://github.com/bevyengine/bevy | Rust ECS-oriented game engine. | `research_only` |
| Babylon.js | https://github.com/BabylonJS/Babylon.js | Web 3D engine and rendering framework. | `research_only` |
| Three.js | https://github.com/mrdoob/three.js | Web 3D rendering library. | `research_only` |
| PixiJS | https://github.com/pixijs/pixijs | 2D rendering engine for web. | `research_only` |
| PlayCanvas | https://github.com/playcanvas/engine | Web-first 3D engine. | `research_only` |
| Flax Engine | https://github.com/FlaxEngine/FlaxEngine | C#-oriented 3D engine/editor. | `research_only` |
| Murder | https://github.com/isadorasophia/murder | C# ECS-oriented game framework. | `research_only` |
| Kaiju | https://github.com/KaijuEngine/kaiju | Go game engine project. | `research_only` |
| Unity Boss Room | https://github.com/Unity-Technologies/com.unity.multiplayer.samples.coop | Unity multiplayer co-op sample, not a standalone engine. | `research_only` |
| Unrealistic Engine | https://github.com/ljrseals-dev/Unrealistic-Engine | Existing target runtime: header-only C++17 CPU/software-rendering engine. | Existing internal target; do not imply third-party compatibility without adapter evidence. |
| game-engine-files | https://github.com/ljrseals-dev/game-engine-files | Related engine workspace with lifecycle, physics, animation and editor work. | Existing internal project; evaluate interfaces before crossover. |

## 5. Physics, rendering effects & animation

| Project | Repository | Role / notes | Disposition |
|---|---|---|---|
| Rapier | https://github.com/dimforge/rapier | Physics; TypeScript bindings are under `typescript/`. The old `dimforge/rapier.js` repo is archived. | `research_only` |
| Jolt Physics | https://github.com/jrouwe/JoltPhysics | C++ physics engine; evaluate build footprint, license and target platform support. | `research_only` |
| pmndrs/postprocessing | https://github.com/pmndrs/postprocessing | Three.js post-processing effects; web-specific, not a drop-in native C++ effect stack. | `research_only` |
| procedural-anim | https://github.com/ljrseals-dev/procedural-anim | Internal procedural animation primitives. | Existing internal reference. |
| ALIEN | https://github.com/chrxh/alien | GPU-oriented artificial-life and particle simulation environment. | `research_only` |

## 6. Audio, multiplayer & publishing

| Project | Repository | Role / notes | Disposition |
|---|---|---|---|
| Tone.js | https://github.com/Tonejs/Tone.js | Web Audio framework for interactive sound/music. | `research_only` |
| ZzFX | https://github.com/KilledByAPixel/ZzFX | Compact procedural sound-effects library. | `research_only` |
| earshot | https://github.com/Leonxlnx/earshot | Audio/SFX tooling with CLI/Python/MCP-oriented workflows. | `research_only` |
| Audio Studio MCP | https://github.com/kanaworksai-hue/audio-studio-mcp | MCP audio-production workflow. Treat tool access and file writes as privileged. | `research_only` |
| Colyseus | https://github.com/colyseus/colyseus | Multiplayer game server/room framework. | `research_only` |
| Nakama | https://github.com/heroiclabs/nakama | Multiplayer/backend services for games. | `research_only` |
| itch desktop app | https://github.com/itchio/itch | Desktop client for itch.io publishing/distribution workflows. | `research_only` |
| Tabletop Club | https://github.com/drwhut/tabletop-club | Virtual tabletop application. | `research_only` |

## 7. MCP, AI-agent and development workflow tools

MCP servers and agent skills are privileged automation surfaces. Do not enable them by default; inspect tool schemas, file/network access, command execution, authentication and prompt-injection boundaries.

| Project | Repository | Role / notes | Disposition |
|---|---|---|---|
| Godot MCP | https://github.com/Coding-Solo/godot-mcp | Godot editor/project automation integration. | `research_only` |
| Unity MCP | https://github.com/CoplayDev/unity-mcp | Unity editor automation integration. | `research_only` |
| Blender MCP | https://github.com/ahujasid/mcp-for-blender | Blender automation via add-on and local MCP server. Upstream documents a local socket; keep localhost-only and inspect safe-mode/script execution controls. | `research_only` |
| Gamedev Agent Skills | https://github.com/gamedev-skills/awesome-gamedev-agent-skills | Agent skill collection for game development. | `research_only` |
| shader-skills | https://github.com/gokayfem/shader-skills | Shader-development agent skills/references. | `research_only` |
| Codex CLI | https://github.com/openai/codex | Coding agent CLI. | `research_only`; not an asset runtime dependency |
| OpenAI Skills | https://github.com/openai/skills | Reusable agent skills. | `research_only`; inspect each skill before enabling |
| OpenAI Plugins | https://github.com/openai/plugins | Plugin-related repository/reference. | `research_only`; not a game-engine dependency |

## 8. Testing, browser automation & integration support

| Project | Repository | Role / notes | Disposition |
|---|---|---|---|
| Playwright | https://github.com/microsoft/playwright | Browser automation and visual/end-to-end regression testing. | `candidate_review` |
| React Three Fiber | https://github.com/pmndrs/react-three-fiber | React renderer for Three.js; optional web preview track, not native engine rendering. | `research_only` |
| Drei | https://github.com/pmndrs/drei | Helpers for React Three Fiber. | `research_only` |
| Zustand | https://github.com/pmndrs/zustand | React state management; optional editor/UI layer only. | `research_only` |
| uikit | https://github.com/pmndrs/uikit | 3D UI components for Three.js. | `research_only` |

## 9. Unverified leads — intentionally not admitted

- **AssetFurnace:** the post/description suggests local image-to-3D generation, rigging and animation, but the exact canonical repository URL has not been verified. No link is invented and no dependency is admitted.
- **Eteru VFX:** the exact canonical repository URL and current license have not been verified. No link is invented and no dependency is admitted.
- Any other link not listed above must be checked against the creator's actual post or an upstream repository before addition.

## 10. Initial integration priority

1. **2D asset interchange:** Pixelorama and OpenGameKit exports; capture source project, frames/layers, metadata and output hashes.
2. **VFX interchange:** TsubuNova JSON/PNG flipbooks; test alpha, frame order, dimensions, timing and color space.
3. **Asset conversion:** glTF-Transform and Blender in a sandbox; pin optional codecs and validate GLB outputs.
4. **Browser preview/testing:** Three.js or existing web renderer plus Playwright; keep it separate from native C++.
5. **Physics/audio/multiplayer:** select only after a concrete target project defines requirements.
6. **3D AI generation/rigging:** UniRig remains research-only; Hunyuan3D-2 remains restricted-review-required.

## 11. Dreamcast / KallistiOS / SH-4 boundary

Do not assume modern web/GPU/model tools can run on Dreamcast. The target runtime is resource-constrained KallistiOS/SH-4. Treat desktop/browser tooling as offline authoring/conversion only. A Dreamcast export adapter must emit explicitly supported formats and pass target builds, memory-budget checks, and hardware/emulator smoke tests before any compatibility claim.

## 12. Required evidence record before any approval

`canonical_url`, `observed_at`, `default_branch`, `pinned_commit`, `release_tag`, `software_license`, `model_license`, `dataset_license`, `asset_notices`, `dependency_lock_hash`, `artifact_sha256`, `network_requirements`, `offline_status`, `execution_boundary`, `hardware_requirements`, `input_formats`, `output_formats`, `engine_targets`, `compatibility_evidence`, `security_review`, `decision`, `reviewer`.

This catalog is not a legal opinion, security audit, compatibility report, or claim that any listed tool has been installed, executed, or integrated.
