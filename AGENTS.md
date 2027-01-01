# Repository guide

This repository builds and applies patches for the Elektron Model:Cycles OS.
It is inspired by Modded Cycles Techno Edition (MCTE): many of the standard
firmware changes and machine additions follow or adapt MCTE work. The project
generates JSON patch descriptions from the user's official firmware files;
those JSON files are then applied to produce a modified `.syx` firmware.
Official firmware files are not included in the repository. 
Every comment should be in english.

## Machine order

`src/builder/config/machines.jsonc` selects and orders machines in the
generated firmware. Comment out an active row to leave that machine out; the
JSONC reader accepts trailing commas so the last row can be disabled too.
Every machine row has a `charge` field in tenths of a percent of one audio
block; this is the fixed worst-case CPU estimate used by the MACHINES screen's
CPU budget. Every `own` and `syntakt` row must set `displayname` to the label
shown on the device; it is limited to 12 characters; a 13th character runs into
the scrollbar. Stock rows reference the six fixed stock machines. Their
`displayname` and `icon` values may remain in the config as references, but the
generator ignores them; only `charge` affects the build. Stock firmware labels
and icons stay fixed. `src/builder/tools/gen_machines.py` reads these values
from the config and emits them in firmware machine order. Keep the estimates
aligned with the CPU appendix in the manual.

`own` and `syntakt` rows may set `icon`. Omit it or set it to `null` to keep
that machine's current firmware icon. An integer from `0` to `5` selects one
of the six stock icons listed below (`0` is KICK, `1` SNARE, `2` METAL,
`3` PERC, `4` TONE, `5` CHORD). A string is a BMP basename without the
extension; for example, `"icon": "bass"` loads
`src/builder/icons/bass.bmp`. Custom BMP icons must be uncompressed 34 x 34
images with 1, 24, or 32 bits per pixel. `src/builder/tools/machine_icons.py`
embeds selected BMPs in the generated machine payload. Integer stock-icon
selections need no extra image payload. These options work for added `own` and
`syntakt` rows; Syntakt icon settings are included when the Syntakt OS is used
for the build. `gen_machines.py` carries integer Syntakt selections separately
as `syntakt_icon_indices`, because `payload.py` creates the Syntakt descriptors
when it merges the machine lists. Apply those indices during that merge, before
the optional BMP pointer override. Stock machine icons cannot be changed
through this config.

The six `type: "stock"` rows must remain active in the config. They declare
charges for the stock machines, which are always first in firmware and cannot
be reordered or disabled here; their names identify the fixed stock entries,
and only `charge` is configurable. Active `own` and `syntakt` rows select and
order added machines; comment one out to disable it. A disabled row can keep
its charge and icon as commented references, and uncommenting it makes those
values part of the config. The current config enables 32 machines (six stock
and 26 added); 11 machine rows are commented out. UBSAW remains in the
generator catalog but has no row in the JSONC config, for 12 disabled catalog
entries. MACRO and ACID are optional entries and may be commented out.

## Approximate machine payload sizes

The byte estimates below describe uncompressed firmware payload code and
initialized data, not source-file sizes or CPU `charge`. They are approximate
unless noted otherwise. Stock machines already exist in the official OS, so
their added payload is zero; this does not mean their original firmware code
has no size.

| Machine | Estimated added payload (bytes) |
|---|---:|
| KICK | 0 |
| SNARE | 0 |
| METAL | 0 |
| PERC | 0 |
| TONE | 0 |
| CHORD | 0 |
| SDVtg | ≈ 1,300 engine-specific; see shared Syntakt payload below |
| CPVtg | ≈ 1,400 engine-specific; see shared Syntakt payload below |
| SYToy | ≈ 9,000 engine-specific; see shared Syntakt payload below |
| SYBit | ≈ 5,300 engine-specific; see shared Syntakt payload below |
| SYSwm | ≈ 5,900 engine-specific; see shared Syntakt payload below |
| RUMBL | ≈ 6,000 |
| BIAS | ≈ 17,600 |
| LXR / Elixir | ≈ 42,600 |
| ACID | ≈ 6,200 |
| GROWL | ≈ 5,600 |
| MACRO | ≈ 100,300 |
| VACF | ≈ 6,200 |
| XMOD | ≈ 3,700 |
| MAXSAW | ≈ 8,500 |
| CHIPS | ≈ 7,800 |
| VOSIM | ≈ 11,600 |
| Vlvt | ≈ 10,200 |
| Monom | ≈ 7,900 |
| Shadow | ≈ 2,700 |
| ELDER | ≈ 4,200 |
| ATMOS | ≈ 5,800 |
| Mallet (`METL2`) | ≈ 5,100 |
| SPEAK | ≈ 18,600 |
| SOLID | ≈ 14,800 |
| EMPTY | ≈ 14,500 |
| MIDI | ≈ 3,600 |

The five Syntakt engine estimates count only their identifiable engine-specific
code and tables. The current extraction also carries about 179,540 bytes of
shared Syntakt code and data, plus about 3,912 bytes for the bridge. Do not
assign that shared amount independently to each engine. The regular aggregate
machine payload also has about 8,054 bytes of shared names, icons, descriptors,
and glue that are not assigned to individual machines.

These estimates use linked code ranges, compiled reference objects where
available, and the sizes of constant tables in the source. The MACRO, ACID,
Vlvt, and Monom figures correspond to their current raw generated payload
blocks. The LXR estimate includes roughly 6,000 bytes of code and 36,600 bytes
of oscillator tables, pitch data, and settings. The values do not predict each
machine's separate aPLib size: compression happens across the combined payload.

## Commented machine size estimates

These are rough uncompressed code and initialized-data estimates for disabled
catalog machines. They exclude BSS and firmware-wide compression. `TERRA` is
based on its compiled reference object; the other figures are inferred from
source code and table sizes and may be off by roughly 30 percent.

| Disabled machine | Estimated added payload (bytes) |
|---|---:|
| 808BD | ≈ 6,000 |
| 909BD | ≈ 20,000 |
| 606 | ≈ 12,000 |
| 707 | ≈ 14,000 |
| 808 | ≈ 10,000 |
| 909 | ≈ 10,000 |
| DX | ≈ 11,000 |
| TERRA | ≈ 69,900 |
| SMP | ≈ 35,000 |
| GRAN | ≈ 6,000 |
| WAVE | ≈ 4,500 |
| UBSAW* | ≈ 8,000 |

`808BD` and `808` share the T8 source and tables; `606` and `909` share the
T606 source and tables. Their individual estimates are not additive when
enabled together. `SMP`, `GRAN`, and `WAVE` share the sample subsystem and its
tables; count that common support once in a combined build. `TERRA`'s reference
object contains 69,896 bytes of text and initialized data, including its
wavetable; its BSS is excluded. *UBSAW has a generator catalog entry but no
commented row in `machines.jsonc` at present.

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

### Detailed

## Structure

- `src/builder/build.py` orchestrates patch generation and writes JSON files to
  `output/patches/`.
- `src/builder/inputs/` contains hand-maintained JSON patches. The six-channel
  patches `10-6ch-multiout.json` and `11-6ch-usbup.json` are generated during
  the build by `src/builder/tools/gen_6ch_multiout.py` and
  `src/builder/tools/relocate_6ch.py`. Their local patch data, relocation logic,
  and assembly sources live under `src/builder/tools/`. The builder's other
  Python generators and machine payload sources live there too.
- `src/builder/icons/` contains the BMP files selected by the optional `icon`
  field in `src/builder/config/machines.jsonc`.
- `src/patcher/patch.py` applies selected JSON patches to the official
  Model:Cycles OS and writes the rebuilt firmware under `output/syx/`. Its
  `mtlib/` package handles SysEx containers and compression.
- `scripts/` provides the build, patch, test, and toolchain setup entry points.
  The Docker image supplies the cross-compilers and Python build environment.
- `docs/manual/official/` and the downloaded applications in `tools/apps/` hold
  files downloaded by `scripts/init.sh`. `tools/apps/icon-designer.html` is the
  standalone browser tool for designing machine icons.
- `deps/eurorack/` supplies the Eurorack/Braids sources used to compile MCTE's
  MACRO machine; the build also needs its `stmlib` submodule.
- `references/MCTE/` holds upstream reference patches used for comparison.
- `tools/official-firmwares/` is the user's local location for the official
  Model:Cycles OS and Syntakt OS files.
- `output/` contains generated patch JSON, modified firmware, and emulator
  artifacts. It is local build output.

## Icon Designer

`tools/apps/icon-designer.html` is a self-contained icon editor for
`src/builder/icons/`. Keep it implemented with standard HTML, CSS, and
JavaScript, without external libraries or assets; all interface text is in
English. Its grid is 34 x 34 cells, with each cell rendered at 20 x 20 pixels.

- Imports JPEG, PNG, BMP, and SVG images, fits them inside the square canvas
  without changing their aspect ratio, and converts them to black and white.
- Exports an uncompressed 34 x 34, 1-bit BMP with a black and white palette,
  compatible with `src/builder/tools/machine_icons.py`.
- Point toggles on click and paints while dragging. Line, Circle, Square, and
  Round Rect are one-drag outline tools. Square allows rectangular proportions;
  Round Rect uses slightly rounded corners. Circle starts at its center and the
  drag sets its radius.
- Fill replaces the connected region under the pointer with the opposite
  color. Rotate turns the canvas by 10 degrees around its center. The four
  shift controls move the image by one cell and leave white cells at the
  exposed edge. Invert swaps black and white across the whole canvas.
- Undo and Redo keep up to 100 canvas states. Treat each click or drag as one
  history action, and include other canvas changes such as fill, rotation,
  shifts, import, invert, and clear.

## Preview/update boot-screen image

To update `docs/manual/model-re-cycles/img/boot-screen.png` run:

```sh
./scripts/render-boot-preview.sh
```

> [!NOTE]
> This script create a gif of the bootanim to `output/bootanim`.

To update the project version in `metadata.json` and the version badge in
`README.md`, then regenerate the boot-screen preview, run:

```sh
./script/update-version-number.sh "1.2.0b"
```

Pass the new version as the only argument. The script updates both version
references and runs `scripts/render-boot-preview.sh` afterward.

## MCTE machines

The builder and patcher follow the MCTE Model:Cycles OS 1.13 patch set. The
aggregate generator supports MACRO and ACID as optional entries; MACRO is
compiled from `deps/eurorack` and its `stmlib` submodule when enabled. Keep changes compatible with the
MCTE reference patches and the existing builder/patcher split.

## Syntakt integration

Five Syntakt DSP machines (**SD VINTAGE** / `SDVtg`, **CP VINTAGE** / `CPVtg`,
**SY TOY** / `SYToy`, **SY BITS** / `SYBit`, **SY SWARM** / `SYSwm`) are
integrated **in addition to** the 22 MCTE machines, SPEAK, Shadow, ELDER and LXR from SuperModel,
five MODEL27 machines and two PPPCCC machines (44 in the full machine catalog: 6 stock + 5 Syntakt + 22 MCTE + 4 SuperModel + 5 MODEL27 + Vlvt + Monom; the current config enables 36), keeping the two-step JSON
patch workflow with no Elektron bytes stored in the JSON files.

### Syntakt digital machine coverage

The Syntakt manual's A.2 digital machines map to the Model:Cycles as follows.
The six original Cycles engines are already present; five additional digital
Syntakt engines are ported. `SP TWINSHOT` is the only remaining digital engine
not ported: its playback code is present in the Syntakt audio firmware, but it
depends on factory samples that are absent from the OS file. The reference
analysis estimates that the sample bank would also exceed the remaining space
in the Cycles firmware image. See
`references/Modded-Cycles/notes/24-moteurs-restants.md`.

| Syntakt digital machine | Model:Cycles status |
|---|---|
| BD MODERN | Existing stock engine |
| SD BASIC | Existing stock engine |
| SD VINTAGE | Ported as `SDVtg` |
| PC CARBON | Existing stock engine |
| CP VINTAGE | Ported as `CPVtg` |
| CY ALLOY | Existing stock engine |
| SY BITS | Ported as `SYBit` |
| SY TONE | Existing stock engine |
| SY CHORD | Existing stock engine |
| SY TOY | Ported as `SYToy` |
| SY SWARM | Ported as `SYSwm` |
| SP TWINSHOT | Not ported: factory samples are absent from the OS file and too large for the available firmware space |

The other Syntakt machines listed in its full catalog are analog voices. Their
firmware contains circuit control and calibration code, not standalone digital
synthesis engines that can be copied to the Model:Cycles. Recreating them
would require new software synthesis implementations and would not be an exact
port.

- **Extraction & relocation**: `src/builder/tools/os_dsp.py` unpacks and
  SHA-256-verifies section 7 of `tools/official-firmwares/Syntakt_OS1.42.syx` (or
  1.41). `src/builder/tools/syntakt_engines.py` analyzes, relocates, and builds
  the SRAM/SDRAM layout for the 5 engines.
- **Boot & bridge**: `src/builder/tools/machines/syntakt_bridge/` (`stub.S`
  stage 2 `BOOT2` and `bridge_engines.c`) decompresses the payload to
  `0x43000000`, moves stock `CHORD` wavetables out of internal SRAM into SDRAM
  (`CHORD_AT`), copies Syntakt code, tables, and voice states into `CHORD_BANKS`
  in SRAM, and dispatches engines 6–10. In `compile_gov`
  (`src/builder/tools/gen_machines.py`), Syntakt source addresses are mapped
  through `lay['move']` (not `lay['run']`). Because Syntakt occupies
  `CHORD_BANKS`, `sram_cache` is compiled with `-DSC_DISABLED` (`sc_tick` is a
  no-op `rts`).
- **Payload compression**: `src/builder/tools/aplib_grow.py` and
  `src/patcher/aplib_grow.py` add `pack_dense()` (bit-cost-aware, lazy-matching
  Elektron aPLib packer verified by `aplib.depack`), fitting the combined
  918 912 B payload in 329 944 B compressed (ending at `0x401faa18`, 21 992 B
  below the `0x40200000` limit). Plain `aplib_grow.pack()` is kept for MCTE
  reference builds.
- **Patcher & scripts**: `src/builder/build.py` and `scripts/build.sh` pass
  `--syntakt tools/official-firmwares/Syntakt_OS1.42.syx` and clean stale `24-*.json`
  files before writing `output/patches/`. `src/patcher/patch.py` and
  `scripts/patch.sh` default to `output/patches/`, resolve `"syntakt": [lo, hi]`
  payload parts from `--syntakt`, use `pack_dense()` for Syntakt payloads, and
  keep compatibility with `--tweaks-dir references/MCTE/...`.

## MODEL27 machines

CHIPS, MAXSAW, TERRA, VOSIM, and SOLID are ported from
`references/model27/tools/machines/` into matching folders under
`src/builder/tools/machines/`. Their C and ColdFire assembly sources are
compiled by the aggregate generator in `src/builder/tools/gen_machines.py`;
`src/builder/build.py` invokes that generator to emit the machine JSON patch.
Keep the machine metadata in `NW` and its `charge` field in
`src/builder/config/machines.jsonc` aligned with the full default machine
tables in the manual and the 44-machine catalog count in README.md. MODEL27's license notices stay
with the copied source. CHIPS, TERRA, and VOSIM also retain the Plaits or
Braids license text alongside their source.

## PPPCCC machines

Vlvt and Monom are registered immediately after VOSIM in
`src/builder/config/machines.jsonc`. Their local Python adapters are
`src/builder/tools/machines/vlvt/generate.py` and
`src/builder/tools/machines/monom/generate.py`; they generate ColdFire payloads
from the vendored PPPCCC dependency subset in
`src/builder/tools/machines/pppccc/`. `pppccc/UPSTREAM.md` records the source
commits, copied files, and local adaptations. The adapters pass the official
Model:Cycles image to PPPCCC's assembler and do not need PPPCCC's generated
`out/` files or runtime imports from `references/`. They use a local 1-bit BMP
decoder from `src/builder/tools/machine_icons.py` for configured 34 x 34 BMPs
and skip the optional Capstone instruction-length check because the project
build image does not include Capstone. They pass configured icon names into
the PPPCCC Sampler, Vlvt, and Monom payload generators; keep icon BMPs in
`src/builder/icons/` instead of adding duplicates under `pppccc/src/v2/`.

Vlvt includes PPPCCC's `strings` payload and only the Sampler `PX` payload
fragment at `sampler.PX_ORG`; the Sampler's other generated parts target ROM
addresses and must not be added to the aggregate RAM payload. Monom includes
the PPPCCC `mono` payload. `src/builder/tools/gen_machines.py` places both in
their existing payload slots and points the aggregate machine table directly
at their update/render entry points. Keep their `NW` metadata and config
`charge` estimates aligned with the machine order, README, and manual. Their
MIT license copies stay with both machines:
`src/builder/tools/machines/vlvt/LICENSE` and
`src/builder/tools/machines/monom/LICENSE`.

## SuperModel machines

SPEAK, Shadow and ELDER are ported from `references/SuperModel/tools/machines/` into matching folders under `src/builder/tools/machines/`. `src/builder/tools/gen_machines.py` compiles their C sources as part of the aggregate patch. ELDER is the project display name for the original `junior` source; `junior.c` defaults its `JR_NAME` to `ELDER`. Keep their active rows after Monom in `src/builder/config/machines.jsonc`, the `NW` metadata and config `charge` values, README counts and manual tables aligned. The README license table credits these SuperModel engines to AveyCole and contributors under MIT.

LXR's eight fixed-point drum engines are registered internally as `LXR` and displayed as **Elixir**. The C sources and tables are in `src/builder/tools/machines/lxr/`; `src/builder/tools/gen_machines.py` compiles them in its aggregate patch, and `src/builder/build.py` invokes that Python generator during a normal build. Keep the active config row immediately after ELDER, the `NW` control mapping, the 150-tenths provisional CPU charge, the README license condition and the manual's full catalog and usage tables aligned. The LXR-derived files are GPL-3.0-only with the additional terms in `NOTICE.md`; a covered combined work containing Elixir must follow GPLv3 when conveyed, while the official Elektron OS remains under its separate terms.

## SPEAK machine

SPEAK is ported from `references/SuperModel/tools/machines/speak/` into
`src/builder/tools/machines/speak/`. Its DSP source is `speak.c`; the formant,
pronunciation, and pitch tables are in `speak_tables.h`. The 128-word source
bank is `words.json`, which generates the `SP_WORDS` and `SP_NAMES` tables.
Run `src/builder/tools/machines/speak/gen_tables.sh` to regenerate the tables,
or pass `--check` to verify they match the JSON. `gen_machines.py` checks this
consistency before building the aggregate machine patch. The machine is
registered in `src/builder/config/machines.jsonc` immediately after Mallet
(`METL2`); its four main controls are Voice, Word, Speed, and Articulation.
Keep the MIT attribution in `README.md` when changing or moving the port. The Word
control (descriptor slot 1, the Shape knob) displays its selected entry from
`SP_NAMES` instead of its numeric value. `speak_state_at` copies the stock
SNARE Shape interface object and replaces its formatter; `speak_state_connect`
is routed to it through the machine's `ui` metadata in `NW`, and both symbols
must stay in the machine's `keep` list. Words longer than three characters use
the existing `ln_text` medium-font path in the value popup and knob-value view.

## Mod Setup menu (`SETTINGS › CONFIG › Mods`)

`Transfer` (`CYC` / `SMP`) and `CPU` are no longer added to `SETTINGS › CONFIG › Device` (`DeviceSettingsMenuView`); they live in **`SETTINGS › CONFIG › Mods`** (`ModSettingsMenu`, `page = h - 56`), appended by `mc_menu_add` in `src/builder/tools/machines/machine_click/machine_click.c` after `Mach Clk`, `Knob Lyr`, and `CPU Lim`:

- **`Transfer`**: `src/builder/tools/machines/smp_transfer/smp_transfer.S` keeps the `jmp st_cfg` hook at `0x40032ae6` so `SMPN` (`-16`/`-12`, read by `pol_smp` in `lfo_polarity/pol_hooks.S`) and `SMPT` (`-8`/`-4`, read by `cm_ext` in `cpu_monitor/cpu_monitor.S`) stay at their exact offsets. `st_cfg` no longer calls `st_add_row`; it runs the three original instructions and returns to `0x40032aec`. A **`SMPR`** header (`0x534d5052`) followed by `st_add_row` and `id_row` sits at `-28`/`-24`/`-20` before `st_cfg` for `mc_menu_add` to discover at runtime.
- **`CPU`**: the `cm_cfg` hook at `0x40032aee` is removed from `HOOKS` in `src/builder/tools/gen_cpu_monitor.py`; `cm_add_row` and `cm_row` remain exported in `61-cpu-monitor.json`. `src/builder/tools/gen_machine_click.py` loads `61-cpu-monitor.json` (so `src/builder/build.py` runs `gen_cpu_monitor` before `gen_machine_click`), passes `-DCM_ADD_ROW` and `-DCM_ROW`, and declares `'cpu-monitor'` in `requires`.
- **Sprite mask allocation**: `gen_machine_click.py`'s `CANDIDATES` replaces `1075356944` (`0x4018a510`, which collided with `gen_midi_dump.py`) with the free 47×47 mask `1075370920` (`0x4018db98`, 376 B).

Typical workflow:

1. Put the official Model:Cycles OS 1.13 (`model-cycles_OS1.13.syx`) and
   Syntakt OS 1.42 (`Syntakt_OS1.42.syx`) in `tools/official-firmwares/`.
2. Run `./scripts/build.sh` to generate JSON patches, including the six-channel
   patches and the five MODEL27 machines and Vlvt / Monom through
   `src/builder/tools/gen_machines.py`.
3. Run `./scripts/patch.sh` to create `output/syx/model-re-cycles.syx`.
4. Run `./scripts/test.sh` to boot the resulting firmware in digiemu.

## Protected content

Do not edit these folders or their contents. `scripts/init.sh` downloads the
official firmware files into `tools/official-firmwares/`:

- `tools/`, except `tools/official-firmwares/`
- `references/`
- `deps/`

Never edit any file ignored by `.gitignore`.
