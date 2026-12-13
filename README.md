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
