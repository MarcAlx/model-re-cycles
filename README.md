# model:re:cycles

![Boot screen with the version at the top right](./docs/manual/model-re-cycles/img/boot-screen.png)

![GitHub License](https://img.shields.io/github/license/marcalx/model-re-cycles?style=flat) [![](https://img.shields.io/badge/by-marcalx-blue)](https://github.com/MarcAlx) ![https://img.shields.io/badge/v-1.0.0a-red](https://img.shields.io/badge/v-1.0.0a-red) [![](https://img.shields.io/badge/changelog-yellow)](./CHANGELOG.md)

A firmware mod for the [Elektron Model:Cycles](https://www.elektron.se/explore/modelcycles), adding machines and effects and changing parts of the user interface. Check the full manual [here](./docs/manual/model-re-cycles/manual.md). The Model:Cycles is already a capable instrument. This project extends it without trying to port every feature that could be ported.

**This project is unofficial and is not endorsed by [Elektron](https://www.elektron.se). Official firmware files and pre-built `.syx` files are not stored in this repository.**

> [!CAUTION]
> Work in progress / experimental:
> - Features may be incomplete or behave unexpectedly.  
> - It may not be reliable enough for live performance.
> - The firmware has been tested in digiemu and on a model:cycles.
> - Machine order is subject to change between versions which may broke your project. 
> - Machine availability is subject to change between versions which may broke your project.
> - Use it at your own risk: installing modified firmware may void your warranty. Elektron may not provide support for issues caused by this modification. 
> - Broken features or things not working as expected/advertised may never be fixed.
> - Do not install it unless you understand the risks and know how to restore the official firmware.
> - Some fine tuning / testing for machines needs to be done.
> - [Elektron Model:Samples](https://www.elektron.se/explore/modelsamples) seems supported by other similar mods, this repository doesn't cover this usecase.

> [!NOTE]
> AI agents contributed to this project under human direction and supervision. They were used as tools to help achieve technical goals, not as creative directors.

**Main features**

- **43-machine catalog**: the six stock Model:Cycles machines, five Syntakt machines (SD VINTAGE, CP VINTAGE, SY TOY, SY BITS, and SY SWARM), and 32 additional machines. The current config enables 35 machines (six stock and 29 added); eight catalog entries are commented out. These include classic drum voices, acid and growl basses, Braids, virtual-analog and cross-mod engines, 6-operator FM, a supersaw, wave-terrain and VOSIM synthesizers, the Vlvt string ensemble, Monom mono synth, Shadow pulsar/granular synth and ELDER wavetable synth, struck physical-model sounds, chiptune synthesis, a formant speech synthesizer with 128 words, a sampler, granular and wavetable engines for your own samples, and a MIDI machine for external gear.
- **Choose machines for a build**: active rows in [machines.jsonc](src/builder/config/machines.jsonc) set the machine list and order. Comment out a row to exclude that machine. `displayname` sets the device label for added machines (up to 12 characters; a 13th runs into the scrollbar); stock labels stay fixed. MACRO and ACID are enabled in the current config but may also be commented out. The manual keeps the full 43-machine catalog and marks the eight entries currently commented out. Not all machines may fit in one build; firmware size is limited.
- The latest additions include **CHIPS**, **MAXSAW**, **TERRA**, **VOSIM**, **Vlvt**, **Monom**, **Shadow**, **ELDER**, and **SOLID**: chiptune synthesis, a seven-saw supersaw, wave-terrain and VOSIM formant synthesis, a string ensemble, a monophonic analog-style synth, a pulsar/granular synthesizer, a wavetable synth, and struck physical-model sounds.
- **Track and master processing**: a filter and insert effect on every track, sidechain, master DJ EQ, and six-channel USB audio.
- **Performance and playability tools**: a second LFO per track, LFO polarity switch, Turing Machine LFO waves, and an arpeggiator with chords, gate, and latch.
- **Interface and monitoring changes**: CPU monitor and budget, plus quality-of-life improvements to the screens.

## Core philosophy

- Extend Model:Cycles capabilities while keeping the original workflow and character
- Added feature should bring value to the project and be CPU efficient
- No Elektron firmware data is stored in this repository, including in JSON patches
- No web flasher
- A clean, well-structured repository
- One firmware build from the selected [machine list - machines.jsonc](src/builder/config/machines.jsonc)
- Documentation kept alongside the project
- A simple developer workflow with minimal tooling and structure

## Getting started

This repository has no web flasher. Building and installing the firmware requires a few command-line steps. Follow the instructions below in order.

### Setup

(required once) Run `./scripts/init.sh` to download the required files and prepare the toolchain.

### Building and testing

1. Run `./scripts/build.sh` to generate JSON patches that describe the firmware modifications.
2. Run `./scripts/patch.sh` to apply the patches to the official OS.
3. Run `./scripts/test.sh` to check the modified firmware (this may print fail, still under investigations @see [roadmap](#roadmap)) The following lines are the one to ensure to prevent any recovery failure: `Stock  bootloader passed`, `Build  bootloader passed`.
4. Test the firmware in emulator, open digiemu from `tools/apps`, choose `Add Firmware`, select `output/syx/model-re-cycles.syx`, then choose `Play`.

### Installing

Connect your Model:Cycles via USB to your computer.

n.b if you are using another mod [go back first to the official firmware](#going-back-to-the-official-firmware).

Using [Elektron Transfer](https://www.elektron.se/support-downloads/transfer):

1. Back up your projects, patterns, and presets 

2. Open the `SYSEX TRANSFER` page and follow the on-screen instructions to send `output/syx/model-re-cycles.syx`.

### Going back to the official firmware

First set any track to one of the six first stock machines. Then use [Elektron Transfer](https://www.elektron.se/support-downloads/transfer) to send the original `model-cycles_OS1.13.syx` from its `SYSEX TRANSFER` page.

### Troubleshooting

If a Model:Cycles ever stops starting, it can always be recovered from its startup menu (`FUNC` + power on, then `TRIG 4`). That menu only listens to the **MIDI IN** port.

1. Turn the Model:Cycles off. Connect the MIDI interface output to its MIDI IN.

2. Hold FUNC and turn the machine on: the STARTUP MENU appears.

3. Press TRIG 4 (OS UPGRADE). The screen shows READY TO RECEIVE.

4. In [Elektron Transfer](https://www.elektron.se/support-downloads/transfer), choose `Recovery Mode` on the `SYSEX TRANSFER` page and follow the on-screen instructions.

## Roadmap

1. Investigate the failure at the end of `./scripts/test.sh`. n.b original MCTE also fails in digiemu `Check Firmware`.

2. ~~Porting machines from other mods~~

3. Add more FX from other mods

4. Bringing new machines, first to come Noisier (a noise engine)

5. Adding a unique icon to each machine (aside from stock ones)

6. Ensure human readable code: structured / commented / with conventions

## License and attribution

This repository's original files use Apache License 2.0; see [LICENSE](LICENSE).

> [!IMPORTANT]
> This work is based on [MCTE](https://github.com/mbreilly/Modded_cycles_techno_edition), by [m_reilly](https://github.com/mbreilly), and [Modded-Cycles](https://github.com/18nelli18/Modded-Cycles), by [18nelli18](https://github.com/18nelli18), both distributed under the MIT License, as well as the upstream components listed above. Their license texts and attributions are retained with the corresponding source files. This project would not have been possible without their work and the contributions of the wider community.

### Upstream components and licenses

| Project | Creator | License | URL |
|---|---|---|---|
| Modded Cycles Techno Edition (MCTE) | m_reilly, 18nelli18 and contributors | MIT | [GitHub](https://github.com/mbreilly/Modded_cycles_techno_edition) |
| MCTE machine licenses: [ACID](src/builder/tools/machines/acid/LICENSE), [ATMOS](src/builder/tools/machines/atmos/LICENSE), [DX](src/builder/tools/machines/dx/LICENSE), [EMPTY](src/builder/tools/machines/empty/LICENSE), [GROWL](src/builder/tools/machines/growl/LICENSE), [MACRO](src/builder/tools/machines/macro/LICENSE), [MIDI](src/builder/tools/machines/midi/LICENSE), [RUMBL / VACF / METL2 / XMOD](src/builder/tools/machines/mutable/LICENSE), [SAMPLER / GRANULAR / WAVETABLE](src/builder/tools/machines/smp/LICENSE) and [UBSAW](src/builder/tools/machines/ubersaw/LICENSE) | MCTE contributors | MIT | [MCTE](https://github.com/mbreilly/Modded_cycles_techno_edition) |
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
| SuperModel machines: [SPEAK](src/builder/tools/machines/speak/LICENSE), [Shadow](src/builder/tools/machines/shadow/LICENSE) and [ELDER](src/builder/tools/machines/elder/LICENSE) | AveyCole and contributors | MIT | [SuperModel](https://github.com/AveyCole/Supermodel) |
| MODEL27 machines: [CHIPS, MAXSAW, TERRA, VOSIM and SOLID](src/builder/tools/machines/solid/LICENSE) | durchgemacht and contributors | MIT | [model27](https://github.com/durchgemacht/model27) |
| PPPCCC machines: [Vlvt](src/builder/tools/machines/vlvt/LICENSE) and [Monom](src/builder/tools/machines/monom/LICENSE) | PPPCCC / gialloinfuso | MIT | [PPPCCC M:C Mods](https://github.com/gialloinfuso/PPPCCC-M-S-Mods) |
