# Six-channel USB patch sources

`multiout_spec.py` carries the Model:Cycles patch table adapted from
`scottmetoyer/ms-multi-output` commit `3edf617`, through the Modded-Cycles
six-channel port. Its MIT license is in `LICENSE-ms-multi-output`.

`relocate_6ch.py` is the local build-time relocation generator adapted from
Modded-Cycles. It consumes the locally generated `10-6ch-multiout.json` and
uses the local `usb_steady.py`, `voice_loop.py`, sprite helpers, and assembly
sources.

`tracks6.S` is copied from the Modded-Cycles six-channel USB source. The local
`feed.S` also includes the project's optional USB recovery variant.
