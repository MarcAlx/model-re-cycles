# Repository guide

This repository builds and applies patches for the Elektron Model:Cycles OS.
It is inspired by Modded Cycles Techno Edition (MCTE): many of the standard
firmware changes and machine additions follow or adapt MCTE work. The project
generates JSON patch descriptions from the user's official firmware files;
those JSON files are then applied to produce a modified `.syx` firmware.
Official firmware files are not included in the repository.

## Structure

- `src/builder/build.py` orchestrates patch generation and writes JSON files to
  `output/patches/`.
- `src/builder/inputs/` contains hand-maintained JSON patches. The builder's
  Python generators and machine payload sources live under `src/builder/tools/`.
- `src/patcher/patch.py` applies selected JSON patches to the official
  Model:Cycles OS and writes the rebuilt firmware under `output/syx/`. Its
  `mtlib/` package handles SysEx containers and compression.
- `scripts/` provides the build, patch, test, and toolchain setup entry points.
  The Docker image supplies the cross-compilers and Python build environment.
- `deps/eurorack/` supplies the Eurorack/Braids sources used to compile MCTE's
  MACRO machine; the build also needs its `stmlib` submodule.
- `references/MCTE/` holds upstream reference patches used for comparison.
- `official-firmwares/` is the user's local location for the official
  Model:Cycles OS file.
- `output/` contains generated patch JSON, modified firmware, and emulator
  artifacts. It is local build output.

## MCTE machines

The builder and patcher follow the MCTE Model:Cycles OS 1.13 patch set. The
aggregate MCTE machine patch includes MACRO and ACID; MACRO is compiled from
`deps/eurorack` and its `stmlib` submodule. Keep changes compatible with the
MCTE reference patches and the existing builder/patcher split.

Typical workflow:

1. Put the official Model:Cycles OS 1.13 in `official-firmwares/`.
2. Run `./scripts/build.sh` to generate JSON patches.
3. Run `./scripts/patch.sh` to create `output/syx/model-re-cycles.syx`.
4. Run `./scripts/test.sh` to boot the resulting firmware in digiemu.

## Protected content

Do not edit these folders or their contents:

- `official-firmwares/`
- `references/`
- `tools/`
- `deps/`
