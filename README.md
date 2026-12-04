# model re:cycles

An experimental, source based Model:Cycles OS 1.13 modding workspace. MCTE's C
and assembly changes are built into JSON patch files by Python, then a separate
Python patcher applies those files to your own official firmware image.

The adapted sources and JSON builder are in `src/builder/`; the firmware patcher
is in `src/patcher/`. Upstream MCTE remains available as an untouched reference
in `references/MCTE`.

## Getting started

1. Clone this repository with its submodules.

2. Download the official `model-cycles_OS1.13.syx` and `Syntakt_OS1.42.syx` from Elektron and place your
own copy in `official-firmwares/`. Firmware images are not distributed here.

3. Build the Linux toolchain image with Docker:

```sh
./scripts/init.sh
```

Docker Desktop (macOS) or Docker Engine (Linux) must be installed and running.
The image uses Debian's `amd64` packages, which provide the m68k cross compiler;
Docker Desktop runs that image through its compatibility layer on Apple Silicon.
It includes binutils, Python 3 and the builder's Python dependencies.
`scripts/build.sh` builds the image automatically if it is missing or has the
wrong architecture. It uses only the local image and does not try to pull this
project-specific image from Docker Hub. Generated JSON patches are written to
`output/patches/` on the host.

## Usage

The two scripts find the official firmware files in `official-firmwares/`.
Run the build step first to generate JSON patches, then run the patch step to
apply them to the official Model:Cycles OS 1.13 and write one modified `.syx`
under `output/syx/`.

### 1. Generate JSON patches

```sh
./scripts/build.sh
```

The JSON files are written to `output/patches/`. With a Syntakt OS present,
the builder combines its five engines (OS 1.41 or 1.42) with MCTE's MACRO and
ACID machines. MACRO is compiled from `deps/eurorack`; `EURORACK_DIR` can
override that path. Without a Syntakt OS, the builder generates the full MCTE
machine set. The full MCTE aggregate and Syntakt engines cannot be combined:
they both replace the same machine table, and the Syntakt layout supports
seven added machines (five Syntakt engines, MACRO and ACID). The generated JSON
contains data derived from your firmware, so keep it local. Add `--check` to
compare generated patches with the MCTE references.

### 2. Apply the JSON patches

```sh
./scripts/patch.sh
```

This applies the compatible default patch set to
`official-firmwares/model-cycles_OS1.13.syx` and writes
`output/syx/model-re-cycles.syx`. When building with Syntakt machines,
the same Syntakt OS file must remain in `official-firmwares/` so the patcher
can copy the selected engine code into the Cycles firmware. The patcher checks
the input OS, expected original bytes, patch conflicts, and rebuilt container
integrity. The output firmware is local and should not be committed or
redistributed.

With the Syntakt machine set, `machine-click` and `midi-dump` are omitted from
the default patches: `midi-dump` requires `machine-click`, which conflicts with
the Syntakt machine-table replacement.

To list patches, run `python3 src/patcher/patch.py --list`. To choose particular
patches, pass `--tweaks id1,id2` to `scripts/patch.sh`; `--all` includes
experimental variants that may conflict. To change the output filename, pass
`--output path/to/file.syx`.

### 3. Test the firmware in digiemu

Run the headless Model:Cycles emulator check from the Docker image:

```sh
./scripts/test.sh
```

The script prepares digiemu's Python 3.12 environment and patched Unicorn engine
inside Docker, then boots and checks the modified firmware against the official
OS. The report and emulator data are written under `output/digiemu-docker-home/`;
the Python environment is in `output/digiemu-docker-venv/`. The first run may
take several minutes while Docker installs dependencies and the emulator boots.

### 4. Install firmware

Back up projects and samples first. Install the resulting `.syx` using Elektron
Transfer or the device's OS upgrade procedure. Follow Elektron's update
instructions and do not interrupt an update in progress. This repository does
not provide a separate recovery procedure; the device's startup menu can be
used to reinstall an official OS.

## License and attribution

This repository's original files use Apache License 2.0; see [LICENSE](LICENSE).

### Upstream components and licenses

| Project | Creator | License | Url |
|---|---|---|---|
| Modded Cycles Techno Edition (MCTE) | m_reilly, 18nelli18 and contributors | MIT | [GitHub](https://github.com/mbreilly/Modded_cycles_techno_edition) |
| Modded-Cycles | 18nelli18 and contributors | MIT | [GitHub](https://github.com/18nelli18/Modded-Cycles) |
| elektron-model-tweaks | drumkilla | MIT | [GitHub](https://github.com/drumkilla/elektron-model-tweaks) |
| elektron-firmware-tool | Marcel Bierling | MIT | [GitHub](https://github.com/mischa85/elektron-firmware-tool) |
| eurorack (Braids and Plaits) | Émilie Gillet | MIT | [GitHub](https://github.com/pichenettes/eurorack) |
| stmlib | Émilie Gillet | MIT | [GitHub](https://github.com/pichenettes/stmlib) |
| ms-multi-output | Scott Metoyer | MIT | [GitHub](https://github.com/scottmetoyer/ms-multi-output) |
| Model-TG | TinyGregAudio | MIT | [GitHub](https://github.com/TinyGregAudio/Model-TG) |
| Open303 | Robin Schmidt | MIT | [GitHub](https://github.com/RobinSchmidt/Open303) |
| [T8 / TR-808](src/builder/tools/machines/t8/LICENSE) | Modded Cycles contributors | MIT | [Modded-Cycles](https://github.com/18nelli18/Modded-Cycles) |
| [T606](src/builder/tools/machines/t606/LICENSE) | Modded Cycles contributors | MIT | [Modded-Cycles](https://github.com/18nelli18/Modded-Cycles) |
| [T707](src/builder/tools/machines/t707/LICENSE) | Modded Cycles contributors | MIT | [Modded-Cycles](https://github.com/18nelli18/Modded-Cycles) |
| [model909](src/builder/tools/machines/t9/LICENSE-model909) | DMDaudio | MIT | [GitHub](https://github.com/DMDaudio/model909) |
| [bias](src/builder/tools/machines/bias/LICENSE) | 100demons | MIT | [GitHub](https://github.com/100demons/bias) |

This work is based on MCTE and Modded-Cycles, both distributed under the MIT
License, along with the upstream components listed above. Their license texts
and attributions are retained with the corresponding source files.
