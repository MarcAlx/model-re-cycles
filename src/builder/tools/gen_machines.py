from stock import OS
import argparse
import importlib.util
import json
import pathlib
import re
import sys
import tempfile
HERE = pathlib.Path(__file__).resolve().parent
CONFIG = HERE.parent / 'config' / 'machines.jsonc'
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE / 'emu'))
sys.path.insert(0, str(HERE / 'machines' / 'md'))
sys.path.insert(0, str(HERE / 'machines' / 'speak'))
import acid_build as gac
import gen_macro as gm
import payload_macro as gms
import machines_common as gmd
import toolchain as gx
import cycles_os as g7
import payload as gs
import machine_icons
import machine_list
import os_dsp
import sram_cache as sc
import syntakt_engines as se
import gen_tables as speak_tables
DEV = gs.DEV
MD_AT = 499712
MD_BSS = 565248
MD_BSS_T8 = 573440
LINK = 'SECTIONS\n{{\n  .text {code:#x} : {{ *(.text.md_render32) *(.text*) . = ALIGN(4); *(.rodata*) *(.data*) }}\n  .bss {bss:#x} (NOLOAD) : {{ *(.bss*) *(COMMON) }}\n  /DISCARD/ : {{ *(.comment) *(.note*) *(.eh_frame*) }}\n}}\n'
T9_SRC = HERE / 'machines' / 't9'
T9_CFLAGS = ['-mcpu=54418', '-O2', '-U_FORTIFY_SOURCE', '-ffreestanding', '-fno-builtin', '-fno-tree-loop-distribute-patterns', '-nostdlib', '-fno-pic', '-fno-common', '-ffunction-sections', '-fdata-sections', '-fomit-frame-pointer', '-Wall', '-Werror', '-Wno-unused-function', '-Wno-unused-const-variable', '-DMC_RELEASE']
T8_SRC = HERE / 'machines' / 't8'
T8_CFLAGS = ['-mcpu=54418', '-O2', '-U_FORTIFY_SOURCE', '-ffreestanding', '-fno-builtin', '-fno-tree-loop-distribute-patterns', '-nostdlib', '-fno-pic', '-fno-common', '-ffunction-sections', '-fdata-sections', '-fomit-frame-pointer', '-Wall', '-Wextra', '-Werror', '-malign-int', '-DMC_RELEASE']
HI_AT = 737280
OWN_HI_AT = 745472
DISPLAY_NAME_SIZE = 12 #13th char appears below scrollbar
X_CFLAGS = ['-mcpu=54418', '-O2', '-malign-int', '-U_FORTIFY_SOURCE', '-ffreestanding', '-fno-builtin', '-fno-tree-loop-distribute-patterns', '-nostdlib', '-fno-pic', '-fno-common', '-ffunction-sections', '-fdata-sections', '-fomit-frame-pointer', '-Wall', '-Wextra', '-Werror']
TURN_AT, TURN_OLD = (1073788970, OS('a22c:6:0dfb7dc97252fa7e'))
SMP_SRC = HERE / 'machines' / 'smp_transfer' / 'smp_transfer.S'
SMP_HOOKS = ((1074285454, OS('8478e:6:af06ea2fd2fd0115'), 'id_hook', 'jmp'), (1074285588, OS('84814:6:47de4ffe4c9cb848'), 'id_hook2', 'jmp'), (1074285538, OS('445e4:4:4300922ab6acfa8d'), 'id_namebuf', 'ptr'), (1074341020, OS('9209c:4:396dedb7fb1c47ef'), 'rpc_type', 'ptr'), (1074351258, OS('9489a:8:b23da00179c0a4e6'), 'rpc_ot', 'jmpnop'), (1073949414, OS('255cc:6:fa30f3b6b2a9ff87'), 'st_cfg', 'jmp'))
SMP_BROWSER = ((1074423198, OS('3ef2e:6:b95eac7c38696a5f'), 'smp_getentry', 'jsr'), (1074423602, OS('a6332:6:a4959d83cbfeb021'), 'smp_parse', 'jsr'), (1074423634, OS('a6352:6:d3266c89aba7b789'), 'smp_msg', 'pea'), (1074419710, OS('65be:6:de33468982d8e3fa'), 'smp_bmark', 'jsr'), (1074422822, OS('a49a4:6:d045d8407e0655dd'), 'smp_pvparse', 'jsr'), (1074272030, OS('8131e:6:7da63aa0d8c410a2'), 'smp_pvnote', 'jmp'), (1074106638, OS('58d0e:8:9538af9750988816'), 'smp_pvev', 'jsrbra'), (1074106548, OS('58cb4:8:4b912cdcb0b5b756'), 'smp_lkev', 'jsrbra12'), (1074423830, OS('622a:6:6786b5b5e316a3db'), 'smp_lkstore', 'jsr'), (1074423848, OS('a6352:6:d3266c89aba7b789'), 'smp_lkmsg', 'pea'))
SMP_SCREEN = ((1073854542, OS('6b9c:6:af9455476dec01f4'), 'sv_epi', 'jmp'), (1073870586, OS('1eb32:6:145cfe5410949ef4'), 'sv_win', 'jsr'), (1073868966, OS('1eb32:6:145cfe5410949ef4'), 'sv_win', 'jsr'), (1073912286, OS('26e0:6:5803a3c6e8372065'), 'nv_ent', 'jmp'))
SMP_SYMS = ['id_mode', 'id_row', 'id_lab', 'id_val', 'id_rot', 'id_press', 'qry_pend', 'st_add_row']
SMP_LIST = (1074867520, OS('112940:34:bcd4e159aad670ea'))

def render_of(m):
    return m.get('render', gmd.RENDER)

def tweak_id(macro, acid, tg, codes=(), t9=False, t8=False, xb=False):
    rest = ''.join((f'-{x}' for x, on in (('macro', macro), ('acid', acid)) if on)) + '-md' + ('-t9' if t9 else '') + ('-t8' if t8 else '') + ('-xb' if xb else '')
    if codes:
        return gs.tweak_id(list(codes), tg=tg) + rest
    return rest[1:] + ('-tg' if tg else '')

def own_ids():
    return {json.loads(p.read_text(encoding='utf-8'))['id'] for p in gm.DEV.glob('24-own-*.json')}
_MD = {}

def compile_md(md_syx, pay, t9=False, t8=False, md_names=()):
    md_names = tuple(md_names)
    key = (md_syx, pay, t9, t8, md_names)
    at, bss = (pay + MD_AT, pay + (MD_BSS_T8 if t8 else MD_BSS))
    with tempfile.TemporaryDirectory() as d:
        tmp = pathlib.Path(d)
        objs = []
        gen = None
        for src in (T9_SRC / 't9.c', T9_SRC / 't9_cycles.c') if t9 else ():
            o = tmp / (src.stem + '.o')
            gx.run([gx.CROSS + 'gcc', *T9_CFLAGS, f'-I{T9_SRC}', '-c', str(src), '-o', str(o)])
            objs.append(o)
        if t8:
            o = tmp / 'tr808.o'
            gx.run([gx.CROSS + 'gcc', *T8_CFLAGS, f'-I{T8_SRC}', '-c', str(T8_SRC / 'tr808.c'), '-o', str(o)])
            objs.append(o)
        ld, elf, out = (tmp / 'link.ld', tmp / 'md.elf', tmp / 'md.bin')
        ld.write_text(LINK.format(code=at, bss=bss))
        mm = tuple(m for m in OWN_T9 + OWN_T8 if m['name'] in md_names)
        perc_keep = PERC_KEEP if t9 else ()
        keep = [x for m in mm for f in (m['update'], render_of(m)) for x in ('-u', f)] + [x for f in perc_keep for x in ('-u', f)]
        entry = render_of(mm[0]) if mm else perc_keep[1]
        gx.run([gx.CROSS + 'ld', '-T', str(ld), '--gc-sections', '--no-warn-rwx-segments', '-e', entry, *keep, '-o', str(elf), *map(str, objs)])
        secs = {}
        for line in gx.run([gx.CROSS + 'objdump', '-h', str(elf)]).splitlines():
            f = line.split()
            if len(f) > 4 and f[0].isdigit():
                secs[f[1]] = (int(f[3], 16), int(f[2], 16))
        if set(secs) - {'.text', '.bss'}:
            raise SystemExit(f'!! sections inattendues : {sorted(secs)}')
        undef = [l for l in gx.run([gx.CROSS + 'nm', '-u', str(elf)]).splitlines() if l.strip()]
        gx.run([gx.CROSS + 'objcopy', '-O', 'binary', '-R', '.bss', str(elf), str(out)])
        blob = out.read_bytes()
        syms = {p[2]: int(p[0], 16) for p in (l.split() for l in gx.run([gx.CROSS + 'nm', str(elf)]).splitlines()) if len(p) == 3}
    if at + len(blob) > bss:
        raise SystemExit(f'!! code et tables des batteries : {len(blob)} o, au-delà de MD_BSS')
    b = secs['.bss']
    _MD[key] = (blob, syms, b[0] + b[1] + 3 & ~3)
    return _MD[key]
_HI = {}

def compile_hi(pay, macro_shape, shape_b, new=(), lists=None, hi_at=HI_AT, xb=True, icon_names=()):
    key = (pay, macro_shape, shape_b, tuple((m['name'] for m in new)), tuple(sorted((lists or {}).items())), hi_at, tuple(icon_names), False)
    at = pay + hi_at
    with tempfile.TemporaryDirectory() as d:
        tmp = pathlib.Path(d)
        objs = []
        xbs = ()
        for src, defs in (*xbs, (HERE / 'machines' / 'names' / 'macro_names.c', (f'MACRO_SHAPE_DESC={macro_shape}',)), *((NW_SRC / m['dir'] / f, m.get('defs', ())) for m in new for f in m['src']), *(((HERE / 'machines' / 'names' / 'list_names.c', tuple((f'{k}={v}' for k, v in lists.items()))),) if lists else ()), *(((SMP_SRC, ()),) if new else ()), *(((tmp / 'machine_icons.c', ()),) if icon_names else ())):
            if src.name == 'machine_icons.c':
                src.write_text(machine_icons.c_source(icon_names), encoding='utf-8')
            o = tmp / (src.stem + '.o')
            gx.run([gx.CROSS + 'gcc', *X_CFLAGS, *(('-fwrapv',) if src.stem == 'speak' else ()), *(f'-D{x}' for x in defs), f'-I{src.parent}', '-c', str(src), '-o', str(o)])
            objs.append(o)
        ld, elf, out = (tmp / 'link.ld', tmp / 'hi.elf', tmp / 'hi.bin')
        ld.write_text('SECTIONS\n{{\n  .text {code:#x} : {{ *(.text*) . = ALIGN(4); *(.rodata*) *(.data*) . = ALIGN(4); *(.far*) }}\n  .bss ALIGN(16) (NOLOAD) : {{ *(.bss*) *(COMMON) }}\n  /DISCARD/ : {{ *(.comment) *(.note*) *(.eh_frame*) }}\n}}\n'.format(code=at))
        keep = [x for f in () + ('macro_state_at', 'macro_state_connect') + tuple((f for m in new if not m.get('direct') for f in (m['update'], m['render']) + tuple(m.get('keep', ())))) + (('ln_state_at', 'ln_state_connect', 'ln_text', 'ln_text_c') if lists else ()) + (tuple((h[2] for h in SMP_HOOKS)) if new else ()) + (('mi_icons',) if icon_names else ()) for x in ('-u', f)]
        gx.run([gx.CROSS + 'ld', '-T', str(ld), '--gc-sections', '--no-warn-rwx-segments', '-e', 'macro_state_at', *keep, '-o', str(elf), *map(str, objs)])
        secs = {}
        for line in gx.run([gx.CROSS + 'objdump', '-h', str(elf)]).splitlines():
            f = line.split()
            if len(f) > 4 and f[0].isdigit():
                secs[f[1]] = (int(f[3], 16), int(f[2], 16))
        if set(secs) - {'.text', '.bss'}:
            raise SystemExit(f'!! sections inattendues : {sorted(secs)}')
        undef = [l for l in gx.run([gx.CROSS + 'nm', '-u', str(elf)]).splitlines() if l.strip()]
        gx.run([gx.CROSS + 'objcopy', '-O', 'binary', '-R', '.bss', str(elf), str(out)])
        blob = out.read_bytes()
        syms = {p[2]: int(p[0], 16) for p in (l.split() for l in gx.run([gx.CROSS + 'nm', str(elf)]).splitlines()) if len(p) == 3}
    b = secs.get('.bss', (at + len(blob), 0))
    if b[0] < at + len(blob):
        raise SystemExit('!! BSS du bloc haut')
    _HI[key] = (blob, syms, b[0] + b[1] + 15 & ~15)
    return _HI[key]
NW_SRC = HERE / 'machines'

def own_xb():
    return ()


def load_local_generator(machine, alias):
    path = HERE / 'machines' / machine / 'generate.py'
    spec = importlib.util.spec_from_file_location(alias, path)
    if spec is None or spec.loader is None:
        raise SystemExit(f'!! générateur PPPCCC introuvable : {path}')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


NW = ({'name': 'UBSAW', 'id': 'ubsaw', 'dir': 'ubersaw', 'src': ('ubersaw.c',), 'image': 4, 'decay': 64, 'update': 'ubersaw_update', 'render': 'ubersaw_render', 'knobs': (('Detune', 'DET', 64), ('Mix', 'MIX', 80), ('Chord', 'CHRD', 0, 0, 12), ('Chord Level', 'CHLV', 0))}, {'name': '606', 'id': '606', 'dir': 't606', 'src': ('t606.c',), 'image': 0, 'decay': 64, 'update': 't606_update', 'render': 't606_render', 'knobs': (('Tone', 'TONE', 64), ('Voice', 'VOIC', 0, 0, 6), ('Sweep', 'SWP', 64), ('Noise', 'NOIS', 64)), 'defs': ('MC_RELEASE',)}, {'name': '909', 'id': '909', 'dir': 't606', 'src': (), 'image': 3, 'decay': 64, 'update': 't909_update', 'render': 't909_render', 'knobs': (('Tone/ Noise', 'TONE', 64), ('Voice', 'VOIC', 0, 0, 9), ('Sweep/ Spread', 'SWP', 64), ('Time/ Burst', 'TIME', 64))}, {'name': 'SMP', 'id': 'smp', 'dir': 'smp', 'src': ('smp.c', 'smp_browser.S', 'smp_view.c'), 'image': 1, 'decay': 64, 'update': 'smp_update', 'render': 'smp_render', 'keep': ('smp_tick', 'smp_nrpn', 'sv_epi', 'sv_win', 'nv_ent', 'sf_state_at', 'sf_state_connect', 'smp_getentry', 'smp_parse', 'smp_bmark', 'smp_pick', 'smp_msg', 'smp_sel_hash', 'smp_slot'), 'knobs': (('Start', 'STRT', 0), ('End', 'END', 127), ('Mode', 'MODE', 0, 0, 5), ('Lofi', 'LOFI', 0))}, {'name': 'GRAN', 'id': 'gran', 'dir': 'smp', 'src': ('gran.c',), 'image': 1, 'decay': 64, 'update': 'gran_update', 'render': 'gran_render', 'knobs': (('Position', 'POS', 0), ('Size', 'SIZE', 64), ('Density', 'DENS', 64), ('Spray', 'SPRY', 0))}, {'name': 'WAVE', 'id': 'wave', 'dir': 'smp', 'src': ('wave.c',), 'image': 1, 'decay': 64, 'update': 'wave_update', 'render': 'wave_render', 'knobs': (('Position', 'POS', 0), ('Warp', 'WARP', 0), ('Env', 'ENV', 0), ('Env Speed', 'ESPD', 64))}, {'name': 'RUMBL', 'id': 'rumbl', 'dir': 'mutable', 'src': ('rumbl.c',), 'image': 0, 'decay': 64, 'update': 'rumbl_update', 'render': 'rumbl_render', 'knobs': (('Tail', 'TAIL', 64), ('Damp', 'DAMP', 40), ('Drive', 'DRV', 40), ('Hold', 'HOLD', 0))}, {'name': 'VACF', 'id': 'vacf', 'dir': 'mutable', 'src': ('vacf.c',), 'image': 4, 'decay': 50, 'update': 'vacf_update', 'render': 'vacf_render', 'knobs': (('Cutoff', 'CUT', 50), ('Reso', 'RES', 40), ('Env Mod', 'ENV', 60), ('Wave', 'WAVE', 0))}, {'name': 'METL2', 'id': 'metl2', 'dir': 'mutable', 'src': ('metal2.c',), 'image': 2, 'decay': 70, 'update': 'metal2_update', 'render': 'metal2_render', 'knobs': (('Struct', 'STRC', 70), ('Bright', 'BRGT', 80), ('Position', 'POS', 20), ('Exciter', 'EXCT', 10))}, {'name': 'SPEAK', 'id': 'speak', 'dir': 'speak', 'src': ('speak.c',), 'image': 4, 'decay': 64, 'update': 'speak_update', 'render': 'speak_render', 'keep': ('speak_state_at', 'speak_state_connect'), 'ui': {1: ('speak_state_at', 'speak_state_connect')}, 'knobs': (('Voice', 'VOIC', 64), ('Word', 'WORD', 0, 0, 127), ('Speed', 'SPD', 64), ('Artic', 'ART', 64)), 'defs': ('SP_TALK=1', 'SP_SMOOTH=1', 'SP_LEVEL=1', 'SP_HOT155=1', 'SP_SPEED_FIX=1')}, {'name': 'XMOD', 'id': 'xmod', 'dir': 'mutable', 'src': ('xmod.c',), 'image': 4, 'decay': 50, 'update': 'xmod_update', 'render': 'xmod_render', 'knobs': (('Timbre', 'TIMB', 40), ('Mod Ratio', 'RATI', 40), ('Mod Wave', 'MWAV', 0), ('Algo', 'ALGO', 50))}, {'name': 'DX', 'id': 'dx', 'dir': 'dx', 'src': ('dx.c',), 'image': 4, 'decay': 100, 'update': 'dx_update', 'render': 'dx_render', 'knobs': (('Patch', 'PTCH', 0, 0, 31), ('Bright', 'BRGT', 64), ('Env Time', 'ETIM', 64), ('Algo', 'ALGO', 0, 0, 32))}, {'name': 'GROWL', 'id': 'growl', 'dir': 'growl', 'src': ('growl.c',), 'image': 4, 'decay': 80, 'update': 'growl_update', 'render': 'growl_render', 'knobs': (('Detune', 'DET', 40), ('Growl Rate', 'RATE', 72), ('Growl Depth', 'DPTH', 64), ('Tone', 'TONE', 60))}, {'name': 'ATMOS', 'id': 'atmos', 'dir': 'atmos', 'src': ('atmos.c',), 'image': 4, 'decay': 90, 'update': 'atmos_update', 'render': 'atmos_render', 'drone': True, 'knobs': (('Color', 'COLR', 72), ('Chord', 'CHRD', 3, 0, 11), ('Drift', 'DRFT', 64), ('Space', 'SPCE', 70))}, {'name': 'EMPTY', 'id': 'empty', 'dir': 'empty', 'src': ('empty.c', 'cpu_grey.c', 'cg_hooks.S', 'master_eq.c', 'eq_hooks.S', 'fx_early.S', 'sram_cache.c', 'fx_idle.c', 'fx_hooks.S', 'turing.c', 'tm_hooks.S', '../arp/arpx.c', '../arp/arpx_hooks.S', 'scl_hooks.S'), 'image': 4, 'decay': 64, 'update': 'empty_update', 'render': 'empty_render', 'keep': ('cg_default', 'cg_tab', 'eq_out', 'eq_psave', 'eq_pload', 'eq_enc', 'eq_draw', 'eq_nrpn', 'eq_tick', 'eq_load', 'eq_enc_th', 'fx_early', 'sc_tick', 'fx_dly', 'fx_rev', 'fx_wb', 'vd_a', 'vd_b', 'fx_load', 'fx_off', 'fx_skip', 'fx_setup', 'fx_cnt', 'vd_skip', 'tm_rnd', 'tm_quant', 'tm_fmt', 'tm_draw', 'tm_init', 'tm_step', 'tm_seed', 'tm_ready', 'arpx_filter_hook', 'arpx_rate_d3', 'arpx_rate_d2', 'arpx_menu_tail', 'arpx_post_on', 'arpx_hdr_hook', 'arp_tick', 'arp_nrpn', 'arp_copy', 'scl_mode'), 'knobs': (('Unused', '----', 0), ('Unused', '----', 0), ('Unused', '----', 0), ('Unused', '----', 0)), 'defs': ('MC_RELEASE',)}, {'name': 'BIAS', 'id': 'bias', 'dir': 'bias', 'src': ('bias.c',), 'image': 3, 'decay': 60, 'update': 'bias_update', 'render': 'bias_render', 'knobs': (('Harm', 'HARM', 40), ('Morph', 'MRPH', 43), ('Spread', 'SPRD', 16), ('Fold', 'FOLD', 24))}, {'name': '707', 'id': '707', 'dir': 't707', 'src': ('t707.c',), 'image': 3, 'decay': 64, 'update': 't707_update', 'render': 't707_render', 'knobs': (('Tone', 'TONE', 64), ('Voice', 'VOIC', 0, 0, 5), ('Snap', 'SNAP', 64), ('Spread', 'SPRD', 64)), 'defs': ('MC_RELEASE',)}, {'name': 'MIDI', 'id': 'midi', 'dir': 'midi', 'src': ('midi.c', 'mo_hooks.S'), 'image': 4, 'decay': 0, 'update': 'midi_update', 'render': 'midi_render', 'keep': ('mo_note', 'mo_tick', 'mo_hook'), 'knobs': (('CC A', 'CC A', 64), ('CC B', 'CC B', 64), ('CC C', 'CC C', 64), ('CC D', 'CC D', 64))},
    {'name': 'SOLID', 'id': 'solid', 'dir': 'solid', 'src': ('solid.c', 'ring_cf.S'), 'image': 3, 'decay': 80, 'update': 'solid_update', 'render': 'solid_render', 'knobs': (('Bright', 'BRGT', 64), ('Body', 'BODY', 64), ('Pickup', 'PICK', 64), ('Exciter', 'EXCT', 32))},
    {'name': 'CHIPS', 'id': 'chips', 'dir': 'chips', 'src': ('chips.c',), 'image': 4, 'decay': 64, 'update': 'chips_update', 'render': 'chips_render', 'knobs': (('Wave', 'WAVE', 64), ('Chord', 'CHRD', 0, 0, 10), ('Sweep', 'SWP', 64), ('Arp', 'ARP', 64))},
    {'name': 'MAXSAW', 'id': 'maxsaw', 'dir': 'maxsaw', 'src': ('maxsaw.c', 'maxsaw_cf.S'), 'image': 4, 'decay': 80, 'update': 'maxsaw_update', 'render': 'maxsaw_render', 'knobs': (('Detune', 'DET', 64), ('Mix', 'MIX', 95), ('Tone', 'TONE', 32), ('Phase', 'PHAS', 127))},
    {'name': 'TERRA', 'id': 'terra', 'dir': 'terra', 'src': ('terra.c',), 'image': 4, 'decay': 64, 'update': 'terra_update', 'render': 'terra_render', 'knobs': (('Surface', 'SURF', 0), ('Radius', 'RAD', 64), ('Shift', 'SHFT', 64), ('Aux', 'AUX', 0))},
    {'name': 'VOSIM', 'id': 'vosim', 'dir': 'vosim', 'src': ('vosim.c', 'vosim_cf.S'), 'image': 4, 'decay': 64, 'update': 'vosim_update', 'render': 'vosim_render', 'knobs': (('F1', 'FRM1', 77), ('F2', 'FRM2', 86), ('Follow', 'TRCK', 0), ('Window', 'WIND', 0))}, {'name': 'Vlvt', 'id': 'vlvt', 'dir': 'vlvt', 'src': (), 'image': 4, 'decay': 64, 'update': 'vlvt_update', 'render': 'vlvt_render', 'direct': True, 'knobs': (('Octave Mix', 'OCTV', 40), ('Chord', 'CHRD', 3, 0, 37), ('Tone', 'TONE', 60), ('Ensemble', 'ENSM', 64))}, {'name': 'Monom', 'id': 'monom', 'dir': 'monom', 'src': (), 'image': 4, 'decay': 64, 'update': 'monom_update', 'render': 'monom_render', 'direct': True, 'knobs': (('Wave', 'WAVE', 0, 0, 7), ('Timbre', 'TIMB', 64), ('Sub Osc', 'SUB', 0), ('Drive', 'DRIV', 24))}, {'name': 'Shadow', 'id': 'shadow', 'dir': 'shadow', 'src': ('shadow.c',), 'image': 4, 'decay': 64, 'update': 'shadow_update', 'render': 'shadow_render', 'knobs': (('Grain', 'GRN', 64), ('Density', 'DENS', 64), ('Spread', 'SPRD', 0), ('Chaos', 'CHAO', 0))}, {'name': 'ELDER', 'id': 'elder', 'dir': 'elder', 'src': ('junior.c',), 'image': 4, 'decay': 50, 'update': 'junior_update', 'render': 'junior_render', 'knobs': (('Wave', 'WAVE', 0), ('Warp', 'WARP', 0), ('Noise', 'NOIS', 0), ('Motion', 'MOTN', 0))}, {'name': 'LXR', 'id': 'lxr', 'dir': 'lxr', 'src': ('lxr.c', 'machine.c'), 'image': 2, 'decay': 64, 'update': 'lxr_update', 'render': 'lxr_render', 'defs': ('LXR_CONTROLS',), 'keep': ('lxr_state_at', 'lxr_state_connect'), 'ui': {1: ('lxr_state_at', 'lxr_state_connect')}, 'knobs': (('Color', 'COLR', 64), ('Engine', 'ENG', 0, 0, 7), ('Sweep', 'SWP', 64), ('Contour', 'CONT', 64))})
OWN_T9 = ({'name': '909BD', 'image': 0, 'decay': 64, 'update': 't9_bd_update', 'render': 't9_bd_render', 'knobs': (('BD Attack', 'ATCK', 64), ('BD Shape', 'SHPE', 64), ('BD Sweep', 'SWP', 64), ('Sweep Time', 'STIM', 64))},)
OWN_T8 = ({'name': '808BD', 'image': 0, 'decay': 64, 'update': 'tr808_bd_update', 'render': 'tr808_render32', 'knobs': (('BD Tone', 'TONE', 64), ('BD Drop', 'DROP', 64), ('Drop Time', 'DTIM', 64), ('Accent', 'ACC', 0))}, {'name': '808', 'image': 2, 'decay': 32, 'update': 'tr808_mt_update', 'render': 'tr808_mt_render', 'knobs': (('Color/ Tone', 'TONE', 64), ('Voice HPF', 'HPF', 32), ('Res/Hi Decay', 'RES', 64), ('Noise/ Spread', 'NOIS', 0))})
PERC_KEEP = ('t9_perc_update', 't9_perc_render')
BASE_LOAD = 310
USB_LOAD = 80
STOCK_NAMES = ('KICK', 'SNARE', 'METAL', 'PERC', 'TONE', 'CHORD')
CG_HOOKS = ((1074112412, OS('ed74:6:ee3af96091c4b93c'), 'cg_default', 'jmp'),)
EQ_HOOKS = ((1074096952, OS('56738:8:6c8d43fac44c7d57'), '4eb9{eq_out}6008'), (1074117228, OS('5b66c:18:fc45f53713bfff5b'), '4eb9{eq_psave}4e714e714e714e714e714e71'), (1074116828, OS('5b4dc:10:d699790d63f3e94f'), '4eb9{eq_pload}4e714e71'), (1074791740, OS('10013c:4:3f0ce4ee07df7091'), '{eq_draw}'), (1074791792, OS('100170:4:d87373f4858d92dd'), '{eq_enc}'), (1074791888, OS('1001d0:4:6208124616d85f6b'), '{eq_enc_th}'))
ARP_HOOKS = ((1073848772, OS('19dc4:6:e210f04db18e1fcd'), '4eb9{arpx_rate_d3}'), (1073861214, OS('19dc4:6:e210f04db18e1fcd'), '4eb9{arpx_rate_d2}'), (1073927296, OS('26aa0:6:10552f30e94896a1'), '4ef9{arpx_menu_tail}'), (1074104310, OS('582aa:6:9251c79281ef7303'), '4eb9{arp_copy}'), (1074105896, OS('58a28:10:223faff42265b397'), '4eb9{arpx_filter_hook}4e714e71'), (1074272520, OS('81508:6:ef9f4fc59d1cd8f0'), '4eb9{arpx_post_on}'), (1074115760, OS('5b0b0:6:ee28f31fe8e35208'), '4eb9{arpx_hdr_hook}'))
LN_HOOKS = ((1073862870, OS('1d4d6:6:4cd7762cbe70f171'), '4eb9{ln_text}'),)
FX_HOOKS = ((1074108446, OS('5941e:6:c81195dd9742f03a'), '4eb9{fx_early}'), (1074096086, OS('563d6:10:9ae37e56f30c7a1d'), 'a93c00000020a1c0a3c0'), (1074096540, OS('5659c:6:72ecd2e422119f8a'), '4eb9{fx_dly}'), (1074096684, OS('5662c:6:9bf530a055c2ee42'), '4eb9{fx_rev}'), (1074096694, OS('56636:12:6aefa79954163b31'), '4eb9{fx_wb}4e714e714e71'), (1074098274, OS('56c62:8:8757de8a528b5afa'), '4ef9{vd_a}4e71'), (1074098622, OS('56dbe:6:cd5a8e68e8cb5310'), '4ef9{vd_b}'), (1074338980, OS('918a4:6:51a2dc82595bc7b7'), '4ef9{tm_rnd}'), (1074339072, OS('91900:6:6a5743089ba92118'), '4eb9{tm_quant}'), (1074652822, OS('de296:6:9a4c07f7429f84d9'), '41f9{tm_fmt}'), (1074654592, OS('de980:6:8c8423c914e4144b'), '223c{tm_draw}'))
SCL_HOOKS = ((1073936434, OS('2f432:6:ba395f74417fb664'), '4ef9{scl_mode}'),)

def own_md():
    return () + OWN_T9 + OWN_T8
OWN_STOCK_IMAGE = {'606': 3}

def _strip_jsonc_comments(source):
    out = []
    i = 0
    quoted = escaped = False
    while i < len(source):
        c = source[i]
        if quoted:
            out.append(c)
            if escaped:
                escaped = False
            elif c == '\\':
                escaped = True
            elif c == '"':
                quoted = False
            i += 1
        elif c == '"':
            quoted = True
            out.append(c)
            i += 1
        elif source.startswith('//', i):
            end = source.find('\n', i)
            i = len(source) if end < 0 else end
        elif source.startswith('/*', i):
            end = source.find('*/', i + 2)
            if end < 0:
                raise SystemExit(f'!! commentaire non terminé dans {CONFIG}')
            i = end + 2
        else:
            out.append(c)
            i += 1
    return ''.join(out)

def load_machine_config():
    try:
        source = _strip_jsonc_comments(CONFIG.read_text(encoding='utf-8'))
        data = json.loads(re.sub(r',\s*([\]}])', r'\1', source))
    except (OSError, json.JSONDecodeError) as e:
        raise SystemExit(f'!! configuration des machines invalide ({CONFIG}) : {e}')
    if not isinstance(data, list):
        raise SystemExit(f'!! {CONFIG} doit contenir un tableau JSON')
    syn_by_name = {m['name']: code for code, m in se.CATALOG.items()}
    own_available = {'MACRO', 'ACID'} | {m['name'] for m in own_md() + tuple(own_xb()) + tuple(NW)}
    seen = set()
    charges = {}
    for row in data:
        if not isinstance(row, dict) or not {'type', 'name', 'charge'} <= set(row) or set(row) - {'type', 'name', 'charge', 'displayname', 'icon'}:
            raise SystemExit(f'!! entrée attendue dans {CONFIG} : {{"type": "stock|syntakt|own", "name": "...", "charge": 0..255, "displayname": "...", "icon": null|0..5|"BMP basename"}}')
        kind, name, charge = row['type'], row['name'], row['charge']
        # Stock icon and displayname fields are informational; only their charge affects the build.
        if kind != 'stock':
            icon = row.get('icon')
            if isinstance(icon, int) and not isinstance(icon, bool):
                if not 0 <= icon < len(STOCK_NAMES):
                    raise SystemExit(f'!! icône stock invalide dans {CONFIG} pour {name}: {icon!r} (attendu : 0..{len(STOCK_NAMES) - 1})')
            elif isinstance(icon, str):
                icon_path = machine_icons.icon_path(icon)
                if not icon_path.is_file():
                    raise SystemExit(f'!! icône BMP introuvable dans {CONFIG} pour {name}: {icon_path}')
            elif icon is not None:
                raise SystemExit(f'!! icône invalide dans {CONFIG} pour {name}: {icon!r} (attendu : null, entier 0..{len(STOCK_NAMES) - 1}, ou nom de BMP)')
            if 'displayname' in row and (not isinstance(row['displayname'], str) or not row['displayname']):
                raise SystemExit(f'!! displayname invalide dans {CONFIG} pour {name}: {row["displayname"]!r}')
        if kind in ('own', 'syntakt') and 'displayname' not in row:
            raise SystemExit(f'!! displayname requis dans {CONFIG} pour {name}')
        if kind != 'stock' and 'displayname' in row and len(row['displayname']) > DISPLAY_NAME_SIZE:
            raise SystemExit(f'!! displayname trop long dans {CONFIG} pour {name}: maximum {DISPLAY_NAME_SIZE} caractères')
        if kind not in ('stock', 'syntakt', 'own') or not isinstance(name, str):
            raise SystemExit(f'!! type ou nom invalide dans {CONFIG} : {row!r}')
        if not isinstance(charge, int) or isinstance(charge, bool) or not 0 <= charge <= 255:
            raise SystemExit(f'!! charge CPU invalide dans {CONFIG} pour {name}: {charge!r}')
        if (kind == 'stock' and name not in STOCK_NAMES) or (kind == 'syntakt' and name not in syn_by_name) or (kind == 'own' and name not in own_available):
            raise SystemExit(f'!! machine inconnue dans {CONFIG} : {kind} {name}')
        if name in charges:
            raise SystemExit(f'!! entrée en double dans {CONFIG} : {name}')
        seen.add((kind, name))
        charges[name] = charge
    if {name for kind, name in seen if kind == 'stock'} != set(STOCK_NAMES):
        raise SystemExit(f'!! les six entrées stock doivent rester présentes dans {CONFIG}')
    return data

def configured_icons(configured, syntakt_codes):
    return {row['name']: row['icon'] for row in configured
            if row['type'] in ('own', 'syntakt') and row.get('icon') is not None
            and (row['type'] != 'syntakt' or syntakt_codes)}

def configured_bmp_icons(configured, syntakt_codes):
    return {name: icon for name, icon in configured_icons(configured, syntakt_codes).items()
            if isinstance(icon, str)}

OWN_BOOT2 = 4096
EXTRAS = {'MACRO': (('Attack', 'ATK', 0), ('Env Color', 'ENVC', 0), ('Lofi Bits', 'BITS', 0), ('Lofi Rate', 'RATE', 0)), 'ACID': (('Slide Time', 'SLID', 0), ('Filter FM', 'FFM', 0), ('Muffler', 'MUFF', 0), ('Accent', 'ACC', 0)), '909BD': (('Accent', 'ACC', 0), ('Tune Decay', 'TDEC', 0), ('Click', 'CLIK', 0), ('Tone', 'TONE', 0)), '909TM': (('Drive', 'DRV', 0), ('Tune Range', 'TRNG', 0), ('Crush', 'CRSH', 0), ('Drive Tone', 'TONE', 0)), '909RC': (('Drive', 'DRV', 0), ('Clap Tail', 'TAIL', 0), ('Crush', 'CRSH', 0), ('Drive Tone', 'TONE', 0)), '909': (('Accent', 'ACC', 0), ('Range/ Tail', 'TAIL', 0), ('Drift', 'DRFT', 0), ('Tone', 'TONE', 0)), '808BD': (('Drift', 'DRFT', 0), ('Tail', 'TAIL', 0), ('Click', 'CLIK', 0), None), '808HH': (('Metal Tune', 'TUNE', 0), ('Drive', 'DRV', 0), ('Open Closed Filter', 'FILT', 0), ('Accent Level', 'ACC', 0)), '808CY': (('Metal Tune', 'TUNE', 0), ('Drive', 'DRV', 0), ('Decay Curve', 'CURV', 0), ('Accent Level', 'ACC', 0)), '808': (('Metal Tune', 'TUNE', 0), ('Drift', 'DRFT', 0), ('Filter/ Curve', 'FCRV', 0), ('Accent Level', 'ACC', 0)), 'UBSAW': (('Low Cut', 'LCUT', 0), ('Drift', 'DRFT', 0), None, None), '606': (('Drift', 'DRFT', 0), ('Long Decay', 'LONG', 0), ('Sweep', 'SWP', 0), ('Accent Level', 'ACC', 0)), 'SMP': (('Fine', 'FINE', 0), ('Attack', 'ATK', 0), ('Loop Start', 'LPST', 0), ('Drive', 'DRV', 0)), 'GRAN': (('Spread', 'SPRD', 0), ('Window', 'WIN', 0), ('Scan', 'SCAN', 0), ('Reverse', 'REV', 0)), 'WAVE': (('Sub', 'SUB', 0), ('Detune', 'DET', 0), ('Crush', 'CRSH', 0), ('Drive', 'DRV', 0)), 'RUMBL': (('Sweep', 'SWP', 0), ('Sweep Time', 'STIM', 0), ('Rumble Level', 'RLVL', 0), ('Tail Pitch', 'TPIT', 0)), 'VACF': (('Sync', 'SYNC', 0), ('Detune', 'DET', 0), ('Sub', 'SUB', 0), ('Drive', 'DRV', 0)), 'METL2': (('Dent', 'DENT', 0), ('Scrape', 'SCRP', 0), ('Hi Damp', 'HDMP', 0), ('Drive', 'DRV', 0)), 'XMOD': (('Car Wave', 'CWAV', 0), ('Mod Env', 'MENV', 0), ('Detune', 'DET', 0), ('Crush', 'CRSH', 0)), 'GROWL': (('Sub Level', 'SUB', 0), ('Attack', 'ATK', 0), ('Noise', 'NOIS', 0), ('Drive', 'DRV', 0)), 'ATMOS': (('Swell', 'SWEL', 0), ('Air', 'AIR', 0), ('Wobble', 'WOBL', 0), ('Width', 'WIDE', 0)), 'DX': (('Feedback', 'FB', 0), ('Op6 Ratio', 'OP6R', 0), ('Vel Sens', 'VELS', 0), ('Detune', 'DET', 0)), 'BIAS': (('Liquid', 'LIQ', 0), ('Liq Time', 'LQTM', 0), ('Strike', 'STRK', 0), ('Drive', 'DRV', 0)), '707': (('Drift', 'DRFT', 0), ('Long Decay', 'LONG', 0), None, ('Accent Level', 'ACC', 0)), 'MIDI': (('CC A Number', 'CCA#', 0), ('CC B Number', 'CCB#', 0), ('CC C Number', 'CCC#', 0), ('CC D Number', 'CCD#', 0)), 'Monom': (('Glide', 'GLID', 0), ('Noise', 'NOIS', 0), None, None), 'Vlvt': (('Strum Time', 'STIM', 0), ('Strum Pattern', 'SPAT', 0), None, None), 'Shadow': (None, None, None, None), 'ELDER': (None, None, None, None)}
MIDI_CC = (74, 71, 1, 10)
MO_HOOKS = ((1074307332, OS('89d04:6:a367bcffea43739b'), 'mo_hook', 'jsr'),)
REL = False

def compile_gov(pay, lay=None, syntakt_machines=()):
    with tempfile.TemporaryDirectory() as d:
        tmp = pathlib.Path(d)
        obj, elf, out = (tmp / 'gov.o', tmp / 'gov.elf', tmp / 'gov.bin')
        defs = [f'-DIDLE_THR={gs.IDLE_THR}', f'-DIDLE_BLOCKS={gs.IDLE_BLOCKS}'] + [f'-DGOV_{k.upper()}={v}' for k, v in gs.GOV.items()]
        if lay:
            def run(va):
                for lo, hi, dst in lay['move']:
                    if lo <= va < hi:
                        return dst + va - lo
                raise SystemExit(f'!! adresse Syntakt {va:#x} hors des plages déplacées')
            defs += [
                f'-DST_VINIT_AT={run(0x40002544):#x}',
                f'-DST_RESET_AT={run(0x40003ee0):#x}',
                f'-DST_PREP_AT={run(0x4000255e):#x}',
                f'-DST_SRAM={gx.DST_SRAM:#x}',
            ] + [f'-DST_VOICE_{i}={v:#x}' for i, v in enumerate(lay['voices'])]
            for m in syntakt_machines:
                defs += [f"-DUPD_{m['engine']}={run(m['update']):#x}", f"-DRND_{m['engine']}={run(m['render']):#x}"]
                if 'punch_on' in m:
                    defs.append(f"-DPUNCH_ON_{m['engine']}={m['punch_on']}")
                if 'punch_off' in m:
                    defs.append(f"-DPUNCH_OFF_{m['engine']}={m['punch_off']}")
        else:
            defs.append('-DNO_ENGINES')
        gx.run([gx.CROSS + 'gcc', *gx.CFLAGS, *defs, '-c', str(gx.SRC / 'bridge_engines.c'), '-o', str(obj)])
        for line in gx.run([gx.CROSS + 'objdump', '-h', str(obj)]).splitlines():
            f = line.split()
            if len(f) > 2 and f[1].startswith('.data') and int(f[2], 16):
                raise SystemExit(f'!! passerelle : données initialisées ({f[1]})')
        (tmp / 'link.ld').write_text(f'SECTIONS\n{{{{\n  .bridge {gs.DST_BRIDGE:#x} : {{{{ *(.text.bridge_update) *(.text.bridge_render) *(.text*) . = ALIGN(4); *(.rodata*) }}}}\n  .bridge_data {gs.DST_BRIDGE + 4096:#x} (NOLOAD) : {{{{ *(.data*) *(.bss*) *(COMMON) }}}}\n  /DISCARD/ : {{{{ *(.comment) *(.note*) *(.eh_frame*) }}}}\n}}}}\n'.replace('{{', '{').replace('}}', '}'))
        gx.run([gx.CROSS + 'ld', '-T', str(tmp / 'link.ld'), '-o', str(elf), str(obj)])
        gx.run([gx.CROSS + 'objcopy', '-O', 'binary', '-j', '.bridge', str(elf), str(out)])
        blob = out.read_bytes()
        syms = {p_[-1]: int(p_[0], 16) for p_ in (l.split() for l in gx.run([gx.CROSS + 'nm', str(elf)]).splitlines()) if len(p_) == 3}
    if len(blob) > 4096 or max(syms.values()) >= pay + gms.gov_asm.X_CODE:
        raise SystemExit('!! régulateur trop grand')
    return (blob, syms)
LN_KNOBS = (('LN_XR', 'XMOD', 1), ('LN_VW', 'VACF', 3), ('LN_XW', 'XMOD', 2), ('LN_XA', 'XMOD', 3), ('LN_MS', 'METL2', 0), ('LN_AT', 'ATMOS', 1), ('LN_S0', 'DX', 1), ('LN_S1', 'DX', 2), ('LN_S2', '606', 4), ('LN_S3', '606', 0), ('LN_S4', '808', 0))
LN_EXTRAS = (('LN_XC', 'XMOD', 0), ('LN_M0', 'MIDI', 0), ('LN_M1', 'MIDI', 1), ('LN_M2', 'MIDI', 2), ('LN_M3', 'MIDI', 3))

def cg_defs(m, order):
    names = STOCK_NAMES + tuple(order)
    configured_charges = {row['name']: row['charge'] for row in load_machine_config()}
    missing = [n for n in names if n not in configured_charges]
    if missing:
        raise SystemExit(f'!! charges CPU absentes dans {CONFIG} : {", ".join(missing)}')
    ms = json.loads((gs.DEV / '12-mod-settings.json').read_text(encoding='utf-8'))
    return dict(m, defs=tuple(m.get('defs', ())) + (f'CG_N={len(names)}', f'CG_BASE={BASE_LOAD}', f'CG_USB={USB_LOAD}', 'CG_CHARGES=' + ','.join((str(configured_charges[n]) for n in names)), f"CG_EMPTY={len(STOCK_NAMES) + order.index('EMPTY')}", f"PAGE_H={ms['symbols']['page_h']}") + tuple((f'ML_{k}={getattr(machine_list, k)}' for k in ('ROWS', 'Y0', 'DY', 'X_NAME', 'X_ARROW'))))

def build_own(img, repo, md_syx=None, md_data=None, new=NW, hot=None, st_img=None, syntakt_codes=()):
    selected = {row['name'] for row in load_machine_config() if row['type'] == 'own'}
    new = tuple(m for m in new if m['name'] in selected)
    sram = any((m['id'] == 'empty' for m in new)) and not syntakt_codes
    if sram:
        (_MD.clear(), _HI.clear(), gac._ACID.clear(), gms._MACRO.clear())
        with sc.keep_elfs(gx) as elfs:
            return _build_own(img, repo, md_syx, md_data, new, elfs, hot, st_img=st_img, syntakt_codes=syntakt_codes)
    return _build_own(img, repo, md_syx, md_data, new, None, hot, st_img=st_img, syntakt_codes=syntakt_codes)

def _build_own(img, repo, md_syx, md_data, new, elfs, hot, st_img=None, syntakt_codes=()):
    pay = gs.PAY_ALONE
    gs.set_base(pay)
    lay = se.analyse(st_img, se.generation(syntakt_codes), pay, gs.TABLES_AT)['lay'] if syntakt_codes else None
    recipes = []
    configured = load_machine_config()
    icon_settings = configured_icons(configured, syntakt_codes)
    icon_config = {name: icon for name, icon in icon_settings.items() if isinstance(icon, str)}
    icon_indices = {name: icon for name, icon in icon_settings.items() if isinstance(icon, int)}
    icon_names = machine_icons.icon_order(icon_config.values())
    display_names = {row['name']: row.get('displayname', row['name']) for row in configured
                     if row['type'] != 'stock'}
    def display(m):
        label = display_names.get(m['name'], m['name'])
        return dict(m, disp=label, label=label)
    selected = {row['name'] for row in configured if row['type'] == 'own'}
    direct_callbacks = {}
    direct_parts = []
    if 'Vlvt' in selected:
        org, payload, sampler_parts, extra_parts, update, render = load_local_generator('vlvt', 'pppccc_vlvt').build(img, icon_config)
        direct_parts.extend({'dest': f'{dest:#x}', 'hex': data.hex()} for dest, data in sampler_parts)
        direct_parts.append({'dest': f'{org:#x}', 'hex': payload.hex()})
        direct_parts.extend({'dest': f'{dest:#x}', 'hex': data.hex()} for dest, data in extra_parts)
        direct_callbacks['Vlvt'] = (update, render)
    if 'Monom' in selected:
        org, payload, _, update, render = load_local_generator('monom', 'pppccc_monom').build(img, icon_config)
        direct_parts.append({'dest': f'{org:#x}', 'hex': payload.hex()})
        direct_callbacks['Monom'] = (update, render)
    has_macro, has_acid = ('MACRO' in selected, 'ACID' in selected)
    md_defs = tuple(m for m in OWN_T9 + OWN_T8 if m['name'] in selected)
    compile_t9 = bool(selected & {'909BD', '606', '909', '707'})
    compile_t8 = bool(selected & {'808BD', '808'})
    if compile_t9 or compile_t8:
        blob, syms, end = compile_md(md_syx, pay, compile_t9, compile_t8, (m['name'] for m in md_defs))
    else:
        blob, syms, end = b'', {}, pay + MD_AT
    md = [dict(display(m), label=display_names.get(m['name'], m['name']), update=syms[m['update']], render=syms[render_of(m)]) for m in md_defs]
    kx = ()
    xbm = tuple(m for m in own_xb() if m['name'] in selected)
    syn_by_name = {m['name']: code for code, m in se.CATALOG.items()}
    order = [row['name'] for row in configured if row['type'] == 'own' or (row['type'] == 'syntakt' and syntakt_codes)]
    syntakt_machines = [dict(display(se.CATALOG[syn_by_name[row['name']]]), code=syn_by_name[row['name']]) for row in configured if row['type'] == 'syntakt'] if syntakt_codes else []
    rank = {nm: i for i, nm in enumerate(order)}
    macro_shape = 76 + 5 * rank['MACRO'] + 1 if has_macro else 0
    shape_b = 0
    xnum, x = ({}, 76 + 5 * len(order))
    for nm in order:
        for j, d in enumerate(EXTRAS.get(nm, ())):
            if d:
                xnum[nm, j] = x
                x += 1
    lists = {k: v for k, v in (*(('MC_RELEASE', 1),), *((('MO_DEF', ','.join(map(str, MIDI_CC))),) if 'MIDI' in rank else ()), ('LN_606', 76 + 5 * rank['606'] + 1 if '606' in rank else 0), ('LN_909', 76 + 5 * rank['909'] + 1 if '909' in rank else 0), ('LN_707', 76 + 5 * rank['707'] + 1 if '707' in rank else 0), ('LN_UB', 76 + 5 * rank['UBSAW'] + 2 if 'UBSAW' in rank else 0), ('LN_SM', 76 + 5 * rank['SMP'] + 2 if 'SMP' in rank else 0), ('LN_DX', 76 + 5 * rank['DX'] if 'DX' in rank else 0), ('LN_DA', 76 + 5 * rank['DX'] + 3 if 'DX' in rank else 0), *((k, 76 + 5 * rank[nm] + j if nm in rank else 0) for k, nm, j in LN_KNOBS), *((k, xnum.get((nm, j), 0)) for k, nm, j in LN_EXTRAS))}
    sv_d = [76 + 5 * rank[nm] + j if nm in rank else -1 for nm, j in (('SMP', 0), ('SMP', 1), ('GRAN', 0), ('GRAN', 3), ('GRAN', 2))] + [xnum.get(('GRAN', 2), -1)] + [76 + 5 * rank['WAVE'] + j if 'WAVE' in rank else -1 for j in range(4)]
    new = tuple(m for m in NW if m['name'] in selected)
    new = tuple((dict(m, defs=tuple(m.get('defs', ())) + tuple((f'{k}_MACHINE={6 + rank[k]}' for k in ('SMP', 'GRAN', 'WAVE') if k in rank)) + (('MIDI_TICK',) if 'MIDI' in rank else ()) + tuple((f'SV_D{i}={d}' for i, d in enumerate(sv_d)))) if m['id'] == 'smp' else dict(m, defs=tuple(m.get('defs', ())) + tuple((f'{k.upper()}={syms[k]:#x}' for k in PERC_KEEP))) if m['id'] == '606' else dict(cg_defs(m, order), defs=cg_defs(m, order)['defs'] + (('SC_DISABLED',) if syntakt_codes else ())) if m['id'] == 'empty' else dict(m, defs=tuple(m.get('defs', ())) + (f"MIDI_MACH={6 + rank['MIDI']}", 'MO_DEF=' + ','.join(map(str, MIDI_CC)))) if m['id'] == 'midi' else m for m in new))
    new = tuple(display(m) for m in new)
    kx = tuple(display(m) for m in kx)
    xbm = tuple(display(m) for m in xbm)
    hblob, hsyms, hend = compile_hi(pay, macro_shape, shape_b, kx + new, lists, OWN_HI_AT, bool(xbm), icon_names)
    sc.SC_TAB, sc.SC_END = (sc.SC_TAB0, sc.SC_END0)
    if has_macro:
        mblob, msyms, mend = gms.compile_macro(repo, pay)
    else:
        mblob, msyms, mend = b'', {}, pay + gms.MACRO_AT
    acid_ = gac.acid_part(pay) if has_acid else None
    def callbacks(m):
        return direct_callbacks[m['name']] if m['name'] in direct_callbacks else (hsyms[m['update']], hsyms[m['render']])
    machines = ([dict(display(gm.MACHINE), label=display_names.get('MACRO', 'MACRO'), update=msyms['macro_update'], render=msyms['macro_render'])] if has_macro else []) + ([dict(display(acid_['machine']), label=display_names.get('ACID', 'ACID'))] if has_acid else []) + [dict(m, label=m.get('disp', m['name']), update=callbacks(m)[0], render=callbacks(m)[1]) for m in kx] + md + [dict(m, label=m.get('disp', m['name']), update=callbacks(m)[0], render=callbacks(m)[1]) for m in xbm + tuple(new)]
    machines = [dict(m, image=icon_indices.get(m['name'], OWN_STOCK_IMAGE.get(m['name'], m['image']))) for m in machines]
    icon_ptrs = {name: hsyms['mi_icons'] + machine_icons.DESC * machine_icons.index(icon, icon_names)
                 for name, icon in icon_config.items()}
    machines.sort(key=lambda m: rank[m['name']])
    sc_rep = None
    if elfs:
        sc_blob, sc_rep = sc.build(machines, elfs, gx.CROSS, hot)
        machines = [dict(m, ddr_update=m['update'], ddr_render=m['render'], update=sc.stub_of(i, 0), render=sc.stub_of(i, 1)) for i, m in enumerate(machines)]
    gblob, gsyms = compile_gov(pay, lay, syntakt_machines)
    gov = {k: f'{v:#x}' for k, v in gsyms.items() if k.startswith('gov_') or k in ('audio_end', 'voice_gate', 'voice_after')}
    bridge = dict(bridge=gblob, hot=[], syms=gsyms, gov=gov, extra=[])
    parts = ([{'dest': f'{pay + gms.MACRO_AT:#x}', 'hex': mblob.hex()}] if has_macro else []) + ([{'dest': f"{acid_['at']:#x}", 'hex': acid_['blob'].hex()}] if has_acid else []) + [{'dest': f'{pay + MD_AT:#x}', 'hex': blob.hex()}, {'dest': f'{pay + OWN_HI_AT:#x}', 'hex': hblob.hex()}] + direct_parts + ([{'dest': f'{sc.SC_TAB:#x}', 'hex': sc_blob.hex()}] if elfs else [])
    ui = {'MACRO': {1: (hsyms['macro_state_at'], hsyms['macro_state_connect'])}} if has_macro else {}
    for m in new:
        for slot, (a_, c_) in m.get('ui', {}).items():
            ui.setdefault(m['name'], {})[slot] = (hsyms[a_], hsyms[c_])
    ln = (hsyms['ln_state_at'], hsyms['ln_state_connect'])
    for nm, slot in (('606', 1), ('909', 1), ('707', 1), ('UBSAW', 2), ('SMP', 2), ('DX', 0), ('DX', 3), *((nm, j) for _, nm, j in LN_KNOBS), *((nm, 10 + j) for _, nm, j in LN_EXTRAS)):
        if nm in rank:
            ui.setdefault(nm, {})[slot] = ln
    if 'SMP' in rank:
        sf = (hsyms['sf_state_at'], hsyms['sf_state_connect'])
        ui.setdefault('SMP', {}).update({0: sf, 1: sf})
    xd = [(m['name'], EXTRAS[m['name']]) for m in machines if m.get('name') in EXTRAS]
    (c1, e1), (c2, e2) = sc.CHORD_BANKS
    boot2 = (((lay['end'] + 15) & ~15, pay + gms.MACRO_AT) if lay else (pay + OWN_BOOT2, pay + gs.OWN_STUBS))
    syntakt_icon_indices = {name: icon for name, icon in icon_indices.items() if name in syn_by_name}
    own = dict(machines=machines, displaynames=display_names, icons=icon_ptrs,
               syntakt_icon_indices=syntakt_icon_indices,
               bridge=bridge, end=end, xdesc=xd, boot2=boot2, parts=parts,
               boot2_defs=() + ((f'-DCHORD_KEEP_AT={sc.CHORD_AT:#x}', f'-DCHORD_SRC1={c1:#x}', f'-DCHORD_LONGS1={(e1 - c1) // 4}', f'-DCHORD_SRC2={c2:#x}', f'-DCHORD_LONGS2={(e2 - c2) // 4}') if elfs else ()),
               ui=ui, high_end=sc.SC_TAB + len(sc_blob) if elfs else hend,
               chord_at=lay['chord_at'] if lay else (sc.CHORD_AT if elfs else None))
    out, ndesc = gs.build_tweak(img, st_img, list(syntakt_codes), own=own, machine_order=order)
    if gs.BIG_END and gs.BIG_END > pay + OWN_HI_AT:
        raise SystemExit(f'!! descripteurs/rangées {gs.BIG_END:#x} dépassent OWN_HI_AT {pay + OWN_HI_AT:#x}')
    if xd:
        out['xdesc'] = gs.XDESC
    if img[TURN_AT - gs.BASE:TURN_AT - gs.BASE + 6].hex() != TURN_OLD:
        raise SystemExit(f'!! {TURN_AT:#x} : {TURN_OLD} attendu')
    smp = []
    if new:
        va, old = SMP_LIST
        if img[va - gs.BASE:va - gs.BASE + len(old) // 2].hex() != old:
            raise SystemExit(f'!! {va:#x} : liste des commandes du Cycles attendue')
        for va, old, sym, form in SMP_HOOKS + (SMP_BROWSER + SMP_SCREEN if any((m['id'] == 'smp' for m in new)) else ()):
            if img[va - gs.BASE:va - gs.BASE + len(old) // 2].hex() != old:
                raise SystemExit(f'!! {va:#x} : {old} attendu')
            new_ = {'jmp': '4ef9', 'ptr': '', 'jmpnop': '4ef9', 'jsr': '4eb9', 'pea': '4879', 'jsrbra': '4eb9', 'jsrbra12': '4eb9'}[form] + f'{hsyms[sym]:08x}' + {'jmpnop': '4e71', 'jsrbra': '600a', 'jsrbra12': '6012'}.get(form, '')
            smp.append({'off': va - gs.BASE, 'old': old, 'new': new_})
    if any((m['id'] == 'empty' for m in new)):
        for va, old, sym, form in CG_HOOKS:
            if img[va - gs.BASE:va - gs.BASE + len(old) // 2].hex() != old:
                raise SystemExit(f'!! {va:#x} : {old} attendu')
            smp.append({'off': va - gs.BASE, 'old': old, 'new': '4ef9' + f'{hsyms[sym]:08x}'})
        for va, old, sym, form in MO_HOOKS if any((m['id'] == 'midi' for m in new)) else ():
            if img[va - gs.BASE:va - gs.BASE + len(old) // 2].hex() != old:
                raise SystemExit(f'!! {va:#x} : {old} attendu')
            smp.append({'off': va - gs.BASE, 'old': old, 'new': '4eb9' + f'{hsyms[sym]:08x}'})
        for va, old, new_ in EQ_HOOKS + FX_HOOKS + ARP_HOOKS + SCL_HOOKS:
            if img[va - gs.BASE:va - gs.BASE + len(old) // 2].hex() != old:
                raise SystemExit(f'!! {va:#x} : {old} attendu')
            new_ = new_.format(**{k: f'{v:08x}' for k, v in hsyms.items()})
            smp.append({'off': va - gs.BASE, 'old': old[:len(new_)], 'new': new_})
    for va, old, new_ in LN_HOOKS:
        if img[va - gs.BASE:va - gs.BASE + len(old) // 2].hex() != old:
            raise SystemExit(f'!! {va:#x} : {old} attendu')
        smp.append({'off': va - gs.BASE, 'old': old, 'new': new_.format(**{k: f'{v:08x}' for k, v in hsyms.items()})})
    turn = [] if xbm else []
    out['writes'] = sorted(out['writes'] + smp + turn, key=lambda x: x['off'])
    for a_, b_ in zip(out['writes'], out['writes'][1:]):
        if a_['off'] + len(a_['new']) // 2 > b_['off']:
            raise SystemExit(f"!! écritures qui se chevauchent en {gs.BASE + b_['off']:#x}")
    out['append']['parts'] += recipes
    out = gms.gov_asm.add_to(out)
    rt = gms.build.payload_runtime(out, img, st_img)
    packed = len(gms.aplib_grow.pack_dense(rt) if syntakt_codes else gms.aplib_grow.pack(rt))
    at = int(out['append']['at'], 16)
    out['append']['stored'] = packed
    first = 6
    all_machines = sorted(syntakt_machines + machines, key=lambda m: order.index(m['name']))
    names = [m['label'] for m in all_machines]
    which = ', '.join((f'{n} (machine {first + i + 1})' for i, n in enumerate(names)))
    syn_tag = ('-syntakt-' + '-'.join(syntakt_codes)) if syntakt_codes else ''
    md_tag = ('-t9' if compile_t9 else '') + ('-t8' if compile_t8 else '')
    base_tag = ('-macro' if has_macro else '') + ('-acid' if has_acid else '')
    tid = 'rel' + syn_tag + base_tag + ''.join(('-' + m['id'] for m in kx)) + md_tag + ('-xb' if xbm else '') + ''.join(('-' + m['id'] for m in new))
    desc = ['Version publique Modded Cycles Techno Edition (demande de m_reilly, 05/11/2026, notes/112) : ' + which + '.']
    if syntakt_codes:
        desc.append('Moteurs Syntakt (OS 1.42 / 1.41) extraits au build/patch de Syntakt_OS1.42.syx.')
    if has_macro:
        desc.append('MACRO compilé comme 25-macro.json.')
    if has_acid:
        desc.append(gac.acid_line())
    if compile_t9 or compile_t8:
        desc.append('Batteries 909BD, 808BD, 909 (avec un SD), 606, 808 compilées avec -DMC_RELEASE : Accent et Drift à la place de Drive, Grit et Crush (xrel.h).')
    if 'LXR' in selected:
        desc.append('Elixir includes LXR-derived code under GPL-3.0-only; see tools/machines/lxr/NOTICE.md for origin and additional terms.')
    desc += ['CPU governor: bridge_engines.c, then assembly (gov_asm).', 'Charge utile compressée (aPLib). Généré par tools/gen_machines.py --own.', gms.gov_asm.NOTE]
    if any((m['id'] == 'empty' for m in new)):
        desc += ["EMPTY sur les 6 pistes d'un kit neuf (0x4005a79c -> cg_default) et budget de CPU de l'écran MACHINES (tools/machines/empty/cpu_grey.c, appelé par machine-click, ligne CPU Lim ; notes/100).", 'EQ master DJ 3 bandes sur le mix (tools/machines/empty/master_eq.c, notes/101) : étage de sortie 0x40056b38, page des paramètres (dessin, potards), projet (+50..+56 du bloc de réglages) ; couche de GATE de machine-click, NRPN 1:63..1:65 par smp_nrpn.']
    out.update({'id': tid, 'order': 24, 'machine_order': [m['name'] for m in all_machines], 'name': 'Version publique : ' + ', '.join(names), 'description': desc, 'status': 'experimental', 'conflicts': sorted((set() | {'model-tg-st', 'lfo-plus', 'arp'} | own_ids()) - {tid})})
    own_mm = md_defs
    sy = ({k: f'{msyms[n]:#x}' for k, n in (('macro_update', 'macro_update'), ('macro_render', 'macro_render'), ('braids_render', gm.BRAIDS_RENDER))} if has_macro else {})
    if has_acid:
        sy.update({k: f"{acid_['syms'][k]:#x}" for k in ('acid_update', 'acid_render', 'trk')})
    sy.update({k: f'{syms[k]:#x}' for k in [m['update'] for m in own_mm] + list(dict.fromkeys((render_of(m) for m in own_mm))) + (list(PERC_KEEP) if compile_t9 else [])})
    sy.update({k: f'{v:#x}' for k, v in hsyms.items() if k.startswith(('macro_', 'ui_')) or any((k.startswith(m['update'].split('_')[0] + '_') for m in kx + new)) or k.startswith(('sv_', 'nv_', 'sf_', 'mi_', 'cg_', 'eq_', 'sc_', 'fx_', 'fxi_', 'vd_', 'mo_', 'ln_fmt_m0', 'ln_fmt_m1', 'ln_fmt_m2', 'ln_fmt_m3', 'tm_', 'arp', 'scl_'))})
    if new:
        sy.update({k: f'{hsyms[k]:#x}' for k in [h[2] for h in SMP_HOOKS] + SMP_SYMS})
    out['symbols'] = sy
    if sc_rep is not None:
        out['sram_cache'] = dict(table=f'{sc.SC_TAB:#x}', chord_at=f'{sc.CHORD_AT:#x}', machines=[dict(name=m['name'], update=f"{m['ddr_update']:#x}", render=f"{m['ddr_render']:#x}", stubs=[f"{m['update']:#x}", f"{m['render']:#x}"], **sc_rep[m['name']]) for m in machines])
    return (out, dict(n=len(names), size=len(rt), packed=packed, end=at + packed, md=len(blob), hi=len(hblob), ndesc=ndesc, sram=sc_rep))

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--cycles', required=True, help='model-cycles_OS1.13.syx officiel')
    ap.add_argument('--eurorack', required=True, help=f'clone de {gm.EURORACK_REPO} au commit {gm.EURORACK_COMMIT[:7]}')
    ap.add_argument('--syntakt', help='Syntakt_OS1.42.syx (ou 1.41) officiel : aussi les versions avec ses moteurs')
    ap.add_argument('--only', help='un seul tweak (son id)')
    ap.add_argument('--t9', action='store_true', help='seulement les combinaisons avec les voix de model909 (T9_COMBOS, avec ou sans les 808)')
    ap.add_argument('--check', action='store_true', help='vérifie que les JSON versionnés correspondent')
    ap.add_argument('--own', action='store_true', help='seulement le firmware sans moteur du Syntakt (build_own, NW)')
    ap.add_argument('--release', action='store_true', help='avec --own : la version publique (REL_ORDER, notes/112)')
    args = ap.parse_args()
    speak_tables.check_current()
    img = g7.cycles_main(args.cycles)
    if len(img) != gx.IMAGE_LEN:
        raise SystemExit("!! ce n'est pas le MAIN OS 1.13 officiel")
    repo = pathlib.Path(args.eurorack).resolve()
    configured = load_machine_config()
    if any(row['type'] == 'own' and row['name'] == 'MACRO' for row in configured):
        gm.check_sources(repo)
    st_img = os_dsp.dsp_image(args.syntakt) if args.syntakt else None
    syn_by_name = {m['name']: code for code, m in se.CATALOG.items()}
    syntakt_codes = tuple(syn_by_name[row['name']] for row in configured if row['type'] == 'syntakt') if args.syntakt else ()
    bad = 0
    tweak, info = build_own(img, repo, md_data=None, new=NW, st_img=st_img, syntakt_codes=syntakt_codes)
    icon_count = len(machine_icons.icon_order(configured_bmp_icons(configured, syntakt_codes).values()))
    tweak = machine_list.add_to(tweak, img, icon_count)
    text = json.dumps(tweak, indent=1, ensure_ascii=False) + '\n'
    print(f"  {tweak['id']} : {info['n']} machines ajoutées, {len(tweak['writes'])} écritures, charge utile {info['size']} o, compressée en {info['packed']} o, image jusqu'à {info['end']:#x}, {gs.END_LIMIT - info['end']} o libres (bloc haut {info['hi']} o)")
    if info['end'] > gs.END_LIMIT:
        raise SystemExit(f"!! image finale dépasse {gs.END_LIMIT:#x} ({info['end']:#x})")
    raise SystemExit(gm.emit(DEV / f"{tweak['order']}-{tweak['id']}.json", text, args.check))
if __name__ == '__main__':
    main()
