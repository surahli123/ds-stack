# Third-party skills

These skills are copied from other projects for use when working in this repository. They are not part of the ds-stack plugin, which ships only the `skills/` folder at the repository root.

| Skill | Source | Commit | Licence | Changes |
|---|---|---|---|---|
| `fireworks-tech-graph` | https://github.com/yizhiyanhua-ai/fireworks-tech-graph (`skills/fireworks-tech-graph`) | `8a6972ba36959aaf3e7d6803fe6fb560f86aa823` | MIT | `assets/samples/` (9 MB of demo images) left out |
| `excalidraw-skill` | https://github.com/yctimlin/mcp_excalidraw (`skills/excalidraw-skill`) | `4104b33b0c8b97d7a30fafa88b378fe47616969b` | MIT | Licence file copied in from the repository root |

`excalidraw-skill` runs `npx -y mcp-excalidraw-server`, which downloads that package on first use and starts a local canvas server. Its `share` command uploads the scene to excalidraw.com, so do not use it for internal content.
