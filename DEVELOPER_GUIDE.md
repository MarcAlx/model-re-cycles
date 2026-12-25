# Developer guide

This contains some info about developing in this repo.


## Repo structure

```
📂 deps → required sub dependencies needed to build the project
📂 docs → both official and project documentations
📂 output → where build results are stored (built by both `build.sh` and `patch.sh`)
📂 references → any projects worth inspiring (inited by `git submodules`)
📂 scripts → scripts used to interact with the project
📂 src → source code (machines, tweaks, FX...)
📂 tools → any tools and firmwares needed to work (downloaded by `init.sh` and inited by `git submodules`)
📄 .gitignore → files excluded from git
📄 .gitmodules → information to get subprojects
📄 AGENTS.md → information for AI agents
📄 LICENSE → copyright and licensing info
📄 metadata.json → various info about this mod (used by bootanim)
📄 DEVELOPER_GUIDE.md → this file
📄 README.md → id card of the project
```

## Preview/update boot-screen image

To update `docs/manual/model-re-cycles/img/boot-screen.png` run:

```sh
./scripts/render-boot-preview.sh
```

> [!NOTE]
> This script create a gif of the bootanim to `output/bootanim`.