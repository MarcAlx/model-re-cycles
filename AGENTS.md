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
- `official-firmwares/` is the user's local location for official Model:Cycles
  and optional Syntakt OS files.
- `output/` contains generated patch JSON, modified firmware, and emulator
  artifacts. It is local build output.

## MCTE and Syntakt machines

Without a Syntakt OS, the builder generates the standard MCTE machine set.
When a supported Syntakt OS (1.41 or 1.42) is supplied, the builder instead
copies the selected Syntakt engines into the Model:Cycles firmware. The
combined set includes the five Syntakt engines (SD VINTAGE, CP VINTAGE, SY TOY,
SY BITS, and SY SWARM by default) together with MCTE's MACRO and ACID machines.
MACRO is compiled from `deps/eurorack`; the Syntakt machine patch records copy
ranges and relocations, while the patcher reads the user's Syntakt OS again
when applying it. The Syntakt set replaces the aggregate MCTE machine patch
because both change the same machine table. Other compatible MCTE patches can
still be generated and applied alongside it.

Typical workflow:

1. Put the official Model:Cycles OS 1.13 in `official-firmwares/`. To include
   Syntakt engines, also put one supported Syntakt OS there.
2. Run `./scripts/build.sh` to generate JSON patches.
3. Run `./scripts/patch.sh` to create `output/syx/model-re-cycles.syx`.
4. Run `./scripts/test.sh` to boot the resulting firmware in digiemu.

## Protected content

Do not edit these folders or their contents:

- `official-firmwares/`
- `references/`
- `tools/`
- `deps/`
