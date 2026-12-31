# LXR drum voices (shown as Elixir): license and origin

The LXR-derived source in this directory (`lxr.c`, `machine.c`, `lxr_tables.h`, and `pitch178.h`) is licensed under the
**GNU General Public License version 3 only** ([LICENSE](LICENSE)), with the additional terms from the LXR firmware's
license notice (GPL-3.0 section 7, below).

## Origin

This is a **modified version** of parts of the LXR-02 firmware by Erica Synths, released under GPL-3.0-only
(<https://github.com/erica-synths/lxr-desktop-app>, copyright (C) 2012-2026 Erica Synths). The fixed-point port was
adapted for the Model:Cycles ColdFire processor from the LXR drum voices (`DrumVoice.c`, `Snare.c`, `HiHat.c`,
`CymbalVoice.c`, `Oscillator.c`, `Decay.c`, `SlopeEg2.c`, `snapEg.c`, and `distortion.c`). It uses fixed-point
arithmetic instead of floating point, runs at 48 kHz, includes band-limited tables and newly generated clicks instead
of the LXR's sampled transients, uses a state-variable noise filter in place of its ZDF filter, and exposes eight
engines through the Model:Cycles voice loop. The imported fixed-point port came from Model-TG VA Edition revision
`b49cd51`.

**This is not Erica Synths' firmware**, and it is not made, approved, supported, or endorsed by Erica Synths. "Erica
Synths", "LXR", and "LXR-02" are Erica Synths' names. The Model:Cycles machine is labeled Elixir and is described as
derived from LXR voices.

## Additional license terms (GPL-3.0 section 7)

1. Trademarks (7(e)): no right is granted in the names "Erica Synths", "LXR", "LXR-02", or their logos. They may
   not be used in a way that suggests this work comes from, is approved by, or is affiliated with Erica Synths.
2. Marking (7(c)): modified versions must be marked as different from the original. This port is a modified version
   and is described as such.

## Effect on the project

The project's original files are licensed under Apache-2.0 ([repository LICENSE](../../../../../LICENSE)). A firmware
build that includes this machine also includes GPL-3.0-only LXR-derived code. If you convey a covered combined work,
GPLv3's terms apply to that work. This notice does not relicense or grant permission to redistribute the official
Elektron OS; each build uses the user's own official file. Keep this directory's code and notices separate from the
project's Apache-2.0 source.
