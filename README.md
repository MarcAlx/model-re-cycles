# model:re:cycles

![Boot screen with the version at the top right](./docs/manual/model-re-cycles/img/boot-screen.png)

A firmware mod for the [Elektron Model:Cycles](https://www.elektron.se/explore/modelcycles), adding machines and effects and changing parts of the user interface. Check the full manual [here](./docs/manual/model:re:cycles/manual.md).

**This project is unofficial and is not endorsed by [Elektron](https://www.elektron.se). Official firmware files and pre-built `.syx` files are not stored in this repository.**

**Main features**

- **34 machines**: Elektron's six, plus 28 added ones: Elektron Syntakt (SD VINTAGE, CP VINTAGE, SY TOY, SY BITS, SY SWARM), classic drum machines (909, 808, 606, 707 percussion), a rumble kick, modal
  metal, an additive drum voice, acid and growl basses, Braids, virtual-analog, cross-mod, 6-operator FM, a pad, a
  supersaw, a sampler, granular and wavetable engine that play your own samples, and a MIDI machine that plays your
  other gear.
- **A filter and an insert effect on every track**, a sidechain, a master DJ EQ, 6-channel USB audio, an LFO
  polarity switch, Turing Machine LFO waves for looping melodies, a second LFO on every track, an arpeggiator with chords, gate and latch, a CPU monitor and CPU budget, and quality-of-life
  changes to the screens.

> [!CAUTION]
> Current status WIP, only tested in digiemu; Everything here is highly exprimental with no guarantee over quality, reliability, stability. Using this tool is at your own risk, it may void your warranty and elektron will probably not help you in any kind of way. If you don't know what you are doing pass your way.

This repo doesn't provide a web flasher, making work requires you some knowledge and patience. Read this readme carrefully.

Basically using this repo consists in 6 major steps: 

1. Run `./scripts/init.sh` to download the required files and prepare the toolchain.
2. Run `./scripts/build.sh` to create JSON patches.
3. Run `./scripts/patch.sh` to apply the patches to the official OS.
4. Run `./scripts/test.sh` to check the modified firmware in digiemu. (this may print fail, still under investigations @see [roadmap](#roadmap))
5. Running `output/syx/model-re-cycles.syx` in digiemu
6. Install `output/syx/model-re-cycles.syx` on the Model:Cycles.

> [!NOTE]  
> Everything here was possible thanks to the work of [m_reilly](https://github.com/mbreilly) on [MCTE](https://github.com/mbreilly/Modded_cycles_techno_edition) and [18nelli18](https://github.com/18nelli18) on [Modded-Cycles](https://github.com/18nelli18/Modded-Cycles). Check all license in this README section: [License and attribution](#license-and-attribution)

> [!TIP]
> toolchain mainly tested on macOS

> [!IMPORTANT]  
> Despite being developped by AI Agents, this project is organised and supervised by a human. AI here is used as a tool to achieve technical goals, not as a creative director.

**Core philosophy**

- No Elektron firmware data stored here, including in JSON patches
- No web flasher
- Clean, structured repository
- No optional (it's all or nothing)
- Self documented
- Simplicity: no complex workflow/tooling/structure

## Getting started

1. Clone this repository with its submodules.

2. Download the required files (apps, manuals, firmwares) and prepare the toolchain:

```sh
./scripts/init.sh
```

> [!NOTE]
>  n.b Docker Desktop (macOS) or Docker Engine (Linux) must be installed and running.

## Usage

### 1. Generate JSON patches

```sh
./scripts/build.sh
```

The JSON files are written to `output/patches/`. The builder generates the patch set as json files.

### 2. Apply the JSON patches

```sh
./scripts/patch.sh
```

This applies the compatible default patch set to `tools/official-firmwares/model-cycles_OS1.13.syx` and writes `output/syx/model-re-cycles.syx`. The patcher checks the input OS, expected original bytes, patch conflicts, and rebuilt container integrity. The output firmware is local and should not be committed or redistributed.

### 3. Test the firmware in digiemu

Run the headless Model:Cycles emulator check from the Docker image:

```sh
./scripts/test.sh
```

The script prepares digiemu's Python 3.12 environment and patched Unicorn engine inside Docker, then boots and checks the modified firmware against the official OS. The report and emulator data are written under `output/digiemu-docker-home/`; the Python environment is in `output/digiemu-docker-venv/`. The first run may take several minutes while Docker installs dependencies and the emulator boots.

## Developping

### Preview/update boot-screen image

To update `docs/manual/model-re-cycles/img/boot-screen.png` run:

```sh
./scripts/render-boot-preview.sh
```

> [!NOTE]
> This script create a gif of the bootanim to `output/bootanim`.

### 4. Install firmware

1. Back up your projects, patterns, and presets using [Elektron Transfer](https://www.elektron.se/support-downloads/transfer).
2. In Elektron Transfer, open the `SYSEX TRANSFER` page and follow the on-screen instructions to send `output/syx/model-re-cycles.syx`.

### Misc

#### Going back to the official firmware

First set any track to one of the six first stock machines. Then use [Elektron Transfer](https://www.elektron.se/support-downloads/transfer) to send the original `model-cycles_OS1.13.syx` from its `SYSEX TRANSFER` page.

#### Troubleshooting

If a Model:Cycles ever stops starting, it can always be recovered from its startup menu (`FUNC` + power on, then `TRIG 4`). That menu only listens to the **MIDI IN** port.

1. Turn the Model:Cycles off. Connect the MIDI interface output to its MIDI IN.

2. Hold FUNC and turn the machine on: the STARTUP MENU appears.

3. Press TRIG 4 (OS UPGRADE). The screen shows READY TO RECEIVE.

4. In [Elektron Transfer](https://www.elektron.se/support-downloads/transfer), choose `Recovery Mode` on the `SYSEX TRANSFER` page and follow the on-screen instructions.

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
📄 README.md → this file
```

## Roadmap

1. Investigate the failure at the end of `./scripts/test.sh`. n.b original MCTE also fails in digiemu `Check Firmware`.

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

This work is based on MCTE and Modded-Cycles, both distributed under the MIT License, along with the upstream components listed above. Their license texts and attributions are retained with the corresponding source files.