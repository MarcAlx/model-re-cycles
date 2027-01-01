# Changelog

> [!TIP]
> on going changes can be found on the branch `next/features`

## v1.0.0a

- First version based on MCTE
- New startup screen
- Enable the five last digital Syntakt machines compatible with Model:Cycles (SD VINTAGE, CP VINTAGE, SY TOY, SY BITS, and SY SWARM)
- Add Monom, Vlvt, monom from [PPPCCC-M-S-Mods](https://github.com/gialloinfuso/PPPCCC-M-S-Mods)
- Add CHIPS, MAXSAW, TERRA, VOSIM and SOLID from [model27](https://github.com/durchgemacht/model27)
- Add SPEAK, Shadow and ELDER from [SuperModel](https://github.com/AveyCole/Supermodel)
- Allow configurability of machines (including: availability, display names, order and charge)
- Introduce clean repo structure and build workflow

## v1.1.0b

- Move `SETTINGS › CONFIG › Device` and `SETTINGS › CONFIG › Transfer` as entries of the `SETTINGS › CONFIG › Mods` menu.
- Fix Monom, Vlvt, monom from [PPPCCC-M-S-Mods](https://github.com/gialloinfuso/PPPCCC-M-S-Mods) intégration
- Avoid hardcoded /src/builder/inputs/11-6ch-usbup.json and include code needed for its generation
- Allow icon configuration for machines via `src/builder/config/machines.jsonc`
- For Speak machine Display word when using Shape knob 
- Add an icon designer app `tools/apps/icon-designer.html`
- Add unique icon to each machines

## v1.2.0b

- Add ELixir machine based on SuperModel Estus (from LXR)
- Adjust machine availability and order by default
- Fix, increase macro default volume
- Rename METL2 to Mallet along with its own icon