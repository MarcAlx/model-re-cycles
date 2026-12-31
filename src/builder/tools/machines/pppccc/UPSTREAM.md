# PPPCCC source snapshot

This directory contains the source subset used to generate the Vlvt and Monom
machine payloads. The upstream files are copied without changing their DSP
implementation.

## Sources

- `src/v2/`: `gialloinfuso/PPPCCC-M-S-Mods` at
  `8eca99089b6763ce904c618db6bcbc9b3a1bf0a4`
- `src/sprites.py`: `18nelli18/Modded-Cycles` at
  `259441967e39b283e458e5027eda27c86a663562`
- `LICENSE`: copied from PPPCCC-M-S-Mods.

The copied v2 files are `cfasm.py`, `cfemac.py`, `common.py`, `g2_core.py`,
`g2_dtab.py`, `g2_sampler.py`, `g2_strings.py`, `g2_mono.py`, and
`mono_tables.py`. Machine icons come from `src/builder/icons/` through the
`icon` values in `src/builder/config/machines.jsonc`; a null value uses the
firmware icon. The former `art/` BMPs are no longer needed.

`gen_solo.py`, `gen_chorus.py`, and `gen_chorusfx.py` are copied because
`common.py` imports them. The generators pass the official Model:Cycles image
into `gen_solo.ORIG_IMAGE`; no PPPCCC build output is needed. The local machine
adapters pass configured icon names and the shared BMP decoder into the v2
generators, and bypass the optional Capstone-only code length check because
Capstone is not installed in the project build image.

When updating this snapshot, compare these files with the recorded upstream
commits, preserve the upstream license, and keep the local adapter changes
documented here.
