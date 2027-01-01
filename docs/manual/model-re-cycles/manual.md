# Introduction

model:re:cycles has a 44-machine catalog: 38 added machines next to Elektron's six. The current
configuration enables 36 machines (30 added and six stock). The catalog also documents machines commented out in
`src/builder/config/machines.jsonc`, from circuit-modelled 909, 808 and 606 drums and 707 percussion to acid and FM basses, pads and a sampler, with a filter and
an insert effect on every track, four extra parameters per machine, a sidechain, a master EQ, switchable 6-channel USB
audio, and a MIDI machine that plays your other gear from the sequencer.

This manual documents the full machine catalog, including machines commented out in the current config. The generated firmware's
machine selection and order come from active rows in
`src/builder/config/machines.jsonc`; commenting out a row removes that
machine and renumbers the following machines. The current config enables MACRO and ACID.

## What is in this firmware

The firmware is based on Elektron’s Model:Cycles OS 1.13 and adds the following:

| Mod | What you get | Where |
| --- | --- | --- |
| **Machine catalog** | 38 added machines in the full catalog. The current config enables 30 of them, after Elektron's six stock machines (36 total). Machines commented out in the config remain documented below. | Ch. 6 |
| **Machine selection** | A MACHINES list with each machine's icon and name; press LEVEL/DATA to load (Mch Clk); machines that would overload the CPU are greyed out. | Ch. 3, 8 |
| **Knob layer** | Double-tap PUNCH and the knobs play the extras, the filter and the insert FX; the PUNCH LED blinks. Punch itself moves to a long press. | Ch. 3, 8 |
| **Extra parameters** | Up to four more parameters per added machine, on the knob layer's PITCH / DECAY / COLOR / SHAPE. The drum machines get Accent and Drift, after the real 909, 808 and 606. | Ch. 5 |
| **Per-track filter** | LP / HP / BP and 24 dB LP24 / HP24 with resonance and an envelope on every track, logarithmic cutoff. | Ch. 4 |
| **Attack** | A fade-in on every track, the six Elektron machines included: VOL + DIST on the knob layer. | Ch. 4 |
| **Insert FX** | One effect per track: drive, bitcrush, fold, ring modulator, resonator, RAT distortion. | Ch. 4 |
| **Sampler** | Send samples with Elektron Transfer; play them on SAMPLER, GRANULAR and WAVETABLE (mono or stereo files). | Ch. 7 |
| **USB audio 2CH / 6CH** | SETTINGS › Mods › USB Out: the stereo mix, or the six tracks on six USB channels, with overload recovery. | Ch. 8 |
| **Sidechain** | One track ducks the others on every trig (the kick pumping the bass), saved with the project. | Ch. 8 |
| **Master EQ** | A DJ-style LOW / MID / HIGH EQ with kills on the whole mix: double-tap GATE. | Ch. 3 |
| **LFO polarity** | FUNC + LFO › Pol: BI (stock) or UNI per track, so the LFO only moves one way. | Ch. 3 |
| **Turing Machine LFO** | WAVE T3 … T16: a random loop of 3 to 16 steps that repeats and mutates (Sph), for melodies made on the fly. | Ch. 3 |
| **LFO 2** | A second LFO on every track: press LFO twice. Its own speed, multiplier, wave, destination and depth. | Ch. 3 |
| **Latching mute** | Hold TRK and tap FUNC to keep mute mode on; press T1–T6 to toggle tracks. | Ch. 3 |
| **Trk Trg** | Track buttons can select a track without playing it. | Ch. 3, 8 |
| **CPU management** | A CPU charge per machine and a budget on the MACHINES list (CPU Lim); the send delay and reverb rest when nothing is sent to them; the machines that play run from fast internal memory; a CPU monitor with each track's share. | Ch. 8, 11 |
| **Screens** | A three-line sound browser with scrolling names, level and pan as numbers, and a boot animation. | Ch. 3 |
| **MIDI for everything** | Every added parameter on a CC and an NRPN; sidechain, USB 2CH / 6CH, samples, master EQ and projects by NRPN; GET sends the whole loaded sound back; the selected track and the loaded machine are sent out. The stock OS ignores every NRPN it receives; this firmware takes them in. | Ch. 9 |

## Conventions

| Written as | Means |
| --- | --- |
| `LAYER` + `PITCH` | With the knob layer on (double-tap PUNCH, the PUNCH LED blinks), turn PITCH. Holding MACHINES while you turn does the same. |
| `FUNC` + `LEVEL/DATA` | Hold FUNC and turn (or press) the LEVEL/DATA encoder. |
| SETTINGS › Device › CPU | Open SETTINGS, select the Device row, then the CPU row. LEVEL/DATA scrolls and presses. |
| Extra 1–4 | The four extra parameters of a machine, on the knob layer's PITCH, DECAY, COLOR, SHAPE. |
| `ACC` | The short name the screen shows for a parameter. |

## Installing, and getting back to the official OS

Only the main OS is changed: the bootloader and the startup menu stay exactly as Elektron made them, so the official
OS can always be put back. Back up your projects and samples with Elektron Transfer first.

**Over USB:** open Elektron Transfer, connect the Cycles and drop **modded-cycles-techno-edition.syx** on it, as for an
official OS update.

> Connect a MIDI interface's **MIDI OUT** to the Model:Cycles' **MIDI IN** (stereo TRS jack or the DIN adaptor). The startup menu does not listen on USB.
> Power off. Hold `FUNC`, power on, release, then press `TRIG 4` (OS UPGRADE). The screen shows READY TO RECEIVE.
> Send the .syx to the interface's port with any SysEx tool. The screen moves to RECEIVING, then UPDATING FLASH. Do not switch off during the update: sending over MIDI takes a few minutes.
> The Cycles restarts by itself within 1–3 minutes when it is done.
> To go back to the stock firmware, send Elektron's official OS 1.13 file the same way.

> Projects saved on this firmware open on the official OS without crashing, but not everything comes with them.
**Before going back, set every track that uses an added machine (7–35 in the current config; EMPTY included) to one of the six original
machines, and save the project.** Otherwise:
> **A track on an added machine** plays CHORD with the wrong settings; the MACHINES screen shows *Error* and the knobs do nothing. Turn LEVEL/DATA on the MACHINES screen: the track lands on CHORD with its own settings, and you can pick any original machine from there.
> **A project started on this firmware** has EMPTY on all six tracks, so on the official OS all six show *Error* until you change them.
> **The added settings** (track filter, machine extras, insert FX, sidechain, master EQ) are ignored by the official OS; an LFO aimed at the track filter moves another parameter instead. Saving the project on the official OS erases them: back on this firmware they load at their default values.
> **Another mod firmware** numbers its added machines its own way, so a track can open as a different machine, and its added settings may read ours differently. Set the tracks to original machines first there too.
> Projects made on the official OS open on this firmware as they were, with the added settings at their defaults.

> Flashing changes the firmware, not your project: after the flash, the Cycles reopens the project you were on, made on the old firmware. A project belongs to the firmware it was made on; keep as many projects for each firmware as you like.
> Save your project and back it up with Elektron Transfer.
> Flash the other firmware.
> Before you play or save anything, load a project made on this firmware, or start a new one. If the Cycles asks whether to save the old project first, answer **NO**.
> Save a new project right away in a free slot. A name that tells the firmware (OG…, TE…) makes it easy to find later.
> To take a project along: before you flash, set every track to one of the six original machines, save it as a copy in a free slot (the original stays as it is), then flash; the Cycles opens the copy. Whatever only the old firmware has stays behind. The Mods page settings (USB Out, Trk Trg, Mch Clk…) are kept by the Cycles itself, not by a project.

# Quick reference

Every key combination the firmware adds or changes, the machine list, and what each knob does on each
added machine.

## Every button combination

| Press | Where | Does |
| --- | --- | --- |
| `PUNCH` twice, quickly | Any track (Knb Lyr PUNCH, the default) | Knob layer on or off: the knobs play the extras, filter and insert FX. The PUNCH LED blinks while it is on. |
| `PUNCH` held ½ s | Any track (Knb Lyr PUNCH) | Punch on or off (with TRK held: all six tracks). A single short press does nothing. |
| Layer + `PITCH` / `DECAY` / `COLOR` / `SHAPE` | Added machines | Extra 1 / 2 / 3 / 4 (CC 20–23). |
| Layer + `SWEEP` | Every track | Filter Cutoff, 20 Hz–20 kHz (CC 74). |
| Layer + `CONTOUR` | Every track | Filter Reso (CC 71). |
| Layer + `DELAY` | Every track | Filter Env amount, bipolar (CC 24). |
| Layer + `REVERB` | Every track | Filter Env Decay, 5 ms–10 s (CC 25). |
| Layer + `LFO SPEED` | Every track | Filter Type: OFF / LP / HP / BP / LP24 / HP24 (CC 26). |
| Layer + `SWING` | Every track | Insert FX Type: OFF / DRV / CRS / FLD / RNG / RES / RAT (CC 27). |
| Layer + `CHANCE` | Every track | Insert FX Amount, 0–127 (CC 28). |
| Layer + `VOL + DIST` | Every track | Attack: a fade-in on every note, 0 = off to 2 s (CC 29). |
| `MACHINES` held + any of the knobs above | Any track | The same parameters as the layer, while MACHINES is held. |
| `MACHINES` | Any track | Opens the MACHINES list; turn LEVEL/DATA to choose one of 36 configured machines. |
| `LEVEL/DATA` (press) | MACHINES list, Mch Clk ON | Loads the machine under the “>” and closes the list. Turning alone only moves the cursor; the loaded machine keeps its box. |
| Knobs while the MACHINES list is open | Knb Lyr MACH | The layer's parameters. Press MACHINES to leave. |
| Hold trig + `LEVEL/DATA` | MACHINES list | Locks a machine on that trig (stock behaviour; the locked line is framed). |
| `FUNC` + `MACHINES` | Any track | Sound browser, three lines, long names scroll. On a SAMPLER / GRANULAR / WAVETABLE track, choosing a sample file loads it. |
| `LEVEL/DATA` (turn) | Main screen | Track level, shown as 0–127. |
| `FUNC` + `LEVEL/DATA` | Main screen | Track pan, shown as −64 to 63. |
| `FUNC` + `PITCH` | MACRO | Lo-fi: left = sample rate (46K…4K), right = bits (12B…2B), centre = off. On other machines it still steps the note in semitones. |
| `PUNCH` held ½ s | ACID | Off = saw, on = square. |
| `FUNC` + `LFO` › Pol | Any track | LFO polarity: BI (stock) or UNI; press LEVEL/DATA to switch. |
| `LFO` twice | Any track | LFO 2 page (a big “2” on the left): the knobs and rows set LFO 2. Press LFO again to close. |
| `FUNC` + `RETRIG` › Arp … Lat | Any track | Arpeggiator: direction, octaves, chord, gate, latch (saved with the pattern). |
| `TRIG` + `RETRIG` | Arp not OFF | That trig arpeggiates its note (and chord) at the retrig rate, for the retrig length. |
| `GATE` twice, quickly | Any track | Master EQ layer on or off: PITCH / DECAY / COLOR = LOW / MID / HIGH. The GATE LED blinks while it is on. |
| `GATE` held ½ s | Any track | GATE on or off (a single short press does nothing). |
| `GATE` on, `STOP` / `PLAY` | ATMOS | Drone: the track plays by itself while the sequencer runs; STOP fades it out with DECAY, PLAY brings it back. |
| `T1`…`T6` | Trk Trg OFF | Selects the track without playing it. |
| `TRK` + `T1`…`T6` | Trk Trg OFF | Selects the track and plays it (the reverse of the stock OS). |
| Trig LEN longer than the gap | ACID | Slide into the next note instead of retriggering. |
| SETTINGS › Mods › USB Out, press `LEVEL/DATA` | Settings | Toggles 2CH (stereo mix) and 6CH (six tracks). The computer sees the Cycles reconnect. |
| SETTINGS › Mods › SC rows | Settings | Sidechain: source, depth, attack, hold, release; Duck T1–T6 (Ch. 8). |
| SETTINGS › Mods › Trk Trg / Mch Clk / Knb Lyr | Settings | Track buttons select only; press to load a machine; PUNCH (default) or MACH for the knob layer. |
| SETTINGS › Mods › CPU Lim | Settings | The limit for greying out machines: 80 % (default), 85, 90, 95, OFF, 60 … 75. |
| SETTINGS › Device › Transfer | Settings | CYC (normal) or SMP (Elektron Transfer sees a Model:Samples, to send samples). Back to CYC at each power-on. |
| SETTINGS › Device › CPU | Settings | Opens the CPU monitor. Turn LEVEL/DATA right for each track's share, left to go back. |
| Hold `TRK`, tap `FUNC` | Any track | Latching mute: mute mode stays on (FUNC lit); T1–T6 mute and unmute. Tap FUNC alone to leave. |
| Hold trig + `PAGE` | Sequencer stopped or paused | Trig preview: that step plays; the page does not turn. |
| Hold `FUNC` at power-on, then `TRIG 4` | Startup | Startup menu, OS UPGRADE over MIDI IN (recovery). |

## The full 44-machine catalog

The table keeps the full catalog order. “Commented out” means the machine is not included by the current config; enabled machines are renumbered on the device after those entries are omitted.

| Catalog # | Device # | Device name | Type | Description | Icon | Current config |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | KICK | Stock | Elektron's unchanged kick drum engine. | — | Enabled |
| 2 | 2 | SNARE | Stock | Elektron's unchanged snare drum engine. | — | Enabled |
| 3 | 3 | METAL | Stock | Elektron's unchanged metallic percussion engine. | — | Enabled |
| 4 | 4 | PERC | Stock | Elektron's unchanged percussion engine. | — | Enabled |
| 5 | 5 | TONE | Stock | Elektron's unchanged tonal synth engine. | — | Enabled |
| 6 | 6 | CHORD | Stock | Elektron's unchanged chord synth engine. | — | Enabled |
| 7 | 7 | SD VINTAGE | Syntakt | A vintage snare voice with tuned shells, pitch sweep and snappy noise. | ![`elektron.bmp`](../../../src/builder/icons/elektron.bmp) | Enabled |
| 8 | 8 | CP VINTAGE | Syntakt | A vintage clap voice with body character and layered spacing. | ![`elektron.bmp`](../../../src/builder/icons/elektron.bmp) | Enabled |
| 9 | 9 | SY TOY | Syntakt | Tuned, toy-like percussion with controllable partial decay. | ![`elektron.bmp`](../../../src/builder/icons/elektron.bmp) | Enabled |
| 10 | 10 | SY BITS | Syntakt | Two digital oscillators with detune, rate reduction and bit reduction. | ![`elektron.bmp`](../../../src/builder/icons/elektron.bmp) | Enabled |
| 11 | 11 | SY SWARM | Syntakt | A swarm of detuned saw oscillators with noise modulation. | ![`elektron.bmp`](../../../src/builder/icons/elektron.bmp) | Enabled |
| 12 | 12 | RUMBL | Kick | A sine kick feeds a dark feedback delay network for a long rumble tail. | ![`rumble.bmp`](../../../src/builder/icons/rumble.bmp) | Enabled |
| 13 | — | 808BD | Kick | A circuit-modelled TR-808 kick with pitch drop and accent. | — (firmware icon) | Commented out |
| 14 | — | 909BD | Kick | A circuit-modelled TR-909 kick with adjustable attack and pitch sweep. | — (firmware icon) | Commented out |
| 15 | — | 606 | Drums | A TR-606 kit in one machine, with the voice selected per trig. | — (firmware icon) | Commented out |
| 16 | — | 707 | Percussion | A TR-707 percussion voice with selectable tone, snap and spread. | — (firmware icon) | Commented out |
| 17 | — | 808 | Hats & cymbal | TR-808 hi-hat and cymbal voices built from six filtered square oscillators. | — (firmware icon) | Commented out |
| 18 | — | 909 | Drums | A TR-909 kit of toms, rim, clap, hats, ride, crash and snare. | — (firmware icon) | Commented out |
| 19 | 13 | BIAS | Percussion | Six pitched oscillators and a wavefolder make percussion, bells and drones. | ![`bias.bmp`](../../../src/builder/icons/bias.bmp) | Enabled |
| 20 | 14 | ACID | Bass | A TB-303-style bass with slides, resonant filter and Devil Fish-inspired extras. | ![`acid.bmp`](../../../src/builder/icons/acid.bmp) | Enabled |
| 21 | 15 | GROWL | Bass | Three detuned saws, sub and noise feed a fast growling filter modulation. | ![`roar.bmp`](../../../src/builder/icons/roar.bmp) | Enabled |
| 22 | 16 | MACRO | Synth | A macro oscillator with 47 models including waves, FM, physical models and drums. | ![`dna.bmp`](../../../src/builder/icons/dna.bmp) | Enabled |
| 23 | 17 | VACF | Synth | A virtual-analog oscillator and sub feed two modulated state-variable filters. | ![`vacf.bmp`](../../../src/builder/icons/vacf.bmp) | Enabled |
| 24 | 18 | XMOD | Synth | A carrier and ratio-tuned modulator combine through six cross-modulation algorithms. | ![`xmod.bmp`](../../../src/builder/icons/xmod.bmp) | Enabled |
| 25 | 19 | UBSAW | Synth | Seven detuned saws make a wide supersaw, with optional chord saws. | ![`c-saw.bmp`](../../../src/builder/icons/c-saw.bmp) | Enabled |
| 26 | — | DX | Synth | A six-operator FM synth with 32 algorithms and a bank of original sounds. | — (firmware icon) | Commented out |
| 27 | 21 | CHIPS | Chiptune | A hard-synced square wave arpeggiates through a selected chord on each trig. | ![`chips.bmp`](../../../src/builder/icons/chips.bmp) | Enabled |
| 28 | 20 | MAXSAW | Synth | A seven-saw supersaw voice with continuously adjustable detune, mix, tone and phase. | ![`saw.bmp`](../../../src/builder/icons/saw.bmp) | Enabled |
| 29 | — | TERRA | Synth | A wavetable terrain oscillator scans Plaits-derived surfaces from waves to spikes. | — (firmware icon) | Commented out |
| 30 | 22 | VOSIM | Synth | Two sine formants shape each note into vowel-like tones and buzz. | ![`vosim.bmp`](../../../src/builder/icons/vosim.bmp) | Enabled |
| 31 | 23 | Vlvt | String ensemble | Sustained Solina-style string chords combine octave saws with a three-tap ensemble. | ![`vlvt.bmp`](../../../src/builder/icons/vlvt.bmp) | Enabled |
| 32 | 24 | Monom | Monophonic synth | A warm mono lead and bass voice offers saw, square, PWM, sync, detune and ring modes. | ![`monom.bmp`](../../../src/builder/icons/monom.bmp) | Enabled |
| 33 | 25 | Shadow | Pulsar / granular synth | Up to three windowed grain streams create pulsar and granular noise textures. | ![`shadow.bmp`](../../../src/builder/icons/shadow.bmp) | Enabled |
| 34 | 26 | ELDER | Wavetable synth | A wavetable synth morphs and warps waves with noise and selectable motion modes. | ![`elder.bmp`](../../../src/builder/icons/elder.bmp) | Enabled |
| 35 | 27 | Elixir | Drum synth | Eight LXR-derived percussion engines: kick, tom, perc, snare, clap, closed hat, open hat and cymbal. | ![`elixir.bmp`](../../../src/builder/icons/elixir.bmp) | Enabled |
| 36 | 28 | ATMOS | Pad | A dark four-note detuned saw pad has a drifting filter, plate tail and drone mode. | ![`atmos.bmp`](../../../src/builder/icons/atmos.bmp) | Enabled |
| 37 | 29 | Mallet (`METL2`) | Organic | A mallet or noise exciter drives eight resonators whose ratios morph across materials. | ![`mallet.bmp`](../../../src/builder/icons/mallet.bmp) | Enabled |
| 38 | 30 | SPEAK | Voice | A formant speech synth turns trigs into phrases from its original 128-word bank. | ![`speak.bmp`](../../../src/builder/icons/speak.bmp) | Enabled |
| 39 | 31 | SOLID | Physical model | A struck resonant body morphs among string, drum, marimba, metal, bell and glass. | ![`solid.bmp`](../../../src/builder/icons/solid.bmp) | Enabled |
| 40 | 32 | SAMPLER | Sample | Plays a transferred sample per track with start, end, loop, direction and lo-fi controls. | ![`bars.bmp`](../../../src/builder/icons/bars.bmp) | Enabled |
| 41 | 33 | GRANULAR | Sample | Granular playback scatters, scans and reverses up to eight grains from a track sample. | ![`bars.bmp`](../../../src/builder/icons/bars.bmp) | Enabled |
| 42 | 34 | WAVETABLE | Sample | Converts a track sample into frames of single-cycle waveforms for wavetable synthesis. | ![`bars.bmp`](../../../src/builder/icons/bars.bmp) | Enabled |
| 43 | 35 | EMPTY | Utility | Produces silence while using almost no CPU. | ![`empty.bmp`](../../../src/builder/icons/empty.bmp) | Enabled |
| 44 | 36 | MIDI | Utility | Sends track notes and mapped controls as MIDI to external instruments. | ![`midi.bmp`](../../../src/builder/icons/midi.bmp) | Enabled |

## Main knobs of the added machines

Numbers in the machine reference tables and section headings use the full catalog numbering. The “Device #” column above shows the compact numbering in the current firmware; commented-out machines have no device number.

The stock machines (1–6) keep Elektron's knobs. CC numbers are those the Model:Cycles uses for every machine.

| # | Machine | COLOR · CC 16 | SHAPE · CC 17 | SWEEP · CC 18 | CONTOUR · CC 19 |
| --- | --- | --- | --- | --- | --- |
| 7 | **SD VINTAGE** (`SDVtg`) | Inharm | Freq Complex | Pitch Sweep | Mod Envelope |
| 8 | **CP VINTAGE** (`CPVtg`) | Body Char | Balance | Spacing Crunch | Body Envelope |
| 9 | **SY TOY** (`SYToy`) | Form | Impact | Bright | Partial Decay |
| 10 | **SY BITS** (`SYBit`) | Detune | Balance | Rate Redux | Waveform |
| 11 | **SY SWARM** (`SYSwm`) | Noise Mod | Detune Anim | Detune | Osc Mix |
| 12 | **RUMBL** | Tail | Damp | Drive | Hold |
| 13 | **808BD** | BD Tone | BD Drop | Drop Time | Accent |
| 14 | **909BD** | BD Attack | BD Shape | BD Sweep | Sweep Time |
| 15 | **606** | Tone | Voice | Sweep | Noise |
| 16 | **707** | Tone | Voice | Snap | Spread |
| 17 | **808** | Color/ Tone | Voice HPF | Res/Hi Decay | Noise/ Spread |
| 18 | **909** | Tone/ Noise | Voice | Sweep/ Spread | Time/ Burst |
| 19 | **BIAS** | Harm | Morph | Spread | Fold |
| 20 | **ACID** | Cutoff | Reso | Env Mod | Drive |
| 21 | **GROWL** | Detune | Growl Rate | Growl Depth | Tone |
| 22 | **MACRO** | Timbre | Model | Color | Env Timbre |
| 23 | **VACF** | Cutoff | Reso | Env Mod | Wave |
| 24 | **XMOD** | Timbre | Mod Ratio | Mod Wave | Algo |
| 25 | **UBSAW** | Detune | Mix | Chord | Chord Level |
| 26 | **DX** | Patch | Bright | Env Time | Algo |
| 27 | **CHIPS** | Wave | Chord | Sweep | Arp |
| 28 | **MAXSAW** | Detune | Mix | Tone | Phase |
| 29 | **TERRA** | Surface | Radius | Shift | Aux |
| 30 | **VOSIM** | F1 | F2 | Follow | Window |
| 31 | **Vlvt** | Octave Mix | Chord | Tone | Ensemble |
| 32 | **Monom** | Wave | Timbre | Sub Osc | Drive |
| 33 | **Shadow** | Grain | Density | Spread | Chaos |
| 34 | **ELDER** | Wave | Warp | Noise | Motion |
| 35 | **Elixir** (`LXR`) | Pitch Amount / Noise Mix / Spread / Tune | Engine | Pitch Decay / Noise Tone / Tone / Noise | FM Drive / Snap / Claps / Brightness |
| 36 | **ATMOS** | Color | Chord | Drift | Space |
| 37 | **Mallet (`METL2`)** | Struct | Bright | Position | Exciter |
| 38 | **SPEAK** | Voice | Word | Speed | Articulation |
| 39 | **SOLID** | Bright | Body | Pickup | Exciter |
| 40 | **SAMPLER** | Start | End | Mode | Lofi |
| 41 | **GRANULAR** | Position | Size | Density | Spray |
| 42 | **WAVETABLE** | Position | Warp | Env | Env Speed |
| 43 | **EMPTY** |  |  |  |  |
| 44 | **MIDI** | CC A | CC B | CC C | CC D |

## Extra parameters of the added machines

Double-tap PUNCH for the knob layer and turn the knob (or hold MACHINES and turn). Short screen names in amber. Default 0 is always the machine's plain sound.

| # | Machine | + PITCH · CC 20 | + DECAY · CC 21 | + COLOR · CC 22 | + SHAPE · CC 23 |
| --- | --- | --- | --- | --- | --- |
| 12 | **RUMBL** | Sweep `SWP` | Sweep Time `STIM` | Rumble Level `RLVL` | Tail Pitch `TPIT` |
| 13 | **808BD** | Drift `DRFT` | Tail `TAIL` | Click `CLIK` | — |
| 14 | **909BD** | Accent `ACC` | Tune Decay `TDEC` | Click `CLIK` | Tone `TONE` |
| 15 | **606** | Drift `DRFT` | Long Decay `LONG` | Sweep `SWP` | Accent Level `ACC` |
| 16 | **707** | Drift `DRFT` | Long Decay `LONG` | — | Accent Level `ACC` |
| 17 | **808** | Metal Tune `TUNE` | Drift `DRFT` | Filter/ Curve `FCRV` | Accent Level `ACC` |
| 18 | **909** | Accent `ACC` | Range/ Tail `TAIL` | Drift `DRFT` | Tone `TONE` |
| 19 | **BIAS** | Liquid `LIQ` | Liq Time `LQTM` | Strike `STRK` | Drive `DRV` |
| 20 | **ACID** | Slide Time `SLID` | Filter FM `FFM` | Muffler `MUFF` | Accent `ACC` |
| 21 | **GROWL** | Sub Level `SUB` | Attack `ATK` | Noise `NOIS` | Drive `DRV` |
| 22 | **MACRO** | Attack `ATK` | Env Color `ENVC` | Lofi Bits `BITS` | Lofi Rate `RATE` |
| 23 | **VACF** | Sync `SYNC` | Detune `DET` | Sub `SUB` | Drive `DRV` |
| 24 | **XMOD** | Car Wave `CWAV` | Mod Env `MENV` | Detune `DET` | Crush `CRSH` |
| 25 | **UBSAW** | Low Cut `LCUT` | Drift `DRFT` | — | — |
| 26 | **DX** | Feedback `FB` | Op6 Ratio `OP6R` | Vel Sens `VELS` | Detune `DET` |
| 31 | **Vlvt** | Strum Time `STIM` | Strum Pattern `SPAT` | — | — |
| 32 | **Monom** | Glide `GLID` | Noise `NOIS` | — | — |
| 33 | **Shadow** | — | — | — | — |
| 34 | **ELDER** | — | — | — | — |
| 35 | **Elixir** (`LXR`) | — | — | — | — |
| 36 | **ATMOS** | Swell `SWEL` | Air `AIR` | Wobble `WOBL` | Width `WIDE` |
| 37 | **Mallet (`METL2`)** | Dent `DENT` | Scrape `SCRP` | Hi Damp `HDMP` | Drive `DRV` |
| 40 | **SAMPLER** | Fine `FINE` | Attack `ATK` | Loop Start `LPST` | Drive `DRV` |
| 41 | **GRANULAR** | Spread `SPRD` | Window `WIN` | Scan `SCAN` | Reverse `REV` |
| 42 | **WAVETABLE** | Sub `SUB` | Detune `DET` | Crush `CRSH` | Drive `DRV` |
| 43 | **EMPTY** | — | — | — | — |
| 44 | **MIDI** | CC A Number `CCA#` | CC B Number `CCB#` | CC C Number `CCC#` | CC D Number `CCD#` |

# Everyday use

The screens you meet all the time: the MACHINES list, the sound browser and the level and pan readouts.

## Choosing a machine

Select a track and press `MACHINES`. The screen shows the machine's small icon on the left
(K, S, M, P, T, C, or the bars, saw-teeth, waves and static icons of the added types), four machine names on the right
with a “>” in front of the selected one, arrows at the right edge, and a counter (for example 09/35) in the title
bar. Turn `LEVEL/DATA` to move through the 36 configured machines; the arrows go hollow at either end.

**Click to load (Mch Clk ON, the default).** Turning LEVEL/DATA only moves the “>”; the machine that is
loaded keeps its line in an inverted box. **Press LEVEL/DATA** to load the machine under the “>”, and the screen
closes as usual. Closing the screen any other way changes nothing, so a bump of the encoder while you work no longer
changes the machine. Hold `TRK` while you press and all six tracks move by the same number of
steps, as TRK + turn does on the stock OS. With Mch Clk OFF, turning loads at once, as stock.

A machine can be locked on a trig as on the stock OS: hold the trig and turn LEVEL/DATA (this always works at once,
Mch Clk or not). The locked machine's line is framed.

Display names can be up to 12 characters on this screen; a 13th character runs into the scrollbar. SAMPLER and WAVETABLE fit within that limit.

**CPU budget (greyed-out machines).** Each machine has a fixed CPU charge (its heaviest measured cost; see the
appendix), and each track adds its filter and insert FX. A machine that would take the six tracks over the limit set in
SETTINGS › Mods › CPU Lim is shown **greyed out** (half-lit) and the “>” skips it. While the list is open, the title
shows the **total load in %** with the machine under the “>” on this track: the rest of the OS (about 31 %), 8 % more
while the computer reads the USB audio, the master EQ when it is not flat, 8 % less while the delay and reverb rest, and
the six tracks. It follows the CPU page closely, so a new project reads about 31 %. You are never locked: a machine that does
not raise the load is always allowed, so an older, heavy project can always be lightened. With TRK held (all six
tracks), the load counts that machine six times. A machine locked on a trig is not checked.

**EMPTY** is machine 39: silence at almost no CPU. A new project, or a cleared kit, puts EMPTY on all six
tracks, so you start with the whole budget free.

## The knob layer (PUNCH double tap)

The extras, the filter and the insert FX are played from the **knob layer**, so both hands stay free. It is
the default way (SETTINGS › Mods › Knb Lyr = PUNCH):

1. **Double-tap `PUNCH`** (two short presses, well under half a second apart). The PUNCH LED
starts to blink, once a second.
2. Turn the knobs: PITCH, DECAY, COLOR and SHAPE give Extra 1–4, SWEEP / CONTOUR / DELAY / REVERB / LFO SPEED the
filter, SWING / CHANCE the insert FX (Chapter 2). Holding MACHINES and turning a knob does the same. P-locks work the same: hold a trig and
turn.
3. **Double-tap PUNCH again** to leave. The LED goes back to showing punch.

- **Punch moves to a long press:** hold PUNCH about half a second to switch punch on or off (TRK + PUNCH held:
all six tracks). It works with the layer on too. A single short press does nothing, so a double tap never flips
punch. On ACID, the drum machines and the other machines where PUNCH is the accent or the wave, use the long
press.
- `FUNC` + `PUNCH` works as stock.
- The layer is not saved: it is off at power-on.
- The blinking LED is the same LED at the same brightness as punch: the Cycles' LEDs are simply on or off, so it
can never be brighter than stock.
- Prefer the MACHINES screen? Set **SETTINGS › Mods › Knb Lyr** to **MACH**: then the knobs give the layer
while the MACHINES list is open (press MACHINES again to leave), and PUNCH works exactly as stock (Chapter 8).

## The sound browser

Press `FUNC` + `MACHINES` to open the sound (preset) browser.

- **Three lines at once**, in a small font, so you see what comes before and after. The “>” follows the cursor, the loaded sound is highlighted and folders are marked with a square. On a SAMPLER, GRANULAR or WAVETABLE track, the sample file the track plays is highlighted the same way.
- **Long names scroll**: a selected name that is too long for the screen scrolls left, one character every 0.17 s, with a 0.5 s pause at the end. Short names stay still.
- **Samples**: files sent with Elektron Transfer appear in the browser too. On a SAMPLER, GRANULAR or WAVETABLE track, choosing one loads it on that track (Chapter 7). With the cursor on a sample file, press the track's pad to hear it first, without loading it (Chapter 7, “Hearing a sample before you load it”).

## Level and pan as numbers

On the main screen, turning `LEVEL/DATA` shows the track level (0–127) in digits in place of the
loudspeaker icon, and `FUNC` + `LEVEL/DATA` shows the pan (−64 to 63). The
number disappears 3–4 seconds after you stop. LEVEL/DATA moves in steps of 1, so every value is reachable. Changes by
MIDI or by loading a project show nothing.

## Trig preview

With the sequencer stopped or paused, hold a trig and press `PAGE`: that step plays with its
own note, length, p-locks and sound lock, so you can check a step without starting the pattern. The page does not turn
and the trig stays. It plays whatever the trig condition or probability, and also on a muted track. While the sequencer
runs, PAGE turns the page as on the stock OS. (Trig preview is drumkilla's mod, MIT licence, since 1.6.3.)

## Latching mute

On the stock OS, mute a track by holding `FUNC` and pressing its track button. To leave mute mode on, hold `TRK` and tap
`FUNC`: `FUNC` stays lit, and each press of `T1`…`T6` mutes or unmutes that track. A short tap on `FUNC` by itself
leaves mute mode. Holding `FUNC` to turn a knob faster, or using `FUNC` with another button, does not leave it. Holding
`FUNC` and pressing a track button still works as on the stock OS. A drone on GATE (ATMOS) also goes quiet when its
track is muted this way.

## Boot animation

At power-on the screen shows the logo (four rounded squares popping in), then the project name from `metadata.json`
types itself just below the logo. The configured release version types itself on the next line, centered under the
project name. Holding FUNC at power-on still opens the startup menu.

![Boot screen with the version at the top right](./img/boot-screen.png)

Wherever the machine or Elektron Transfer shows the OS version, it still reads 1.13: that is the Elektron OS the
mods are built on, and Transfer relies on it. The splash screen shows the project release version from `metadata.json`.

## LFO polarity

Press `FUNC` + `LFO` to open LFO Setup. After Rst, Fde and Sph it has
a fourth row, **Pol**: scroll down with LEVEL/DATA and press it to switch the selected track between **BI**
(the stock LFO, the default) and **UNI**.

In UNI the triangle, sine, square, saw and random waves are squeezed to the 0…1 range: with a positive DEP the
parameter only rises from where you set it, with a negative DEP it only falls. An LFO on the filter opens it and never
closes it below the knob. EXP and RMP already worked that way and are unchanged.

- Pol is set per track and remembered at power-off (it is a setting of the machine, not of the sound). The DAW
sets it too (NRPN 1:56).
- Cost: under 0.1 % of the CPU.

## Turing Machine LFO

Turn the LFO page's **WAVE** past RND: **T3 T4 T5 T6 T7 T8 T12 T16**. Each is a loop of random values, 3 to
16 steps long, that repeats, the idea of Music Thing Modular's Turing Machine (as in the alternative Peaks firmware's
LFO). Point it at PITCH and it plays a short melody that you can freeze or let drift.

- **How much it changes**: `FUNC` + `LFO` › **Sph**. 0 = the loop
is locked and repeats exactly; turn it up and a few notes change on each pass; 127 = fully random. For these waves Sph
is the mutation, not the start phase. Found a loop you like? Set Sph back to 0.
- **Speed**: 16 steps per LFO cycle (as fast as RND changes), set with SPD and MULT like any wave. With MODE on TRG (or HLD), every trig of
the track also moves one step and restarts it: with a slow SPD you get **one new note per trig**.
- **Notes**: DEST PITCH, then DEP sets the range (DEP 6 ≈ an octave up and down). The steps land on whole
semitones (any destination moves in whole knob steps). Pol UNI keeps the melody above PITCH.
Phase/Mutate. A stock OS reads these waves as RND.
- The loop itself is not saved: after power-off, or after another wave, a new random loop starts. Changing the
length keeps the loop going. A short loop can come out flat (every step the same): raise Sph for a moment.
- Cost: about 0.5 % of the CPU at worst with all six tracks on a Turing wave.

## LFO 2

Every track has a second LFO. Press `LFO` once for the usual LFO page (LFO 1). Press it
**again**: a big **2** appears in the box on the left, and the page now sets **LFO 2**. Press LFO a third time
to close the page.

- On the LFO 2 page, LFO SPEED and LFO DEPTH and the WAVE, MULT and DEST rows set LFO 2. They work like LFO 1's:
the same speeds, the same waves (Turing T3 … T16 included) and the same list of destinations.
- **Shared with LFO 1**: FADE, Sph (start phase, or the Turing mutation), MODE and Rst in LFO Setup
(`FUNC` + `LFO`), and Pol (BI / UNI). They apply to both LFOs.
- Give LFO 2 its own destination, for example LFO 1 slow on COLOR and LFO 2 fast on Filter Cutoff. Both on the same
destination add up.
- LFO 2 saves with the sound, the kit and the pattern, and takes p-locks: hold a trig and turn a knob on the LFO 2
page. Each LFO locks only its own settings: a lock on the LFO 2 page leaves LFO 1 free on that trig, and the other way
round. Clearing a lock on one page keeps the other page's locks. A lock of LFO 2's MULT also locks its WAVE and DEST,
which share storage.
- Sounds made before (or on the stock OS) load with LFO 2 off: no destination, depth 0. The stock OS ignores LFO 2
and forgets it the next time the sound is saved there.
- MIDI: CC 111 Speed, 112 Multiplier, 113 Wave, 114 Destination, 115 Depth on the track's channel, both ways; the
- Cost: nothing while no track uses LFO 2; about 1.7 % of the CPU with LFO 2 on all six tracks.

## Arpeggiator

The retrig becomes an arpeggiator. Press `FUNC` + `RETRIG`: below Rte, Len
and A.On come five rows, saved with the pattern for each track (turn LEVEL/DATA to change the one under the cursor).

- **Arp**: the direction. UP, DOWN, UPDN (up then down), RAND (never the same note twice in a row), PLAY (in the
order you played them), OFF (the plain retrig).
- **Oct**: 1 to 4 octaves; the pattern repeats one octave higher each time.
- **Chd**: a chord built on every note. OFF, OCT (octaves), 5TH (power chord), MIN, MI7, MI9, M11, SU2, SU4, MAJ,
MA7, DRK (dark), CLU (cluster). One trig with MIN and Oct 2 plays a minor arpeggio over two octaves.
- **Gat**: how long each note lasts, from 1/8 to 8/8 of the gap to the next one. 8/8 = the stock length; turn
right for longer notes. Short gates make ACID and the basses pluck.
- **Lat**: latch, for live playing. ON: the arpeggio keeps going after you let go; notes played after a full
release replace the old ones. Back to OFF: it stops.

**From the sequencer.** Put a retrig on a trig (hold the trig, press `RETRIG`, set its rate
and length as usual). With Arp not OFF, that trig plays its note's arpeggio (chord × octaves) at the retrig rate and
stops at the end of the retrig length. A trig without retrig plays its note alone. Each track has its own settings,
so two tracks can arpeggiate different chords at once.

**Live.** Hold `RETRIG` (or turn **A.On** on) and hold notes in keyboard mode: they play
one after another at the Rte rate, with the chord and octaves. Add or release notes while it plays: the rhythm goes on.
It stops when you let go of the last note, unless Lat is ON.

- Works on any machine that follows the note (synths, basses, ATMOS, SAMPLER…). Drums with a fixed pitch just repeat.
- Copying a track carries its Arp and Oct; Chd, Gat and Lat stay with the pattern's track slot.
- A stock OS, or a project saved before this version, plays the plain retrig.
- Cost: a few thousand instructions per arpeggio note at worst; nothing when no arpeggio plays.

## Track buttons and drones

**Trk Trg.** On the stock OS a track button (T1–T6) selects the track and plays its sound. Set
**SETTINGS › Mods › Trk Trg** to **OFF** and a track button only selects the track: the screen and lights follow,
nothing sounds and no MIDI note goes out. To play a track in this mode, hold `TRK` and press its
button. TRK + RETRIG + track still plays with the retrig rate. The setting is remembered at power-off. ON is the default.

**Drones.** ATMOS is a drone machine: with `GATE` on it sounds by itself while
the sequencer plays, with no trig in the pattern. Press `STOP` and it fades out with its
DECAY and its Space tail; press `PLAY` and it comes back. A trig on a droning track retunes
it without a gap. Notes played while the sequencer is stopped (keyboard, step preview) behave as with GATE off.

## Master EQ (GATE double tap)

A DJ-mixer EQ on the whole mix (the six tracks and the delay and reverb returns), just before the master volume
and the USB copy. It plays from a knob layer of its own:

1. Double-tap `GATE`. The GATE LED blinks once a second and the screen shows MASTER EQ with the
three bands (value in dB and a bar).
2. Turn **PITCH** = LOW, **DECAY** = MID, **COLOR** = HIGH. Centre (64) = 0 dB, with a notch so you can find it;
full left = the band is killed; full right = +6 dB. The bands cross at 250 Hz and 2.5 kHz and add back to the exact mix when flat.
3. Double-tap GATE again to leave. Double-tapping PUNCH switches to the PUNCH knob layer instead (only one layer at a time).

- **GATE moves to a long press:** hold GATE about half a second to switch it on or off (this is how you start a drone).
A single short press does nothing. FUNC + GATE works as stock.
- On the EQ layer, SHAPE, SWEEP and CONTOUR do nothing (so a stray turn changes nothing); LEVEL/DATA and the keys keep their normal job.
- The EQ is saved with the project. By MIDI: NRPN 1:63 / 1:64 / 1:65 on the FX channel (LOW / MID / HIGH); the DAW's FX page has the three bands and KILL buttons.
- Cost: nothing while all three bands are at 64; up to 3.9 % of a block when in use, counted in the CPU Lim budget.

# Filter and insert FX on every track

Every track, on every machine, has its own resonant filter with an envelope and an insert effect
after it, all set from the knob layer (double-tap PUNCH) or with MACHINES held. The signal runs machine → filter → insert FX → sidechain → level, pan and sends.

## The filter

| Layer + | Parameter | Range and use |
| --- | --- | --- |
| `LFO SPEED` | **Filter Type** · CC 26 | OFF (default) / LP (low-pass) / HP (high-pass) / BP (band-pass), all 12 dB per octave, and LP24 / HP24, steeper 24 dB per octave versions like Ableton's filter (they use a little more CPU, only on the tracks set to them). OFF leaves the sound untouched and costs nothing. |
| `SWEEP` | **Filter Cutoff** · CC 74 | 0–126 = 20 Hz to 20 kHz on a logarithmic curve, about 13 steps per octave, like Ableton's filters. On LP, 127 (the default) is fully open: the track passes through exactly as with Type OFF. On HP, 0 is fully open. |
| `CONTOUR` | **Filter Reso** · CC 71 | 0–127, from flat (Butterworth) up to a strong peak, about +18 to +25 dB above the passband at 127. The rest of the sound keeps its level and its low end. The peak saturates softly like an analog filter, growling instead of whistling. A strong Filter Env can sweep right to the top without the filter cutting out. Works on every type. |
| `DELAY` | **Filter Env** · CC 24 | How far the envelope moves the cutoff: left of centre lowers it, right raises it, centre (64) = no envelope. |
| `REVERB` | **Env Decay** · CC 25 | How fast the envelope returns, 5 ms to 10 s. It restarts on each note. |

- The five filter parameters save with the sound and take p-locks, LFO and velocity like any other parameter.
- One layout everywhere: on the layer, PITCH, DECAY, COLOR, SHAPE play the machine's extras (added machines; on the stock machines they stay the normal knobs), while SWEEP, CONTOUR, DELAY, REVERB play the filter on every track and LFO SPEED picks its type. Leave the layer and DELAY and REVERB are the sends again.

Reso at 127 on a loud track can reach full scale; turn the track's level down a little if it clips. The filter costs about 1 % of a block per filtered track.

> **Try this.** Type LP, Cutoff about 60, Reso 90, Env +40 and Env Decay 30 on a TONE or VACF track for a
quick acid pluck. Type HP with a high cutoff on a hat track thins it without touching the machine's own knobs.

## Insert FX

One effect per track, after the filter. It only affects its own track: a drive on the kick takes nothing from the others.

| Layer + | Parameter | Range and use |
| --- | --- | --- |
| `SWING` | **FX Type** · CC 27 | OFF (default), DRV, CRS, FLD, RNG, RES, RAT. OFF leaves the track exactly as without the mod. |
| `CHANCE` | **FX Amount** · CC 28 | 0–127, default 64. It glides without clicks and can be modulated. |

| Type | Effect | What Amount does | CPU per track |
| --- | --- | --- | --- |
| **DRV** | Drive | Gain up to ×16 into a cubic soft clipper, with level compensation. | 1.0 % |
| **CRS** | Bitcrush | Fewer bits and a lower sample rate together. | 0.2 % |
| **FLD** | Wavefold | Gain up to ×8 into a phase folder: metallic, hollow overtones. | 0.5 % |
| **RNG** | Ring modulator | Blend of a 300 Hz ring modulation: bell-like, inharmonic. | 0.6 % |
| **RES** | Resonator | Two resonant bands, 240 Hz and 2.6 kHz, from a light colour to near self-oscillation at 127; the low band is weighted ×4. Soft-limited, never hard-clipped. | 1.8 % |
| **RAT** | RAT distortion | After the ProCo RAT pedal: up to ×256 of gain in the mids but twelve times less in the lows, so a kick keeps its round low end while the attack turns square; the top darkens as the gain rises. Dense and mid-heavy, much harder than DRV. | 2.1 % |

- Both settings save with the sound and take p-locks. An LFO cannot jump the FX Type (an LFO on *None* leaves it alone); FX Amount can be modulated.
- Off the layer, SWING and CHANCE are the stock trig settings, and VOL + DIST is the stock Volume + Distortion.
- Sounds saved on the stock OS load with FX OFF, Amount 64.
- Six tracks of RES cost about 13 % of a block; with the filter at its worst on all six as well, about 20 %.

> **Try this.** DRV at 70 on a 909BD for a harder, rounder kick; RES at 110 on a hat track for metallic ringing; CRS on a
pad for lo-fi grit; RNG on a DX bell for a broken, clangorous tone; RAT at 100 on a kick for a square, overdriven attack with the low end intact.

## Attack

A fade-in on every track and every machine, the six Elektron machines included. Each note starts from silence and
rises to full level, after the filter and the insert effect, so the whole sound fades in: a soft pad, a bowed bass,
hats that turn into a shaker.

| Layer + | Parameter | Range and use |
| --- | --- | --- |
| `VOL + DIST` | **Attack** · CC 29 | 0 (default) = off, the track plays exactly as without it. 1 = 1.4 ms (softens a click), 20 ≈ 4 ms, 40 ≈ 13 ms, 64 ≈ 53 ms, 100 ≈ 0.4 s, 127 = 2 s. |

- Every trig starts the fade again from silence, so a note that retriggers cuts the tail of the one before, like an amp envelope.
- Saves with the sound and takes p-locks, LFO and velocity. Attack and FX Type are stored together: a p-lock of one also keeps the other's value on that trig.
- The screen shows **ATCK** while you turn it. It costs about 0.3 % of a block per track while a note fades in, nothing once it has.
- Machines that have their own Attack extra (GROWL, MACRO, SAMPLER, ATMOS Swell) keep it; this one comes on top.

# Extra parameters

The Model:Cycles has four sound knobs per machine. The knob layer (double-tap PUNCH, or MACHINES held)
adds up to four more on every added machine: PITCH, DECAY, COLOR and SHAPE turn into Extra 1 to 4.

- **Default 0 = the plain sound.** With every extra at 0, each machine plays exactly its own sound, sample for sample.
- **They behave like normal parameters:** they save with the sound, take p-locks (on the layer, hold a trig and turn), and answer MIDI on CC 20–23 or NRPN 1:40–1:43.
- **The screen names them** with a short label (for example `SLID`, `FFM`, `MUFF`, `ACC` on ACID) while you turn.
- List-type knobs show names, not numbers: MACRO models, the 606 and 909 voices, DX patches, ATMOS chords, Mallet (`METL2`) materials and the SAMPLER mode.
- The stock machines have no extras (all their parameters already have a knob).
- An extra costs CPU only while it is above 0 (up to about 2k instructions per voice).

The full list is in the quick-reference matrix (Chapter 2) and in each machine's table (Chapter 6, shaded rows).

For the drum machines, the extras follow the real machines and their classic hardware mods:

- **Accent** (909BD, 909) makes accented hits (PUNCH on) up to 6 dB louder, like turning up the 909's TOTAL ACCENT knob; plain hits are unchanged, and a loud accent rounds off softly under full scale instead of clipping. On 808BD the accent level is CONTOUR, as on the 808; on the 606 and 808, Accent Level.
- **Drift** (808BD, 909, 606, 808) gives every hit a slightly different pitch (up to ±25 cents) and level (about ±1 dB), as the parts of a real drum machine drift from hit to hit. At 0 every hit is identical.
- **Hardware mods:** the 909 kick and tom tuning mods on 909BD and 909, the R153/R147 mod on the 808 hat, and the R163, Samore and Analog Solutions mods on the 606.

On ACID the extras are Devil Fish style modifications.

# Machine reference

Each added machine with its knobs, its defaults and its extras. Shaded rows are the extras (knob layer, or
MACHINES held). PITCH, FINE, the keys, DECAY, PUNCH and GATE work as on the stock machines unless a table says otherwise.

Extra parameter, knob layer · Default = value of a fresh sound

## 1–6 · Stock machines

KICK, SNARE, METAL, PERC, TONE and CHORD are unchanged.

## 7–11 · Syntakt engines

Machines **7–11** are the five digital engines from the Elektron Syntakt. Their Syntakt parameter names appear on the Model:Cycles screen. Each engine has four main parameters and PUNCH; these are the same controls as on the Syntakt engines. Machine changes load the engine defaults.

| # | Machine | Sound | COLOR (default) | SHAPE (default) | SWEEP (default) | CONTOUR (default) | PUNCH |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 7 | SD VINTAGE (`SDVtg`) | Vintage snare | Inharm (0) | Freq Complex (110) | Pitch Sweep (74) | Mod Envelope (80) | Punch |
| 8 | CP VINTAGE (`CPVtg`) | Vintage clap | Body Char (24) | Balance (25) | Spacing Crunch (46) | Body Envelope (37) | Punch |
| 9 | SY TOY (`SYToy`) | Tuned, toy-like percussion | Form (24) | Impact (60) | Bright (110) | Partial Decay (64) | Punch |
| 10 | SY BITS (`SYBit`) | Two digital oscillators with rate and bit reduction | Detune (52; range 40–88) | Balance (102) | Rate Redux (0) | Waveform (21) | Bit Redux (80) |
| 11 | SY SWARM (`SYSwm`) | Swarm of detuned saws | Noise Mod (20) | Detune Anim (15) | Detune (70) | Osc Mix (127) | Sub-octave (on) |

PITCH and DECAY set note and envelope behavior on the five Syntakt engines. Their voices are managed by the firmware's CPU governor: when sustained load is too high, it fades the least audible voice, prioritizing muted tracks and then quieter tracks. A brief CPU peak does not trigger voice reduction.


KICK, SNARE, METAL, PERC, TONE and CHORD are Elektron's own engines, unchanged. Their COLOR, SHAPE, SWEEP and CONTOUR work
exactly as described in the Model:Cycles manual. They have no extras; the per-track filter works on them.

### 12 RUMBL Kick

A rumble kick: a sine kick with pitch drop, held at full level for a moment, fed into a dark 4-line feedback delay network. Its own envelopes: the rumble outlives the kick. C4 at PITCH 64 = a 52 Hz (G#1) kick. DECAY = kick body, 60 ms to 3 s.

| Control | Parameter | Default | What it does |
| --- | --- | --- | --- |
| COLOR | Tail | 64 | Rumble length (t60), 0.15 to 6 s. |
| SHAPE | Damp | 40 | Rumble low-pass, 41 Hz to 1.2 kHz. |
| SWEEP | Drive | 40 | Kick + rumble into the soft clipper, ×0.5 to ×4 (the only knob meant to distort). |
| CONTOUR | Hold | 0 | The kick body stays at full level for 0–500 ms before DECAY starts; the rumble is fed longer and the tail gets bigger. |
| LAYER + PITCH | Sweep `SWP` | 0 | Pitch drop: 0 = 2.5 octaves, up to 5. |
| LAYER + DECAY | Sweep Time `STIM` | 0 | How fast the pitch drops: 0 = the quick original drop (20 ms), up to a long 135 ms zap. |
| LAYER + COLOR | Rumble Level `RLVL` | 0 | 0 = standard, up to ×3. |
| LAYER + SHAPE | Tail Pitch `TPIT` | 0 | 0 = long rolling loops; up = shorter loops, higher metallic ring. |

Source: original code (MIT) · CPU 5.8 / 9.0 % of a block (defaults / charge)

### 13 808BD Kick

TR-808 kick from a circuit model, tuned against recordings of real 808s. A new hit rings on top of the old tail instead of cutting it (no click on fast hits). DECAY 64 fades out in about 1.5 s like a classic 808, 0 in 0.1 s, 127 in about 4 s. CONTOUR is the 808's accent level.

| Control | Parameter | Default | What it does |
| --- | --- | --- | --- |
| COLOR | BD Tone | 64 | Tone. |
| SHAPE | BD Drop | 64 | Pitch drop depth. |
| SWEEP | Drop Time | 64 | Pitch drop time. |
| CONTOUR | Accent | 0 | Accent level: accented hits (PUNCH on) up to +6 dB, as on the 808. 0 = no accent. |
| LAYER + PITCH | Drift `DRFT` | 0 | Each hit gets a slightly different pitch (up to ±25 cents) and level (about ±1 dB), like the parts of a real drum machine drifting from hit to hit. 0 = every hit identical. |
| LAYER + DECAY | Tail `TAIL` | 0 | Decay stretched up to near-infinite. |
| LAYER + COLOR | Click `CLIK` | 0 | A second click on the attack. |

Source: an original TR-808 circuit model (MIT) · CPU 1.8 / 4.5 % of a block (defaults / charge)

### 14 909BD Kick

TR-909 kick from analog circuit models, tuned against recordings of real 909s. The extras follow the 909's own accent and classic kick mods.

| Control | Parameter | Default | What it does |
| --- | --- | --- | --- |
| COLOR | BD Attack | 64 | Attack click: 64 sounds like an original 909 at its usual setting, 127 = the 909's full attack, 0 = none. The top of the click is softened. |
| SHAPE | BD Shape | 64 | Waveshape of the kick. |
| SWEEP | BD Sweep | 64 | Pitch sweep depth. |
| CONTOUR | Sweep Time | 64 | Pitch sweep time. |
| LAYER + PITCH | Accent `ACC` | 0 | Accented hits (PUNCH on) up to 6 dB louder, like turning up the 909's TOTAL ACCENT; plain hits are unchanged. Loud accents round off softly under full scale instead of clipping. |
| LAYER + DECAY | Tune Decay `TDEC` | 0 | Pitch envelope decay extended up to 4× (a longer, boomier pitch drop). |
| LAYER + COLOR | Click `CLIK` | 0 | Attack transient level. |
| LAYER + SHAPE | Tone `TONE` | 0 | Tilt EQ: darker, lows up and highs down. |

Source: DMDaudio model909 (MIT) · CPU 4.3 / 9.0 % of a block (defaults / charge)

### 15 606 Drums

A TR-606 kit in one machine; SHAPE picks the voice on each trig (lock it per step). No clap. PITCH tunes (64 = the 606), DECAY sets the decay (÷6 to ×6; the screen reads −64 to +63, 0 = the 606), PUNCH is the accent (+3 dB). Tuned against recordings of a real 606.

| Control | Parameter | Default | What it does |
| --- | --- | --- | --- |
| COLOR | Tone | 64 | BD click tone · SD wire tone · toms noise tone · hats/cymbal band-pass centre. Reads −64 to +63 on the screen, 0 = the 606. |
| SHAPE | Voice | 0 | BD SD LT HT CH OH CY (shown by name). |
| SWEEP | Sweep | 64 | BD pitch drop · SD shell bend · tom glide · hats/cymbal high-pass. |
| CONTOUR | Noise | 64 | BD click level · SD snappy · tom stick noise · noise in the metal. |
| LAYER + PITCH | Drift `DRFT` | 0 | Each hit gets a slightly different pitch (up to ±25 cents) and level (about ±1 dB), like the parts of a real drum machine drifting from hit to hit. 0 = every hit identical. |
| LAYER + DECAY | Long Decay `LONG` | 0 | Decay stretched up to ×15 (the R163 kick mod: an 808-length boom). |
| LAYER + COLOR | Sweep `SWP` | 0 | Extra pitch envelope: kick (Samore mod), toms (Analog Solutions mod), snare bend. |
| LAYER + SHAPE | Accent Level `ACC` | 0 | 0–64: unaccented hits rise to accent level. 64–127: every hit up to +6 dB. |

The extras act on the voice SHAPE currently selects.

Source: original code, after Matthew Fecher's TR-606 analysis (MIT) · CPU 6.2 / 9.5 % of a block (defaults / charge)

### 16 707 Percussion

TR-707 style percussion: the parts the 909, 808 and 606 kits lack. SHAPE picks the part on each trig: CB cowbell, TB tambourine, CP hand clap, RS rim shot, CR crash, RD ride. Each part keeps ringing when another one plays on the same track (a crash under a cowbell); the knobs act on the last part played, the others keep the settings of their trig. Every part is synthesised, with no 707 sample, at the 707's lo-fi grain: 24 kHz and 8 bits, the cymbals 6 bits. PITCH tunes the part (64 = as named, ±2 octaves), DECAY sets its length (64 = as named, 0 = very short, 127 = six times longer), PUNCH is the accent.

| Control | Parameter | Default | What it does |
| --- | --- | --- | --- |
| COLOR | Tone | 64 | CB and CP: the band, ±1 octave. TB: the pitch of the jingles. RS: drive into the clip. CR and RD: the high-pass, ±1 octave. |
| SHAPE | Voice | CB | CB, TB, CP, RS, CR, RD, taken at each trig (p-lock it to play several parts on one track). |
| SWEEP | Snap | 64 | CB: the stick click. TB: the shaker noise. CP: the tail. RS: the click. CR: noise in the metal. RD: bell ↔ wash. |
| CONTOUR | Spread | 64 | CB: the interval of its two tones. TB: the spacing of the three shakes. CP: the spacing of the claps. RS: the upper tone. CR and RD: the spread of the metal tones. |
| LAYER + PITCH | Drift `DRFT` | 0 | Pitch (up to ±25 cents) and level (±1 dB) vary a little from hit to hit. |
| LAYER + DECAY | Long Decay `LONG` | 0 | Lengthens DECAY, up to 50 times: long crashes and rides. |
| LAYER + COLOR | — | 0 | Unused. |
| LAYER + SHAPE | Accent Level `ACC` | 0 | How much louder PUNCH hits are. |

Source: original code (MIT) after the published descriptions of the TR-707; no sample, no code from elsewhere · CPU ≈ 5 / 14.0 % of a block (one part at defaults, estimated / charge)

### 17 808 Hats & cymbal

The TR-808 hi-hat and cymbal in one machine: six square oscillators through band-pass and high-pass filters. SHAPE picks the voice on each trig: 0–63 the hat, 64–127 the cymbal, and within each half it is that voice's high-pass. The hat and the cymbal each keep ringing when the other is hit. The cymbal plays 32 steps longer than DECAY (DECAY 32 = a closed-ish hat).

| Control | Parameter | Default | What it does |
| --- | --- | --- | --- |
| COLOR | Color/ Tone | 64 | Hat: colour of the metal (band-pass) · cymbal: low ↔ high band. Reads −64 to +63 on the screen, 0 = the 808. |
| SHAPE | Voice HPF | 32 | 0–63 hat, 64–127 cymbal; within each half, the high-pass cutoff (32 and 96 = the old default). |
| SWEEP | Res/Hi Decay | 64 | Hat: filter resonance · cymbal: decay of the high band. |
| CONTOUR | Noise/ Spread | 0 | Hat: noise added · cymbal: spread of its two bands (64 = the old default). |
| LAYER + PITCH | Metal Tune `TUNE` | 0 | Retunes the cowbell oscillator pair (more metallic). |
| LAYER + DECAY | Drift `DRFT` | 0 | Each hit a slightly different level (about ±1 dB), like a real 808. |
| LAYER + COLOR | Filter/ Curve `FCRV` | 0 | Hat: band-pass and high-pass down by up to 1.5 octaves (R153/R147 mod) · cymbal: from exponential toward a linear decay, louder longer tail. |
| LAYER + SHAPE | Accent Level `ACC` | 0 | Accented hits (PUNCH on) up to +6 dB, as on the 808. |

Source: an original TR-808 circuit model (MIT) · CPU 5.0 / 16 % of a block (defaults / charge)

### 18 909 Drums

The TR-909 kit apart from the kick, in one machine: SHAPE picks the voice on each trig (lock it per step): low, mid and high tom, rim shot, clap, closed and open hat, ride, crash and snare. Each part keeps ringing when another is hit (a clap does not cut a tom, a hat does not cut the crash), as on the real 909. The knobs go to the voice of the last trig.

| Control | Parameter | Default | What it does |
| --- | --- | --- | --- |
| COLOR | Tone/ Noise | 64 | Toms: noise in the tom · rim/clap: tone · hats: band-pass centre · ride: bell ↔ wash · crash: low ↔ high band. |
| SHAPE | Voice | 0 | LT MT HT RIM CLP CH OH RD CR SD (shown by name). |
| SWEEP | Sweep/ Spread | 64 | Toms: pitch sweep depth · clap: spread · hats: high-pass · ride: bell pitch · crash: swell length. |
| CONTOUR | Time/ Burst | 64 | Toms: pitch sweep time · clap: burst · hats and cymbals: noise in the metal. |
| LAYER + PITCH | Accent `ACC` | 0 | Accented hits (PUNCH on) up to 6 dB louder, like turning up the 909's TOTAL ACCENT; plain hits are unchanged. Loud accents round off softly under full scale instead of clipping. |
| LAYER + DECAY | Range/ Tail `TAIL` | 0 | Toms: wider pitch drop (tuning mod) · clap: longer tail, rim: longer ring · hats/cymbals: Long Decay (up to ×15). |
| LAYER + COLOR | Drift `DRFT` | 0 | Each hit gets a slightly different pitch (up to ±25 cents) and level (about ±1 dB), like the parts of a real drum machine drifting from hit to hit. 0 = every hit identical. |
| LAYER + SHAPE | Tone `TONE` | 0 | Toms, rim, clap and snare: tilt EQ, darker to brighter. No effect on the hats. |

SD (Voice 9) is the 909 snare: two tuned shells with a pitch bend and a snappy noise path, tuned against recordings of real 909 snares (about 178 Hz at C4). On the SD, COLOR is SNAPPY, SWEEP the shell bend, CONTOUR the shell decay and DECAY the snappy length (the 909's TONE knob).

Source: DMDaudio model909 (MIT) for the toms, rim and clap; original code for the hats and cymbals · CPU 8.3 / 20.5 % of a block (defaults / charge)

### 19 BIAS Percussion

A percussion and drone voice: six oscillators with their own decays and an unlimited wavefolder, all on an internal clock locked to the pitch. From deep toms and kicks to bells, metal and buzzing drones. PITCH and FINE tune it (two octaves below the note, as the original); DECAY runs from 10 ms to 4 s, 127 drones; GATE holds the envelopes at half level while the note is held.

| Control | Parameter | Default | What it does |
| --- | --- | --- | --- |
| COLOR | Harm | 40 | Harmonics: one tone, a second one over the first quarter, then four upper partials. |
| SHAPE | Morph | 43 | Oscillator shape: sine, triangle, saw, square, and blends; snaps onto each pure shape. |
| SWEEP | Spread | 16 | Partial ratios from harmonic 1-2-3-4-5-6 to inharmonic 1-2-3-5-7-11. |
| CONTOUR | Fold | 24 | Wavefolder threshold; above 96, pulses at the folded peaks. |
| LAYER + PITCH | Liquid `LIQ` | 0 | Pitch drop on the hit, 0 to +36 semitones (0 = PUNCH gives the original's +24 drop). |
| LAYER + DECAY | Liq Time `LQTM` | 0 | Length of the pitch drop: 0 = 25 ms, otherwise 5 to 150 ms. |
| LAYER + COLOR | Strike `STRK` | 0 | A noise burst on the attack. |
| LAYER + SHAPE | Drive `DRV` | 0 | Gain ×1 to ×16 into the output limiter. |

Lighter than the original: internal clock 12–24 kHz, shapes snapped, 512-point tables and quiet oscillators skipped, about 30 % less CPU at the defaults.

Source: Ported from 100demons' bias 2.0 (MIT): a clean-room voice after the published description of the Noise Engineering Basimilus Iteritas Alia (no Noise Engineering code) · CPU 2.5 / 6.0 % of a block (defaults / charge)

### 20 ACID BassDevil Fish

A TB-303 style bass: saw or square into a resonant filter with its own envelope, slides from your trigs, and a drive, tuned against a Behringer TD-3. The four extras are Devil Fish style modifications.

| Control | Parameter | Default | What it does |
| --- | --- | --- | --- |
| COLOR | Cutoff | 40 | Filter cutoff, down to 100 Hz. |
| SHAPE | Reso | 90 | Resonance. |
| SWEEP | Env Mod | 80 | Filter envelope depth. |
| CONTOUR | Drive | 0 | From warmth to a crunchy growl. |
| DECAY | Decay |  | Filter envelope (200 ms to 2 s) and amp decay. |
| PUNCH | Wave |  | Off = saw, on = square. |
| GATE | Gate |  | On: the note holds while the trig lasts, then decays with DECAY. |
| LAYER + PITCH | Slide Time `SLID` | 0 | 0 = the stock 50 ms slide, up to a 1 s glide. |
| LAYER + DECAY | Filter FM `FFM` | 0 | Devil Fish: the oscillator modulates the cutoff, up to ±3 octaves. Metallic sidebands, a growl that follows the note. Try 40, then full with a low cutoff. |
| LAYER + COLOR | Muffler `MUFF` | 0 | Devil Fish: soft clipping after the VCA (gain ×1 to ×8). Loud attacks are squashed and the note gets louder and fatter (about +13 dB at the top), with peaks capped. Try 80. |
| LAYER + SHAPE | Accent `ACC` | 0 | 303 accent driven by velocity: cutoff jump, louder hit and the stacked “wow” on close accents. |

Slide: make a trig longer (LEN 1.06, 1/8 … INF) than the gap to the next trig and the note glides into the next one instead of retriggering.

TD-3 tuning: a gentle low cut after the filter (150 Hz, up to 300 Hz with RESO) so the fundamental no longer swamps the harmonics, the square high for 44 % of the cycle, and the cutoff reaching down to 100 Hz. Closer to the TD-3: about 2.5 dB average harmonic error on the saw and 2.7 dB on the square.

Source: After Robin Schmidt's Open303 (MIT), rewritten in integer code; Devil Fish ideas after Robin Whittle's TB-303 mod · CPU 5.5 / 9.0 % of a block (defaults / charge)

### 21 GROWL Bass

A dark, growling bass: three detuned saws that drift slowly, a sub, a noise layer and a drive into a dark low-pass, with a fast growl (4 to 32 Hz) on the filter, the level and, at high depth, the pitch. DECAY, PUNCH, GATE and velocity: the OS amp envelope, as on TONE.

| Control | Parameter | Default | What it does |
| --- | --- | --- | --- |
| COLOR | Detune | 40 | Spread of the two side saws, 2.5 to 60 cents: slow beating low down, a wide chorus at the top. |
| SHAPE | Growl Rate | 72 | 4 to 32 Hz (about 13 Hz at 72); restarts at each note. |
| SWEEP | Growl Depth | 64 | 0 = none. Opens and closes the filter (up to ±2 octaves) and the level (to −12 dB); the top quarter wobbles the pitch too (±1.5 semitones). |
| CONTOUR | Tone | 60 | Low-pass cutoff, about 30 Hz to 6 kHz, half key tracking. |
| LAYER + PITCH | Sub Level `SUB` | 0 | Sine one octave below the note; 0 = none. |
| LAYER + DECAY | Attack `ATK` | 0 | 0 = none; up = a fade-in after each trig, 1.3 ms to 3 s. |
| LAYER + COLOR | Noise `NOIS` | 0 | White noise into the drive and the filter; 0 = none. |
| LAYER + SHAPE | Drive `DRV` | 0 | 0 = warm; up to ×16 into a soft knee (hard clipping), before the filter. |

Best between C1 and C2. Try SHAPE 110 and SWEEP 90 for a fast 23 Hz snarl, or Drive 100 with Tone low for a dark, saturated sub.

Source: original code (MIT) · CPU 4.8 / 7.0 % of a block (defaults / charge)

### 22 MACRO Synth

A macro-oscillator with 47 synthesis models: classic and sync waves, triple oscillators, swarm, filtered waves, vowels and formants, FM, physical models, drums, wavetables and noise. Layer + PITCH sets Glide and Layer + DECAY adds Noise. DECAY, GATE and PUNCH work as on TONE.

| Control | Parameter | Default | What it does |
| --- | --- | --- | --- |
| COLOR | Timbre | 64 | First Braids parameter; what it does depends on the model. |
| SHAPE | Model | 0 | Picks one of the 47 models (0–46), shown as a 3-letter name. Lock it on a step to change model per step. |
| SWEEP | Color | 64 | Second Braids parameter; depends on the model. |
| CONTOUR | Env Timbre | 0 | Lets the amp envelope open the timbre: each note starts brighter and closes as it fades. |
| FUNC + PITCH | Lo-fi |  | Centre = off. Left: sample rate down from 48 kHz to about 4 kHz (46K…4K). Right: 12 bits down to 2 (12B…2B). |
| LAYER + PITCH | Attack `ATK` | 0 | A fade-in at the start of each note, 1 ms to 2 s. |
| LAYER + DECAY | Env Color `ENVC` | 0 | Envelope amount on the second parameter (Color). |
| LAYER + COLOR | Lofi Bits `BITS` | 0 | Bit reduction on its own knob. |
| LAYER + SHAPE | Lofi Rate `RATE` | 0 | Sample-rate reduction on its own knob. |

Models in order: CSW MRF SSQ SNT BUZ QSB SSB QSY SSY · 3SW 3SQ 3TR 3SN 3RM · SWM CMB TOY · FLP FPK FBP FHP · VSM VOW FOF HRM · FM FBM CFM · PLK BOW BLW FLT BEL DRM · KCK CYM SNR · WTB WMP WLN WPP · NOI TPK CLK CLD PRT QPS.

Source: Braids by Émilie Gillet (MIT), compiled unchanged · CPU 4.0 / 15 % of a block (defaults / charge)

### 23 VACF Synth

A virtual-analog voice: a variable-shape oscillator and a sub into two state-variable filters, with a filter envelope, hard sync, a detuned second oscillator and drive. DECAY, PUNCH and GATE: the OS amp envelope.

| Control | Parameter | Default | What it does |
| --- | --- | --- | --- |
| COLOR | Cutoff | 50 | −2 to +8 octaves from the note (follows the keyboard). |
| SHAPE | Reso | 40 | None to self-oscillation. |
| SWEEP | Env Mod | 60 | Filter envelope 0 to +5 octaves, decaying with DECAY. |
| CONTOUR | Wave | 0 | 0–63 saw → square, 64–127 square → narrow pulse. |
| LAYER + PITCH | Sync `SYNC` | 0 | Oscillator hard-synced and swept 0 to +36 semitones. |
| LAYER + DECAY | Detune `DET` | 0 | A second oscillator 0 to +40 cents (reese). |
| LAYER + COLOR | Sub `SUB` | 0 | Triangle one octave down, up to 0.8. |
| LAYER + SHAPE | Drive `DRV` | 0 | Input gain ×0.85 to ×5.85 into the first clipper. |

Source: After the Plaits virtual-analog VCF engine by Émilie Gillet (MIT); written from scratch · CPU 6.8 / 14.0 % of a block (defaults / charge)

### 24 XMOD Synth

Cross-modulation: a carrier at the note and a modulator at a musical ratio, combined by six algorithms that CONTOUR morphs through. Waves are deliberately not band-limited. DECAY, PUNCH and GATE: the OS amp envelope.

| Control | Parameter | Default | What it does |
| --- | --- | --- | --- |
| COLOR | Timbre | 40 | The algorithm's amount (fade, fold gain, ring drive, XOR bits, comparator mix). |
| SHAPE | Mod Ratio | 40 | 1/4, 1/2, 1, 3/2, 2, 5/2, 3, 4, 5, 6, 7. |
| SWEEP | Mod Wave | 0 | Sine → triangle → saw → square. |
| CONTOUR | Algo | 50 | Crossfade → fold → diode ring → ring → XOR → comparator. |
| LAYER + PITCH | Car Wave `CWAV` | 0 | Carrier wave: sine → triangle → saw → square. |
| LAYER + DECAY | Mod Env `MENV` | 0 | Timbre jumps up at each trig and decays (a quarter of DECAY). |
| LAYER + COLOR | Detune `DET` | 0 | Modulator 0 to +1 semitone. |
| LAYER + SHAPE | Crush `CRSH` | 0 | Sample-and-hold 1–32 and 17 down to 5 bits. |

Source: After the Warps cross-modulation algorithms by Émilie Gillet (MIT); written from scratch · CPU 5.1 / 7.0 % of a block (defaults / charge)

### 25 UBSAW Synth

The JP-8000 “supersaw”: seven detuned saws, plus two or three chord saws on the same chords as ATMOS, on the detune and mix curves measured on the original. Every saw starts at a random phase on each note and drifts slowly, so the sound stays wide and alive. Trance and hoover stabs, wide leads, pads. DECAY, PUNCH and GATE: the OS amp envelope.

| Control | Parameter | Default | What it does |
| --- | --- | --- | --- |
| COLOR | Detune | 64 | Spread of the six side saws, from unison to the full JP-8000 spread; most of the travel is in the subtle range, the top end opens fast. |
| SHAPE | Mix | 80 | 0: the centre saw alone; up: the side saws come in as the centre one drops back. |
| SWEEP | Chord | 0 | OFF, then the chords of ATMOS, shown by name: OCT 5TH MIN MI7 MI9 M11 SU2 SU4 MAJ MA7 DRK CLU. The note you play is the supersaw; the other notes of the chord come in as plain saws (OCT and 5TH add the octave below too). |
| CONTOUR | Chord Level | 0 | How loud the chord saws are: 0 = balanced under the supersaw, up to three times louder. Does nothing with Chord OFF. |
| LAYER + PITCH | Low Cut `LCUT` | 0 | Thins the low end with a high pass that follows the note, up to twice its pitch, like the JP-8000's supersaw filter. For a real filter, use the track filter. |
| LAYER + DECAY | Drift `DRFT` | 0 | Adds a slower random detune to each saw, up to about 12 cents. |

For a fade-in, use the track's Attack (knob layer, VOL + DIST); for a low pass, the track filter (LP or LP24). UBSAW has no filter or Attack of its own since the cleanup of 19/11/2026: projects saved before then sound different (CONTOUR is now Chord Level, the old Attack value becomes Low Cut, and the chord numbers follow the new list).

Source: original code (MIT) on Adam Szabo's analysis of the JP-8000 super saw (2010); idea of Graham Keane's UberSaw (MIT), no code used · CPU 4.6 / 7.5 % of a block (defaults / charge)

### 26 DX Synth

Six-operator FM like a DX7: the 32 classic algorithms, per-operator envelopes, feedback, and a bank of 32 dark sounds of its own (no Yamaha patches). C4 at PITCH 64. DECAY, PUNCH and GATE: the OS amp envelope; the end of the note releases the operator envelopes.

| Control | Parameter | Default | What it does |
| --- | --- | --- | --- |
| COLOR | Patch | 0 | One of 32 sounds, shown by name. Metal: BEL TUB GNG ANV CLG PIP SHD CHN · basses: BAS SUB RBS GRW · leads: SAW SQR · brass: BRS STB HRN · keys and pads: ORG PAD DRN · drums: HIT KIK SNR HAT CYM TOM · noise and FX: ZAP SIR NOI SCR BLD VOX. Or the 32 voices of a DX7 bank you build in (see [Your own DX sounds](#c1-dx)). |
| SHAPE | Bright | 64 | Level of the modulators, −18 to +18 dB around the patch. Reads −64 to +63 on the screen, 0 = as the patch. |
| SWEEP | Env Time | 64 | Every envelope ×4 faster (−64) to ×4 slower (+63); reads −64 to +63 on the screen, 0 = as the patch. |
| CONTOUR | Algo | 0 | PAT = the patch's own algorithm, A1–A32 = DX7 algorithms 1–32. |
| LAYER + PITCH | Feedback `FB` | 0 | 0 = the patch's; up adds up to 7 steps of operator feedback. |
| LAYER + DECAY | Op6 Ratio `OP6R` | 0 | 0 = the patch's; up sweeps operator 6 from ½ to 32× the note, continuously. |
| LAYER + COLOR | Vel Sens `VELS` | 0 | 0 = the patch's; up makes soft notes darker (the modulators follow velocity). |
| LAYER + SHAPE | Detune `DET` | 0 | 0 = none; up spreads the six operators by up to ±24 cents. |

Source: original 6-operator FM (MIT); the 32 DX7 algorithms in Plaits' encoding (Émilie Gillet, MIT) · CPU 6.5 / 10.5 % of a block (defaults / charge)

### 27 CHIPS Chiptune

CHIPS plays a hard-synced square wave through the notes of a selected chord, one after another as a fast arpeggio inside each trig. Every trig starts again on the root. With the default OCT shape it plays a single note. A stepped triangle bass can follow the arpeggio one octave below.

| Control | Screen label | Range and behavior |
| --- | --- | --- |
| COLOR | Chips Wave (`WAVE`) | 64 is the default, close to a square wave. Lower values narrow the pulse and thin the sound; higher values bring in more overtones from the hard-synced square. |
| SHAPE | Chips Chord (`CHRD`) | 0–11 OCT plays only the root (default); 12–23 5; 24–34 SUS; 35–46 minor; 47–58 m7; 59–69 m9; 70–81 m11; 82–93 6/9; 94–104 M9; 105–116 M7; 117–127 major. Chord tones stay within one octave: for example, m7 is 0, 3, 7 and 10 semitones above the root. |
| SWEEP | Chips Sweep (`SWEP`) | 64 is neutral. Higher values start above the note and fall into pitch; lower values rise from below. At either end the sweep spans four octaves. |
| CONTOUR | Chips Arp (`ARP`) | 0–63 follows tempo divisions: 1/4 (0–9), 1/4T (10–18), 1/8 (19–27), 1/8T (28–36), 1/16 (37–45, default), 1/16T (46–54) and 1/32 (55–63). 64–127 switches to a free rate from 16 to 64 notes per second. |

PITCH and FINE tune the root note. DECAY, GATE and PUNCH shape the note as on TONE. Hold MACHINES and press PUNCH to toggle the sub bass, or GATE to switch between an upward arpeggio and up-down motion. Holding TRIG keys with MACHINES and pressing either control locks that switch opposite to the track on those steps; repeat the action to return the steps to track control. The sub follows the arpeggiated notes and is as loud as the square wave with PUNCH on, or 6 dB lower with PUNCH off.

Source: CHIPS, model27 (MIT), based on the Mutable Instruments Plaits chiptune model (MIT).

### 28 MAXSAW Synth

MAXSAW layers seven sawtooths: one at the played pitch and six detuned around it. COLOR spreads the outer saws and SHAPE mixes them against the centre saw. A tracking low cut thins the stack as SWEEP rises. CONTOUR sets their phase positions at each trig; the default makes the starting positions vary, while zero starts all seven together. A softer sub saw two octaves below can add weight.

| Control | Screen label | Range and behavior |
| --- | --- | --- |
| COLOR | MaxSaw Detune (`DET`) | 0 puts all seven saws on the note. Detuning grows gradually at first, then widens more quickly; 64 is the default. |
| SHAPE | MaxSaw Mix (`MIX`) | 0 is mostly the centre saw. At 95 (default), the centre saw is as loud as each outer saw; at 127 the outer saws are louder. |
| SWEEP | MaxSaw Tone (`TONE`) | A low cut that follows the note. 32 is the default, just below the note. Each 16 steps moves the cutoff by about an octave; 0 cuts two octaves below the note for a fuller sound, while higher values make the sound thinner and quieter. |
| CONTOUR | MaxSaw Phase (`PHAS`) | Sets how spread out the saws' starting phases are at each trig. 127 is the default, with varying start points; 0 starts them together. |

PITCH and FINE tune the stack. DECAY, GATE and PUNCH shape the note as on TONE. Hold MACHINES and press PUNCH to toggle the sub; use a TRIG lock with MACHINES and PUNCH to invert the sub state on selected steps. The sub is a softened saw two octaves below the note and is mixed after the low cut, so SWEEP does not remove it. With COLOR low and CONTOUR below about 24, the aligned saws can briefly distort at the attack.

Source: MAXSAW, model27 (MIT), following Adam Szabo's published Super Saw analysis.

### 29 TERRA Synth

TERRA traces a circle over a wave surface once per period of the note; the surface height becomes the sound. Its eight surfaces range from smooth tones to bright, sharp waves. COLOR blends between surfaces, SHAPE sets the circle size, SWEEP moves it across the surface, and CONTOUR mixes in an auxiliary sine wave that the surface bends, giving a sound close to FM.

| Control | Screen label | Range and behavior |
| --- | --- | --- |
| COLOR | Terra Surface (`SURF`) | Blends between eight surfaces. Their approximate centers are 0, 17, 35, 52, 69, 86, 104 and 121; 0 selects surface 1 by default. |
| SHAPE | Terra Radius (`RAD`) | Sets the circle size. Small values approach a sine wave on most surfaces; 64 is the default middle size and 127 uses the full surface for the richest sound. The circle narrows automatically on very high notes to keep them clean. |
| SWEEP | Terra Shift (`SHFT`) | 64 is the default center of the surface. Moving toward 0 or 127 sends the circle toward an edge and simplifies the sound; at 0 its path becomes a line. |
| CONTOUR | Terra Aux (`AUX`) | Mixes the auxiliary sound: 0 is the surface alone (default), 64 is an even mix, and 127 is the auxiliary sound alone. |

Surfaces 1–5 are built from wave shapes: surface 1 has few overtones; 2 has many and little fundamental; 3 and 4 emphasize the octave above the note; 5 has a strong fundamental and overtones through the sixth. Surfaces 6–8 scan Plaits wavetable data, from short spikes to the brightest and sharpest surfaces. PITCH and FINE tune the note. Layer + PITCH sets Glide and Layer + DECAY adds Noise. DECAY, GATE and PUNCH work as on TONE. A new trig on a still-ringing track moves to the new note without cutting the sound.

Source: TERRA, model27 (MIT), based on the Mutable Instruments Plaits wave-terrain model and its wavetable data (MIT).

### 30 VOSIM Synth

VOSIM shapes two sine formants into a repeating window on every period of the note, from vowel-like tones to buzz. COLOR sets the first formant, SHAPE sets the quieter second formant, and SWEEP determines how much both follow the played note. CONTOUR changes the window from round to a fade within each period.

| Control | Screen label | Range and behavior |
| --- | --- | --- |
| COLOR | Vosim F1 (`FRM1`) | Sets the first formant as a note number: each step is a semitone and 69 is A4 at 440 Hz. 77 is the default, about 700 Hz. |
| SHAPE | Vosim F2 (`FRM2`) | Sets the second formant at half level. 86 is the default, about 1200 Hz. Defaults 77 and 86 give an “a” vowel; 62 and 79 give an “o” vowel. |
| SWEEP | Vosim Follow (`TRCK`) | Sets note tracking: 0 is fixed (default), 64 is halfway, and 127 tracks fully so the vowel stays similar across notes. On C5, changing SWEEP has no effect. |
| CONTOUR | Vosim Window (`WIND`) | 0 is a round window (default). Turning right fades the formants within each period in 17 steps, making the tone buzzier while keeping a similar level. |

PITCH and FINE tune the note. Layer + PITCH sets Glide and Layer + DECAY adds Noise. DECAY, GATE and PUNCH work as on TONE. A new trig on a still-sounding track moves the level to the new note without restarting the formant period. At default settings VOSIM is about 5 dB quieter than TONE, though its peaks are similar; raise track level when needed. Very bright formants with PUNCH on and CONTOUR near maximum can clip briefly.

Source: VOSIM, model27 (MIT), based on the Mutable Instruments Braids VOSIM oscillator (MIT).

### 31 Vlvt String ensemble

Vlvt makes sustained string-machine chords in the spirit of a Solina. Each chord voice has 8′ and 4′ sawtooth layers, a tone control and a three-tap ensemble. PITCH and FINE transpose or tune the whole chord.

| Control | What it does |
| --- | --- |
| SHAPE | Chooses a chord from the CHORD machine's list, with the same names. The first setting plays one note; the unison settings play two or four slightly detuned notes. |
| COLOR | Balances the octave layers: 0 is only 8′, 64 mixes both, and 127 is only 4′. |
| SWEEP | Sets tone brightness, from a dark sound to a bright one. |
| CONTOUR | Sets ensemble depth: 0 is dry and 127 gives the fullest modulation. |
| DECAY / Layer + DECAY | DECAY sets the amp release. On the knob layer, DECAY selects the strum pattern: UP, DOWN, RND, 1324, 1423, 4132, 4231, ROOT or TOP. |
| Layer + PITCH | Sets strum time from off to about 250 ms, spreading the chord notes across the onset. |
| GATE | Holds the chord while its trig or MIDI note is held, then lets it decay on release. |

Use a short strum for a picked chord and a longer one for a staggered entrance. The oscillators keep running between trigs, which helps sustained notes feel continuous.

### 32 Monom Monophonic synth

Monom is a warm, monophonic lead and bass voice inspired by classic analog synths. Use the track filter for deeper tone shaping. PITCH and FINE set the note; the four main knobs shape its oscillator and level.

| Control | What it does |
| --- | --- |
| COLOR | Selects SAW, SQR, PWM, S+P (saw plus square), TRI, SYNC, DTN (detuned saw) or RING. |
| SHAPE | Changes the selected wave: rounds the saw peak, varies square pulse width, sets the square mix, folds TRI, changes the SYNC ratio, or adjusts DTN / RING. |
| SWEEP | Adds a square sub oscillator one octave below the note. |
| CONTOUR | Adds asymmetric drive, from a cleaner tone to a more saturated one. |
| Layer + PITCH | Sets glide from the previous note into the new one. |
| Layer + DECAY | Adds noise. DECAY itself still sets the amp decay. |
| GATE | Holds the note while its trig or MIDI note is held, then releases it. |

Try SAW with a little sub for a bass, PWM for a moving lead, or RING with the track filter opened for a brighter, more metallic tone. PUNCH and the amp envelope work as they do on TONE.

### 33 Shadow Pulsar synth

Shadow is a pulsar and granular noise synth inspired by Opal Dust by Fors. It layers up to three windowed grain streams; spread enables the additional detuned streams. Select Shadow in MACHINES, then shape it with the four main knobs:

| Control | What it does |
| --- | --- |
| COLOR | Grain sets the grain pitch ratio. |
| SHAPE | Density sets how often a new grain starts. |
| SWEEP | Spread adds two detuned grain streams around the center stream. |
| CONTOUR | Chaos varies each grain's pitch. |
| PUNCH | Adds distortion and a ratcheting attack. |

PITCH and FINE tune the sound, DECAY controls its native decay, and GATE works as on the other added synths.

### 34 ELDER Wavetable synth

ELDER is an original synth inspired by Junior by Fors. Select ELDER in MACHINES and start with Wave, Warp, Noise and Motion at 0 and Decay at 50.

| Control | What it does |
| --- | --- |
| COLOR | Wave selects and morphs the oscillator wave bank. |
| SHAPE | Warp changes the wave width, fold, wrap or scan. |
| SWEEP | Noise balances the oscillator against its noise source. |
| CONTOUR | Motion selects static, vibrato, PWM, wave sequence, arpeggio, percussion or glitch modulation. |
| PUNCH | Adds a detuned second oscillator. |

PITCH, DECAY, Gate and Fine remain available.

### 35 Elixir LXR drum voices

Elixir brings eight fixed-point percussion engines derived from LXR drum voices into the Model:Cycles controls. Set
SHAPE (Engine) to choose the voice: 0 KICK, 1 TOM, 2 PERC, 3 SNARE, 4 CLAP, 5 CL HAT, 6 OP HAT, or 7 CYMBAL.
The SHAPE value view displays the selected engine name.
COLOR, SWEEP and CONTOUR change meaning with the selected engine:

| Engine | COLOR | SWEEP | CONTOUR |
| --- | --- | --- | --- |
| KICK / TOM / PERC | Pitch Amount | Pitch Decay | FM Drive |
| SNARE | Noise Mix | Noise Tone | Snap |
| CLAP | Spread | Tone | Claps |
| CL HAT / OP HAT / CYMBAL | Tune | Noise | Brightness |

PITCH and FINE tune the voice. DECAY sets the Model:Cycles amplitude release after the engine's own drum envelope;
GATE and PUNCH keep their usual track behavior. The four main controls support the usual parameter locks and LFO
destinations. Start with KICK selected and the other controls near 64.

Source: modified fixed-point LXR drum-voice port, GPL-3.0-only; not Erica Synths firmware. See the [license and origin
notice](../../../src/builder/tools/machines/lxr/NOTICE.md).

### 36 ATMOS Pad

A dark pad: a 4-note chord of detuned saw pairs under a dark low-pass that drifts slowly at random, with its own diffuse plate tail, nothing above about 7 kHz. Own envelope: DECAY is the release (127 = holds). GATE on = a drone with no trigs while the sequencer plays (STOP releases it, PLAY starts it again).

| Control | Parameter | Default | What it does |
| --- | --- | --- | --- |
| PITCH | Pitch |  | Root of the chord: PITCH 64 + C4 = C3. |
| COLOR | Color | 72 | Low-pass 110 Hz to 6.6 kHz: very dark at 72, 18 dB/oct when dark, opening to 12 dB/oct. |
| SHAPE | Chord | 3 | OCT 5TH MIN MI7 MI9 M11 SU2 SU4 MAJ MA7 DRK CLU, shown by name (default MI7). CLU: a low root under a b7/octave/b9 cluster. |
| SWEEP | Drift | 64 | Slow random swings (10 to 16 s each) of the cutoff (up to ±1.5 octaves) and the level (to −3 dB); 0 = still. |
| CONTOUR | Space | 70 | Plate tail: 0 = dry, up = longer (about 1 to 12 s) and wetter (to 60 %). |
| DECAY | Release | 90 | Release after the note, 10 ms to 30 s (about 3 s at 90); 127 = holds forever. |
| LAYER + PITCH | Swell `SWEL` | 0 | Fade-in: 0 = 20 ms, about 1.5 s at 50, 10 s at 127. |
| LAYER + DECAY | Air `AIR` | 0 | Breathy noise under the same filter; 0 = none. |
| LAYER + COLOR | Wobble `WOBL` | 0 | Tape-like pitch wobble, 0.2 to 4 Hz, up to ±30 cents; 0 = none. |
| LAYER + SHAPE | Width `WIDE` | 0 | Detune of each saw pair, 6 to 40 cents. The track is mono, so width becomes beating. |

Recipes: dark pad: defaults, play a minor chord root around A2–D3. LF drone: GATE on, CLU, COLOR 55, Width 70, Swell 50. Slow filter swell: SWEEP 110–127 and wait 20 s.

With COLOR, Air and SWEEP all at 127 it is bright and hissy by design (white noise through an open filter).

Source: original code (MIT); plate after Jon Dattorro's published figure · CPU 10.2 / 16.5 % of a block (defaults / charge)

### 37 Mallet (`METL2`)

Modal metal: a mallet or noise exciter into 8 damped resonators whose ratios morph across six materials. Its own envelopes: DECAY = damping, the lowest mode ringing 50 ms to 10 s.

| Control | Parameter | Default | What it does |
| --- | --- | --- | --- |
| COLOR | Struct | 70 | String → pipe → sheet → plate → bell → bar, continuous. |
| SHAPE | Bright | 80 | Exciter low-pass 520 Hz to 13 kHz and level of the upper modes. |
| SWEEP | Position | 20 | Struck at 2 % (all modes) to 50 % (odd modes only). |
| CONTOUR | Exciter | 10 | Hard mallet to a 40 ms noise burst. |
| LAYER + PITCH | Dent `DENT` | 0 | Each mode detuned by its own fixed amount, up to ±1 semitone. |
| LAYER + DECAY | Scrape `SCRP` | 0 | Noise keeps exciting the modes while the note is held. |
| LAYER + COLOR | Hi Damp `HDMP` | 0 | Upper modes die sooner. |
| LAYER + SHAPE | Drive `DRV` | 0 | ×1 to ×8 into the soft clipper. |

Source: After the modal resonators of Rings and Plaits by Émilie Gillet (MIT); written from scratch · CPU 6.5 / 9.0 % of a block (defaults / charge)

### 38 SPEAK Voice

A formant speech synthesizer that turns a sequence of trigs into short spoken phrases. It has an original bank of 128 words and uses no Texas Instruments speech ROM, code, or samples. The voice runs at an 8 kHz formant rate and is interpolated to the Model:Cycles 48 kHz audio rate.

| Control | Parameter | Default | What it does |
| --- | --- | --- | --- |
| PITCH and note | Voice pitch | 64 | Sets the speech pitch. Note changes and PITCH can move it independently of the word and its speed. |
| COLOR | Voice | 64 | Selects one of 16 formant banks, from lower to brighter vocal characters. |
| SHAPE | Word | 0 | Selects a word by its index in the library below. A changed word starts at the next trig. |
| SWEEP | Speed | 64 | Sets phoneme duration. 64 is normal; lower values speak more slowly and higher values more quickly. |
| CONTOUR | Articulation | 64 | Changes transitions between phonemes and the consonant character. This, Voice, and Speed respond while a word is playing. |
| DECAY | Release | 64 | Sets the track amplitude release. Start at 127 to give a complete word time to finish. |
| PUNCH | Accent | off | Doubles the speech level for the note. |

**Build a phrase:** set SHAPE to a word index on each successive trig. For example, lock `HELLO` (31), `I` (0), `AM` (62), `A` (17), `ROBOT` (113), `I` (0), `LOVE` (35), `MUSIC` (106). Hold a trig while setting SHAPE to create a word lock; PITCH and the other machine controls can be locked on the same steps. Leave enough space for each word, or raise Speed.

The full word bank, with the index used by SHAPE:

| Index | Word |
| ---: | --- |
| 0 | I |
| 1 | YOU |
| 2 | WE |
| 3 | THEY |
| 4 | HE |
| 5 | SHE |
| 6 | IT |
| 7 | ME |
| 8 | US |
| 9 | THEM |
| 10 | MY |
| 11 | YOUR |
| 12 | OUR |
| 13 | THIS |
| 14 | THAT |
| 15 | THESE |
| 16 | THOSE |
| 17 | A |
| 18 | AN |
| 19 | THE |
| 20 | AND |
| 21 | OR |
| 22 | BUT |
| 23 | IF |
| 24 | SO |
| 25 | BECAUSE |
| 26 | YES |
| 27 | NO |
| 28 | NOT |
| 29 | PLEASE |
| 30 | THANK |
| 31 | HELLO |
| 32 | GOODBYE |
| 33 | GOOD |
| 34 | BAD |
| 35 | LOVE |
| 36 | LIKE |
| 37 | WANT |
| 38 | NEED |
| 39 | KNOW |
| 40 | THINK |
| 41 | FEEL |
| 42 | SEE |
| 43 | HEAR |
| 44 | SAY |
| 35 | SPEAK |
| 46 | TELL |
| 47 | ASK |
| 48 | DO |
| 49 | MAKE |
| 50 | PLAY |
| 51 | STOP |
| 52 | START |
| 53 | GO |
| 54 | COME |
| 55 | STAY |
| 56 | MOVE |
| 57 | TURN |
| 58 | TAKE |
| 59 | GIVE |
| 60 | GET |
| 61 | BE |
| 62 | AM |
| 63 | ARE |
| 64 | IS |
| 65 | WAS |
| 66 | WERE |
| 67 | WILL |
| 68 | CAN |
| 69 | COULD |
| 70 | HAVE |
| 71 | HAS |
| 72 | HAD |
| 73 | BEEN |
| 74 | IN |
| 75 | ON |
| 76 | AT |
| 77 | TO |
| 78 | FOR |
| 79 | FROM |
| 80 | WITH |
| 81 | WITHOUT |
| 82 | OF |
| 83 | UP |
| 84 | DOWN |
| 85 | HERE |
| 86 | THERE |
| 87 | NOW |
| 88 | THEN |
| 89 | AGAIN |
| 90 | ALWAYS |
| 91 | NEVER |
| 92 | ALL |
| 93 | SOME |
| 94 | MORE |
| 95 | LESS |
| 96 | ONE |
| 97 | TWO |
| 98 | THREE |
| 99 | FOUR |
| 100 | FIVE |
| 101 | SIX |
| 102 | SEVEN |
| 103 | EIGHT |
| 104 | NINE |
| 105 | ZERO |
| 106 | MUSIC |
| 107 | SOUND |
| 108 | BEAT |
| 109 | RHYTHM |
| 110 | BASS |
| 111 | DRUM |
| 112 | MACHINE |
| 113 | ROBOT |
| 114 | HUMAN |
| 115 | TIME |
| 116 | NIGHT |
| 117 | DAY |
| 118 | WORLD |
| 119 | FRIEND |
| 120 | HAPPY |
| 121 | SAD |
| 122 | NEW |
| 123 | OLD |
| 124 | SOFT |
| 125 | LOUD |
| 126 | DREAM |
| 127 | FUTURE |

Source: Speak machine port from SuperModel (MIT); original word pronunciations and formant synthesis.

### 39 SOLID Physical model

SOLID is a struck resonant body with eight overtones. SHAPE moves continuously from string through drum skin, marimba bar, metal bar and bell to glass, blending neighboring bodies in between. CONTOUR chooses the exciter: a mallet, a short noise burst under a hard mallet, or sustained noise. COLOR changes brightness and SWEEP moves the pickup point on the body.

| Control | Screen label | Range and behavior |
| --- | --- | --- |
| COLOR | Solid Bright (`BRIT`) | 64 plays the body as-is (default). Lower values darken it as high overtones fade sooner; higher values make it brighter. |
| SHAPE | Solid Body (`BODY`) | Body positions: 0 string, 25 drum skin, 51 marimba bar (default), 76 metal bar, 102 bell, 127 glass. Intermediate values blend between bodies. |
| SWEEP | Solid Pickup (`PICK`) | Moves the pickup from the middle at 0, where some overtones cancel, toward the edge at higher values for a thinner tone. |
| CONTOUR | Solid Exciter (`EXCT`) | 0–63 is a mallet from soft to hard; 64–95 is a hard mallet with a 3–150 ms noise burst; 96–127 changes the burst into sustained noise. With GATE on, sustained noise lasts with the note; with GATE off, it lasts for about a third of the body's ring. |
| DECAY | Amp Decay (`DEC`) | Sets the body's ring time from about 20 ms to 8 s. |

PITCH, the trig note and FINE set the pitch. Velocity sets level and, with the mallet exciter, hardness. GATE damps the body when the note ends; with GATE off it rings after the note, with no separate envelope after the body. A retrig strikes the existing resonance again: on the same note, the old ring drops by about 6 dB; a different note or SHAPE first damps it by about 12 dB to keep the notes from overlapping at full level.

Source: SOLID, model27 (MIT) · Plaits is not used by this machine.

### 40 SAMPLER Sample

Plays a sample you sent with Elektron Transfer (see Sampling). One sample per track, up to about 71 s. PITCH transposes (64 = as recorded) and so does the trig note (C4 = as recorded), −48 to +36 semitones. DECAY, GATE and PUNCH: the OS amp envelope, as on TONE. Start, End and Loop Start follow the knobs while a note plays, as on the Model:Samples: turn them and you hear it at once (a jump in the playback can click).

| Control | Parameter | Default | What it does |
| --- | --- | --- | --- |
| COLOR | Start | 0 | Start point. Hold a trig and turn it to p-lock Start while you watch the waveform (Sampling). FUNC + turn: fine steps and a zoom on the waveform. |
| SHAPE | End | 127 | Where the sample stops playing (127 = its end), always at least a little after Start. FUNC + turn: fine steps and a zoom. In SLD and SLR modes: the loop length instead, very short at the bottom of the knob (fine control for short loops) up to the whole sample. |
| SWEEP | Mode | 0 | FWD (forward), REV (reverse), LOP (loop), PNG (ping-pong), SLD (slide: a loop of fixed length that moves with Start; turn COLOR to scan it through the sample), SLR (slide reverse: the same sliding loop played backwards). |
| CONTOUR | Lofi | 0 | Sample rate divided by up to 16, down to 2 bits. |
| LAYER + PITCH | Fine `FINE` | 0 | Fine tune, 0 to +1 semitone. |
| LAYER + DECAY | Attack `ATK` | 0 | Fade-in at the start of each note. |
| LAYER + COLOR | Loop Start `LPST` | 0 | Loop start for LOP, PNG, SLD and SLR (0 = at Start). In SLR the backward loop gets shorter from its top. |
| LAYER + SHAPE | Drive `DRV` | 0 | Gain up to ×8 into a soft clip. |

Source: original sampler; sample transfer after Model-TG (MIT) · CPU 2.6 / 4.5 % of a block (defaults / charge)

### 41 GRANULAR Sample

Granular playback of the track's sample: up to 8 grains under a Hann-shaped window. DECAY, GATE and PUNCH: the OS amp envelope (the windows shape the grains, the envelope shapes the note).

| Control | Parameter | Default | What it does |
| --- | --- | --- | --- |
| COLOR | Position | 0 | Where in the sample the grains are read. Follows the knob while a note plays; with Scan, it offsets the moving position. |
| SHAPE | Size | 64 | Grain size, 5 to 500 ms. |
| SWEEP | Density | 64 | From one grain every four lengths up to four overlapping. |
| CONTOUR | Spray | 0 | Random position offset, up to ±¼ of the sample. |
| LAYER + PITCH | Spread `SPRD` | 0 | Random pitch per grain, up to ±12 semitones. |
| LAYER + DECAY | Window `WIN` | 0 | From a smooth Hann window to hard edges. |
| LAYER + COLOR | Scan `SCAN` | 0 | The position moves forward on its own, up to 2× real time, and wraps. |
| LAYER + SHAPE | Reverse `REV` | 0 | Share of grains played backwards. |

Source: original granular engine · CPU 4.5 / 8.0 % of a block (defaults / charge)

### 42 WAVETABLE Sample

Turns the track's sample into a wavetable: frames of 2,048 samples, one period per frame (a short sample is one frame). The phase restarts on each trig. DECAY, GATE and PUNCH: the OS amp envelope.

| Control | Parameter | Default | What it does |
| --- | --- | --- | --- |
| COLOR | Position | 0 | Frame, crossfading into the next one. |
| SHAPE | Warp | 0 | Hard sync: the frame is read 1 to 4 times per period. |
| SWEEP | Env | 0 | A decaying envelope moves the position on each trig, up to the whole table. |
| CONTOUR | Env Speed | 64 | Speed of that envelope. |
| LAYER + PITCH | Sub `SUB` | 0 | Triangle one octave down. |
| LAYER + DECAY | Detune `DET` | 0 | A second oscillator up to +50 cents. |
| LAYER + COLOR | Crush `CRSH` | 0 | 16 down to 4 bits. |
| LAYER + SHAPE | Drive `DRV` | 0 | ×1 to ×8 into a soft knee. |

Source: original wavetable engine · CPU 3.3 / 6.0 % of a block (defaults / charge)

### 43 EMPTY Utility

Silence, at almost no CPU. A new project (or a cleared kit) puts EMPTY on all six tracks, so you start with the whole CPU budget free; pick the machines you want from there.

| Control | Parameter | Default | What it does |
| --- | --- | --- | --- |
| COLOR–CONTOUR | Unused |  | No knob does anything. |

Its charge is 0, so it is never greyed out.

Source: original code (MIT) · CPU 0.4 / 0 % of a block (defaults / charge)

### 44 MIDI Utility


| Control | Parameter | Default | What it does |
| --- | --- | --- | --- |
| PITCH | Transpose | 0 | Moves the note sent, one semitone per step. |
| DECAY | Gate | 0 | 0: the note lasts the trig's length (LEN). 1–127: DECAY / 8 steps (8 = one step, 127 ≈ 16 steps). |
| COLOR | CC A | 64 | Sent as CC 74 (filter cutoff on most synths), or the number set on the layer. |
| SHAPE | CC B | 64 | Sent as CC 71 (resonance on most synths). |
| SWEEP | CC C | 64 | Sent as CC 1 (mod wheel). |
| CONTOUR | CC D | 64 | Sent as CC 10 (pan). |
| LAYER + PITCH | CC A Number `CCA#` | 74 | The CC number COLOR sends. 0 shows the default (74), 1–119 any CC, 120–127 OFF (not sent). |
| LAYER + DECAY | CC B Number `CCB#` | 71 | The same for SHAPE. |
| LAYER + COLOR | CC C Number `CCC#` | 1 | The same for SWEEP. |
| LAYER + SHAPE | CC D Number `CCD#` | 10 | The same for CONTOUR. |

A CC is sent when its value changes: when you turn the knob (with the sequencer stopped too), and just before a note whose trig p-locks it, so the other instrument has it in time. Picking the machine or loading a project sends nothing until a knob moves. PUNCH, GATE, the filter, the insert FX, the sends and the level do nothing here (no sound). Tracks that do not play MIDI send their notes as on the stock OS. The DAW knows these CCs are meant for the other instrument and does not take them as the track's filter or pan.

Source: original code (MIT) · CPU 0.4 / 0 % of a block (defaults / charge)


# Sampling

SAMPLER, GRANULAR and WAVETABLE play your own samples. You send them with Elektron Transfer and pick them
in the sound browser.

## The Transfer setting

**SETTINGS › Device › Transfer** has two values. The Device page now reads USB, LCD, LED, Contrast, **Transfer**, CPU.

| Value | What the computer sees | Use it for |
| --- | --- | --- |
| **CYC** | A Model:Cycles, exactly as stock. | Normal use, backups, OS updates. |
| **SMP** | A Model:Samples (product, name and command list of a Model:Samples). | Sending samples with Elektron Transfer. Samples are sent mono, as to a Model:Samples. |

Turn LEVEL/DATA on the row to switch. The setting returns to **CYC** at every power-on.

> **Never update the OS while Transfer is on SMP.** Switch back to CYC (or restart the Cycles) before any firmware update.

## Sending and loading a sample

> **Choosing SAMPLER, GRANULAR or WAVETABLE in the MACHINES list does not load a sample.** The track stays silent until you pick a sample file with `FUNC` + `MACHINES` (step 4). The screen tells you: *NO SAMPLE · FUNC+MACHINES: PICK*.

1. Connect the Cycles over USB and set SETTINGS › Device › Transfer to **SMP**.
2. Open Elektron Transfer. It finds a “Model:Samples”. Drag your WAV files onto it.
3. On the Cycles, select a track and choose **SAMPLER**, **GRANULAR** or **WAVETABLE** in the MACHINES list.
4. Press `FUNC` + `MACHINES` to open the sound browser. Your sample files are listed there next to the sounds. Find the sample and load it the way you load a sound. A window says *Sample on track N*, and the waveform appears on the screen.
5. The sound is now named **SMP** followed by eight characters (the sample's fingerprint). Save the sound or the project: the name is how the Cycles finds the sample again.

### Hearing a sample before you load it

On a SAMPLER, GRANULAR or WAVETABLE track, open the browser (`FUNC` + `MACHINES`) and move the cursor onto a sample file. Nothing plays by itself. Press the track's pad (or its keys in keyboard mode): you hear the file under the cursor, through the track's own sound (filter, envelope, effects), for that note only. Move to another file and press again to compare.

- **The track does not change.** Its sample, sound and name stay as they were; close the browser and the next note plays the track's own sample again. To keep the file, load it as usual (step 4).
- **The first press on a file can take a moment**: the Cycles reads it, like a load. The next presses on the same file are instant. If a track is loading its own sample at that moment, the note stays silent; press again.
- One file is heard at a time, up to 6.5 MB like a track's sample. The sequencer keeps playing the other tracks while you listen.
- On the other machines the browser works as before (the pad plays the preset under the cursor).

### A different sample on one step (sample locks)

Each step of a SAMPLER, GRANULAR or WAVETABLE track can play its own sample, like a sound lock on the stock Cycles. Hold the trig, press `FUNC` + `MACHINES`, and open a sample file the way you load one (keep holding the trig). That step now plays the new sample; the other steps keep the track's sample. The step's trig turns into a locked trig.

- **P-locks still work.** Lock Start, End, Pitch, Mode and the rest on that step: they apply to the locked sample.
- **Locked steps follow the track.** A locked step plays the track's sound as it is now, with only the sample changed: turn LEVEL, PITCH, the filter or any other track knob and locked steps follow. P-locks on the step still win over the track's settings. If the track is changed to a machine without samples, its locked steps play the sound saved with the lock.
- **Memory.** Locked samples share about 23 MB (about 4 minutes of mono sound) on top of the six tracks' own samples. A sample already loaded on a track is not stored twice. When the memory is full, samples the playing pattern no longer uses are dropped first; if every one is still in use, the window says *Lock memory full* and nothing is locked. Use shorter samples, or remove locks you no longer need.
- **After loading a project or changing pattern** the Cycles reads the locked samples in the background. Until a sample is read, its step plays the track's sample (usually only the first time round).
- To undo a lock, hold the trig and open the track's own sample again, or remove the trig and enter it again.
- Other messages: *Sample not found* (the file is not on the Cycles any more), *Not a sample* / *Read error* (send the WAV again), *Loading, try again* (a track was busy loading; try again in a moment). On other machines, holding a trig and opening a preset works as before.

### What the screen says

| Screen | What it means | What to do |
| --- | --- | --- |
| **NO SAMPLE** FUNC+MACHINES: PICK | No sample was chosen on this track yet. | Step 4. |
| **LOADING** | The track is reading its sample (after a project load, a pattern change or a power-on). It takes a moment for a long sample. | Wait. |
| **NOT FOUND** FUNC+MACHINES: PICK | The sound names a sample that is no longer on the Cycles (deleted or replaced in Transfer). | Send it again, or pick another one. |
| **NOT A SAMPLE** / **READ ERROR** | The file could not be read as a sample. | Send the WAV again, or pick another one. |
| Waveform | The sample is loaded. On SAMPLER the bars show Start and End, and the playhead moves while a note plays. | Play. |

### Seeing a p-locked Start or End

On a SAMPLER track, hold a trig and turn **COLOR** (Start) or **SHAPE** (End): the waveform stays on the screen and the bars move to that trig's values, instead of the usual number popup. The bottom line starts with **LK** and reads, for example, *LK ST40 END100 FWD*. Hold another trig to see its locks; a trig without locks shows the knob values.

Holding a trig opens the trig menu (NOTE, VEL, LEN) over the left half of the screen. As soon as you turn COLOR or SHAPE, the menu steps aside and the whole waveform shows. Press or turn `LEVEL/DATA` to bring the menu back and edit the note, velocity or length; letting go of the trig or holding another one also brings it back. With trig preview (hold the trig + PAGE, sequencer stopped), you can set where each step of a break starts by eye and by ear.

### Fine Start and End, and the zoom

Start and End move in 128 steps across the whole sample: on a long sample one step can be longer than a drum hit. Hold `FUNC` and turn **COLOR** (Start) or **SHAPE** (End) to move it in 1/64 of a step instead. While you keep FUNC held, the screen zooms in around that bar (about two steps of the knob, at least 50 ms of sound), so you can put Start right on a transient. The bottom line reads, for example, *ZOOM ST40.50 FWD*, and the top right corner shows where the bar sits in the sample, in seconds (*@0.316s*). Let go of FUNC to see the whole sample again. It works with a trig held too, to p-lock a fine Start or End (*LK ST40.25 END127 FWD*).


- **Recall:** when a project opens, the Cycles starts, the pattern changes, or you pick one of these machines on a track, the track reloads its sample from the name, one file at a time. The track is silent while its sample loads.
- **One sample per track**, 48 kHz 16-bit, up to about 71 seconds mono (6.5 MB) each. A stereo file is mixed to mono as it loads (left + right), so it plays at its own speed and pitch, up to about 35 seconds. Two tracks using the same file share it without reading it again.
- On any other machine the browser behaves as stock (“Error loading preset” if you pick a sample).
- The three machines read the same sample slot: switch a track from SAMPLER to GRANULAR or WAVETABLE and it keeps its sample.

> **Ideas.** SAMPLER in LOP with Lofi for a gritty loop; GRANULAR with Scan at 30 and Spray up for a moving pad; a
single-cycle or vocal sample in WAVETABLE with Env and Warp for evolving bass.

# Settings

SETTINGS gains a ninth row, **Mods** (puzzle-piece icon), after Device. Its page (Mod / Setup) has USB Out, the sidechain, Trk Trg, Mch Clk, Knb Lyr and CPU Lim; the names are short so that each one fits the screen. The Device page gains
Transfer (Chapter 7) and CPU.

## USB Out: 2CH or 6CH

**SETTINGS › Mods › USB Out**. Press `LEVEL/DATA` to switch:

| Mode | USB audio to the computer |
| --- | --- |
| **2CH** (default) | The stereo main mix, exactly as stock. The stock USB driver runs untouched. |
| **6CH** | Each track on its own USB channel: mono, before pan, without delay and reverb. |

- When you switch, the computer sees the Cycles disconnect and come back about a second later with 2 or 6 inputs. Audio over USB stops during the switch.
- The setting is remembered: power off in 6CH and the Cycles starts in 6CH.
- It can also be switched from the computer: NRPN 1:47 on the FX channel (0 = 2CH, 1 = 6CH), which is what the DAW's 2CH / 6CH buttons send. Any other value is ignored.
- **Overload recovery:** if the CPU goes past 100 %, the 6-channel stream would stay garbled. This firmware skips ahead and recovers; an overload makes one small click, as on the main outputs.
- USB MODE (SETTINGS › Device › USB) must be Audio + MIDI for USB audio.

## Sidechain

One track (the source) ducks the volume of the others every time it triggers, then lets them come back: the
classic kick-pumps-the-bass effect, inside the Cycles. The settings are rows of **SETTINGS › Mods**, after USB Out.
They are **saved with the project**: saving a project stores them, and loading it brings them back. A project
saved on the stock OS opens with SC Src on OFF.

| Row | Values | Default | What it does |
| --- | --- | --- | --- |
| **SC Src** | OFF, T1–T6 | OFF | The track whose trigs duck the others. OFF: no sidechain, the sound is untouched. |
| **SC Amt** | 0–100 %, steps of 5 | 80 | How far the volume drops at the bottom (100 = silence). |
| **SC Atk** | 0, 1, 2, 5, 10, 20, 50 ms | 1 | How fast it drops after the trig. |
| **SC Hold** | 0, 10, 20, 40, 80, 160 ms | 20 | How long it stays down. |
| **SC Rel** | 10–800 ms | 150 | How long it takes to come back (the pump). |
| **Duck T1–T6** | ON / OFF (SRC for the source) | ON | Which tracks are ducked. The source never is. |

- On SC Src, Depth, Atk, Hold and Rel: press `LEVEL/DATA` to edit (the value is framed), turn
`LEVEL/DATA` to change it, press again to keep it. On Duck T1–T6 a press switches ON / OFF.
- The ducking happens after the per-track filter and before level, pan and the sends, so what a track sends to the
delay and reverb ducks too.
- A new trig during the release ducks again from where the level is: no click.
- A muted source track does not trigger anything. For pumping without hearing the trigger, use a source track with its
level at 0: it still triggers.
sets them. A change by MIDI shows in the menu at once and is saved half a second after the last one.
- Cost: about 0.1 % of the CPU with SC Src on OFF; about 2.3 % at most with five tracks ducked.

## Trk Trg

**SETTINGS › Mods › Trk Trg**. Press `LEVEL/DATA` to switch:

| Value | Track buttons T1–T6 | TRK + track button |
| --- | --- | --- |
| **ON** (default) | Select the track and play it (stock). | Select without playing (stock). |
| **OFF** | Select the track only: no sound, no MIDI note, nothing recorded in live recording. | Select and play (and record in live recording). |

The setting is saved at once and kept at power-off, next to USB Out.

## Mch Clk and Knb Lyr

Two rows of **SETTINGS › Mods**, after Trk Trg. Press `LEVEL/DATA` to switch each one. Both
are saved at once and kept at power-off.

| Row | Value | What it does |
| --- | --- | --- |
| **Mch Clk** | **ON** (default) | On the MACHINES list, turning LEVEL/DATA moves the cursor; pressing it loads the machine (Chapter 3). |
| **OFF** | Turning loads the machine at once, as stock. |  |
| **Knb Lyr** | **PUNCH** (default) | Double-tap PUNCH for the knob layer (LED blinks); hold PUNCH ½ s for punch. |
| **MACH** | The knobs give the layer while the MACHINES list is open; PUNCH works as stock. |  |

In both Knb Lyr modes, holding MACHINES and turning a knob still works.

## CPU Lim

**SETTINGS › Mods › CPU Lim**, the last row, after Knb Lyr: the limit for greying out machines on the MACHINES list
(Chapter 3). **80 %** (default), 85, 90, 95, OFF, 60, 65, 70, 75; LEVEL/DATA goes round. The limit is the
**total** load, as on the CPU page: the rest of the OS (about 31 %), USB audio to the computer (8 %) and the six
tracks. The peak runs about 15 points above the average on the device, so 70 % keeps the peaks near 85 %; at 80 % and up,
expect peaks near 100 % when three or four tracks hit on the same step. OFF never greys anything out.

A new project starts with EMPTY on all six tracks, so the whole budget is free. A project made before you flashed this
firmware keeps the six stock machines, which already count about 74 % with the rest of the OS: at 80 % you can still
swap one of them for a heavier machine; choose EMPTY on the tracks you don't use, or a higher limit, to free more.
(Before 1.4.1 the default was 70 %, which greyed out every heavier machine in such a project.)

The budget only greys out choices on the list; it never stops a sound. A machine allowed while the delay and reverb
rest stays loaded if you then raise a send: the load can then pass the limit by up to 8 %.

## Delay and reverb rest (automatic)

The stock OS computes the send delay and reverb on every block, even with nothing sent to them: about 10 % of the
CPU. This firmware stops them by itself and starts them again when they are needed. There is nothing to set.

- They stop after about 11 seconds in which no track sends them anything (every DELAY and REVERB send at 0, or the
sending tracks silent) and their own tails have died away.
- They start again on the very block where a playing track sends them sound: no click and no delay. The delay picks up
where it stopped, so a few old repeats may come back with the first new ones.
- While they rest, the CPU page reads about 8–10 points lower and the MACHINES budget gives 8 % back.
- Volume + Dist is also skipped for two neighbouring tracks (1–2, 3–4 or 5–6) that are both silent or on EMPTY:
about 1.7 % less per silent pair. Tracks that play sound exactly as before.

Measured on the device with a busy six-track kit: sends at 0, CPU 80 % and peak 91 %, against 89 % and
103 % with them running. With the sends up nothing changes.

## CPU monitor

**SETTINGS › Device › CPU** opens a full-screen page with two bars: **CPU**, the share of the processor the audio
takes (a running average), and **PEAK**, the worst block since the page opened. It updates twice a second; leave it as you leave any settings page.

**Each track's share:** turn `LEVEL/DATA` right for the tracks page: **T1**–**T6**
(the machine on each track, T1–T3 on the left and T4–T6 on the right), **TRACKS** (their sum), **OTHER** (the
track filters and insert FX, mixer, delay, reverb and outputs) and **TOTAL** (the CPU figure), in tenths of a
percent. Turn left to go back to CPU and PEAK. The page opens on CPU and PEAK each time.

Use it when you stack heavy machines: several 909 or 808 tracks with many parts ringing,
MACRO on a heavy model, ATMOS with Space, or RES on every track can approach the limit. Past 100 % the OS drops voices and you hear clicks. See the CPU budget in the appendix.

# MIDI implementation

Every parameter of every machine is reachable by MIDI. Tracks 1–6 use their track channels; the FX
channel carries the send effects and the USB switch. Enable Receive CC/NRPN in SETTINGS › MIDI CONFIG › SYNC.

The stock Model:Cycles OS ignores every NRPN it receives. This firmware takes them in, so every NRPN below works from a DAW or a DAW. NRPN values go on CC 6 (data MSB), 0–127.

## Added by this firmware

| Parameter | CC | NRPN | Channel |
| --- | --- | --- | --- |
| Extra 1 / 2 / 3 / 4 (layer + PITCH / DECAY / COLOR / SHAPE) | 20 / 21 / 22 / 23 | 1:40 – 1:43 | Track |
| Filter Cutoff | 74 | 1:20 | Track |
| Filter Reso | 71 | 1:21 | Track |
| Filter Env | 24 | 1:44 | Track |
| Filter Env Decay | 25 | 1:45 | Track |
| Filter Type (0 OFF, 1 LP, 2 HP, 3 BP, 4 LP24, 5 HP24) | 26 | 1:46 | Track |
| Insert FX Type (0 OFF, 1 DRV, 2 CRS, 3 FLD, 4 RNG, 5 RES, 6 RAT) | 27 | 1:48 | Track |
| Insert FX Amount | 28 | 1:49 | Track |
| Attack | 29 | 1:22 | Track |
| LFO 2 Speed / Multiplier (0–23) / Wave (0–6, Turing 7–14) / Destination (as CC 105) / Depth | 111 – 115 | — | Track |
| USB Out (0 = 2CH, 1 = 6CH) | — | 1:47 | FX |
| Arp / Oct / Chd / Gat / Lat, value on CC 6 only = track × 16 + value (Gat 0 = 1/8 … 7 = 8/8); sent back when they change; 1:79 = send all | — | 1:74 – 1:78 | FX |
| SC Src (0 OFF, 1–6 = T1–T6) | — | 1:50 | FX |
| Duck T1–T6 (0–63, one bit per track, T1 = 1, T2 = 2, T3 = 4 …) | — | 1:51 | FX |
| SC Amt (0–100 %, steps of 5) | — | 1:52 | FX |
| SC Atk (0–6: 0, 1, 2, 5, 10, 20, 50 ms) | — | 1:53 | FX |
| SC Hold (0–5: 0, 10, 20, 40, 80, 160 ms) | — | 1:54 | FX |
| SC Rel (0–13: 10, 20, 30, 50, 75, 100, 150, 200, 250, 300, 400, 500, 600, 800 ms) | — | 1:55 | FX |
| LFO Pol (0–63, one bit per track in UNI, T1 = 1, T2 = 2 …) | — | 1:56 | FX |
| GET: any value asks the machine to send the loaded sound back (every track's CCs and NRPNs, the sidechain and Pol), ending with 1:58 = 0 | — | 1:57 | FX |
| Sample choice for SAMPLER / GRANULAR / WAVETABLE tracks (1:59–1:61 the sample's fingerprint and track, 1:62 asks for every track's sample) | — | 1:59 – 1:62 | FX |
| Master EQ LOW / MID / HIGH (0–127, 64 = 0 dB, 0 = kill) | — | 1:63 – 1:65 | FX |
| Project list: any value asks for the list of projects | — | 1:66 (in) | FX |
| Project list answer: slot 0–95 of a project, then its name one character at a time | — | 1:67, 1:68 (out) | FX |
| Current project slot + 1 (0 = not saved); ends the list, and is sent again when the project changes | — | 1:69 (out) | FX |
| Load project in slot 0–95, with the Cycles' own questions | — | 1:70 (in) | FX |
| Current project has unsaved changes (0 / 1), sent before each 1:69 and when it changes | — | 1:71 (out) | FX |
| Load project in slot 0–95 without saving the current one | — | 1:72 (in) | FX |
| Save the current project in its slot, then load slot 0–95 | — | 1:73 (in) | FX |

## Standard Model:Cycles CCs (unchanged)

| Parameter | CC | Parameter | CC |
| --- | --- | --- | --- |
| Machine (1–43) | 70 | Track Level | 95 |
| Pitch | 65 | Volume + Dist | 7 |
| Decay | 80 | Pan | 10 |
| Color / Shape / Sweep / Contour | 16 / 17 / 18 / 19 | Delay send / Reverb send | 12 / 13 |
| Punch / Gate | 66 / 67 | Mute | 94 |
| Note / Swing / Chance | 3 / 15 / 14 | LFO Speed, Mult, Fade, Dest | 102 – 105 |
| LFO Wave (0–6, Turing 7–14), Start Phase (Mutate), Mode, Depth | 106 – 109 | Delay Time, Feedback (FX) | 85, 86 |
|  |  | Reverb Size, Tone (FX) | 87, 88 |

On the added machines CC 16–19 reach COLOR, SHAPE, SWEEP and CONTOUR just as on the stock ones. A stock
Model:Cycles ignores CC 20–29 and 111–115. The Model:Cycles does not send p-locks and LFO moves as CCs.

# Appendix

## CPU budget

Machine numbers in this appendix follow the full catalog above; rows for machines commented out in the current config are kept for reference.

The figures below are the share of one 32-sample block that one track playing each machine takes, measured on the
emulated OS running this firmware's own code, the OS voice chain included. **Defaults** is the machine at its
defaults; **Charge** is its heaviest block rounded up, the figure the MACHINES list uses to grey machines out. 909 is
charged for two parts ringing at once, 808 for a hat and a cymbal together, MACRO for its heaviest models. Two machines
run clearly heavier on the device than in emulation, so their charge is what the device's CPU page showed: VACF 14 %,
DX 10.5 %, ATMOS 16.5 %.

| # | Machine | Defaults | Charge |
| --- | --- | --- | --- |
| 1 | **KICK** | 7.2 % | 7.5 % |
| 2 | **SNARE** | 6.9 % | 7.5 % |
| 3 | **METAL** | 6.3 % | 7.0 % |
| 4 | **PERC** | 5.9 % | 6.5 % |
| 5 | **TONE** | 5.2 % | 6.0 % |
| 6 | **CHORD** | 8.0 % | 8.5 % |
| 7 | **SDVtg** | ≈ 7 % | 9.0 % |
| 8 | **CPVtg** | ≈ 7 % | 9.5 % |
| 9 | **SYToy** | ≈ 7 % | 7.5 % |
| 10 | **SYBit** | ≈ 7 % | 8.0 % |
| 11 | **SYSwm** | ≈ 7 % | 11.5 % |
| 12 | **RUMBL** | 5.8 % | 9.0 % |
| 13 | **808BD** | 1.8 % | 4.5 % |
| 14 | **909BD** | 4.3 % | 9.0 % |
| 15 | **606** | 6.2 % | 9.5 % |
| 16 | **707** | ≈ 5 % | 14.0 % |
| 17 | **808** | 5.0 % | 16 % |
| 18 | **909** | 8.3 % | 20.5 % |
| 19 | **BIAS** | 2.5 % | 6.0 % |
| 20 | **ACID** | 5.5 % | 9.0 % |
| 21 | **GROWL** | 4.8 % | 7.0 % |
| 22 | **MACRO** | 4.0 % | 15 % |
| 23 | **VACF** | 6.8 % | 14.0 % |
| 24 | **XMOD** | 5.1 % | 7.0 % |
| 25 | **UBSAW** | 4.6 % | 7.5 % |
| 26 | **DX** | 6.5 % | 10.5 % |
| 27 | **CHIPS** | ≈ 1.6 % | 4.5 % |
| 28 | **MAXSAW** | ≈ 2.5 % | 4.5 % |
| 29 | **TERRA** | ≈ 3.3 % | 9.0 % |
| 30 | **VOSIM** | ≈ 2.9 % | 3.0 % |
| 31 | **Vlvt** | not measured | 8.0 % provisional |
| 32 | **Monom** | not measured | 9.5 % provisional |
| 33 | **Shadow** | not measured | 15 % provisional |
| 34 | **ELDER** | not measured | 13 % provisional |
| 35 | **Elixir (LXR)** | not measured | 15 % guard (provisional) |
| 36 | **ATMOS** | 10.2 % | 16.5 % |
| 37 | **Mallet (`METL2`)** | 6.5 % | 9.0 % |
| 38 | **SPEAK** | not measured | 15 % guard (provisional) |
| 39 | **SOLID** | ≈ 3.5 % | 9.0 % |
| 40 | **SAMPLER** | 2.6 % | 4.5 % |
| 41 | **GRANULAR** | 4.5 % | 8.0 % |
| 42 | **WAVETABLE** | 3.3 % | 6.0 % |
| 43 | **EMPTY** | 0.4 % | 0 % |
| 44 | **MIDI** | 0.4 % | 0 % |
| Added on top | Cost per track |
| --- | --- |
| Filter | LP / HP / BP 1.2 %, LP24 / HP24 1.7 % per filtered track; OFF costs nothing |
| Insert FX | CRS 0.2 %, FLD 0.5 %, RNG 0.6 %, DRV 1.0 %, RES 1.8 %, RAT 2.1 %; OFF costs nothing |
| Sidechain | 0.13 % with Src OFF, up to 2.3 % with five tracks ducked |
| Master EQ | 0 when all three bands are at 64; up to 3.9 % when in use |
| LFO polarity, CPU monitor | 0.09 %, 0.03 % |
| Turing Machine LFO (six tracks) | 0.2 %, 0.5 % at worst |
| LFO 2 | 0 while no track uses it; 1.7 % with all six tracks |
| The rest of the OS (sequencer, mixer, send delay and reverb, outputs) | about 31 % on the device; about 8–10 points less while the delay and reverb rest |
| USB audio to the computer (2CH or 6CH alike) | about 8 % while the computer reads it |

- **Budget:** the sound cracks near 100 %. The peak runs about 15 points above the average, most of all when three or four tracks hit on the same step, so keep the total (the CPU page) near **70 %**: that is CPU Lim's default.
- **What brings it down:** sends at 0 on tracks that do not need them (the delay and reverb rest after about 11 s), EMPTY on unused tracks, filters and FX OFF where you do not need them, the master EQ flat.
- **Heaviest:** 909 with several parts ringing (20.5 %), ATMOS (16.5 %), 808 hat + cymbal (16 %), MACRO on its heaviest models (15 %), VACF (14 %), DX (10.5 %). An ATMOS drone costs its full price even between notes.
- **Lightest:** 808BD, SAMPLER, BIAS, WAVETABLE, GRANULAR, and MACRO on simple models.
- **Example** (the total as the MACHINES title shows it): 909BD, 808BD, 909, 808, ACID and SAMPLER = 31 + 63.5 = 94.5 % with every part at its heaviest, so the last machine you pick is greyed out at the default limit; with a lighter 808 track (or EMPTY) it fits.

For SOLID, CHIPS, MAXSAW, TERRA and VOSIM, the displayed estimates are scaled from their MODEL27 emulation instruction counts against the six-TONE reference above; their final CPU charge still needs confirmation on the Model:Cycles.

Elixir uses a provisional 15 % CPU guard (150 tenths of a percent); it has not been measured on the Model:Cycles.

## Troubleshooting

| Symptom | Check |
| --- | --- |
| The patcher says the file is not the official one | Use model-cycles_OS1.13.syx exactly as downloaded from elektron.se (unzipped), never a file that was already modified. |
| The knobs give extras, filter or FX instead of their normal parameter | The knob layer is on (the PUNCH LED blinks): double-tap PUNCH. With Knb Lyr on MACH, close the MACHINES list. |
| PUNCH does nothing | With Knb Lyr on PUNCH, a short press does nothing: hold PUNCH half a second. Or set Knb Lyr to MACH for the stock PUNCH. |
| Turning LEVEL/DATA on the MACHINES list does not change the sound | Mch Clk is ON: press LEVEL/DATA to load. Set Mch Clk OFF for the stock behaviour. |
| Every hit of a drum sounds slightly different | Drift is up on that machine (an extra); set it to 0 for identical hits. |
| An LFO only moves one way | FUNC + LFO › Pol is on UNI for that track; set BI. |
| The sidechain changed when I loaded a project | Normal: it is saved with each project. |
| The computer shows 2 inputs instead of 6 | SETTINGS › Mods › USB Out is on 2CH; switch it (or use the DAW's 6CH button). USB mode must be Audio + MIDI. |
| Elektron Transfer does not see a Model:Samples | Set SETTINGS › Device › Transfer to SMP; it resets to CYC at each power-on. |
| “Sample not found” when a project opens | The sample was deleted from the device or replaced; send it again and reload it on the track. |
| Clicks, dropped notes, the tempo stutters | CPU peaks over 100 %: check SETTINGS › Device › CPU (PEAK). Put the sends at 0 on tracks that do not need delay or reverb, use EMPTY on unused tracks, lighten ATMOS Space or GRANULAR density, and keep CPU Lim at 70–80 %. |
| The CPU page drops by about 10 points after a while | Normal: no sends for about 11 s, so the delay and reverb rest. They start again with the next note you send them. |
| Old delay repeats come back when I raise a DELAY send | Normal: the delay resumes where it stopped while it rested. |
| GATE does nothing on a short press | GATE is a long press (about half a second); a double tap opens the master EQ. |
| The mix has no bass, or no highs | A master EQ band is killed. Double-tap GATE and bring PITCH / DECAY / COLOR back to the centre. |
| A machine is greyed out on the MACHINES list | It would take the total over CPU Lim. Change a heavy machine on another track (or its filter / FX), or set SETTINGS › Mods › CPU Lim higher (or OFF). |
| A new project makes no sound | Normal: new projects load EMPTY on all six tracks. Pick a machine on each track. |
| An ATMOS drone keeps sounding | GATE is on: press STOP to release it, or turn GATE off. |
| Pressing a track button plays the track | Normal with Trk Trg ON. Set SETTINGS › Mods › Trk Trg to OFF to select without playing (TRK + track still plays). |
| The firmware does not start | Reflash through the startup menu (Chapter 1), or flash the official OS 1.13. |

## Credits and licences

Original files in this project are licensed under the Apache License 2.0. Upstream components and machine sources are credited below; their licence texts and attributions remain with their corresponding source files.

| Project or component | Creator | Licence |
| --- | --- | --- |
| Modded Cycles Techno Edition (MCTE) | m_reilly, 18nelli18 and contributors | MIT |
| Modded-Cycles | 18nelli18 and contributors | MIT |
| elektron-model-tweaks | drumkilla | MIT |
| elektron-firmware-tool | Marcel Bierling | MIT |
| eurorack (Braids and Plaits) | Émilie Gillet | MIT |
| stmlib | Émilie Gillet | MIT |
| ms-multi-output | Scott Metoyer | MIT |
| Model-TG | TinyGregAudio | MIT |
| Open303 | Robin Schmidt | MIT |
| T8 / TR-808, T606 and T707 | Modded-Cycles contributors | MIT |
| model909 | DMDaudio | MIT |
| bias | 100demons | MIT |

This work is based on MCTE and Modded-Cycles, both distributed under the MIT License, along with the upstream components listed above. The Syntakt engines are derived from Elektron’s Syntakt OS. Elektron, Model:Cycles, Model:Samples, Syntakt and Elektron Transfer are trademarks of Elektron Music Machines MAV AB. TR-606, TR-707, TR-808, TR-909 and TB-303 are trademarks of Roland Corporation. This firmware is unofficial and is not endorsed or supported by Elektron or Roland.
