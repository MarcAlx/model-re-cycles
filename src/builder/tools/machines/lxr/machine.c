/* SPDX-License-Identifier: GPL-3.0-only
 * Model:Cycles voice adapter for the fixed-point LXR drum engines.
 * The DSP is kept in lxr.c; this file supplies the project voice contract. */
typedef int s32;
typedef unsigned int u32;
typedef short s16;
typedef signed char s8;
typedef unsigned char u8;

#include "pitch178.h"

#define V32(o) (*(s32 *)(v + (o)))
#define P16(o) (*(const s16 *)(p + (o)))
#define AMP_ENV(v) ((void (*)(char *))0x400a9252)(v)
#define VCA(out, v) ((void (*)(s32 *, char *))0x400a9430)(out, v)

extern void lxr_params(s32 track, const s16 *params);
extern void lxr_fill(s32 track, u32 step, s32 machine);
extern void lxr178_reset(u32 track);

s32 sampler_buf[96];
u8 dr_trig[8];
static u32 note_steps[6];

const char lxr_name[] = "LXR";
const char lxr_labels[5][16] = {"Color", "Engine", "Sweep", "Contour", "Decay"};
const char lxr_short_labels[5][8] = {"COLOR", "ENG", "SWEEP", "CONT", "DEC"};
static const char lxr_engines[8][8] = {"KICK", "TOM", "PERC", "SNARE", "CLAP", "CL HAT", "OP HAT", "CYMBAL"};

static s32 clip(s32 value, s32 low, s32 high)
{
	return value < low ? low : value > high ? high : value;
}

static u32 lane(const char *voice)
{
	u32 address = (u32)voice;
	if (address < 0x42308828u || (address - 0x42308828u) % 0x31cu)
		return 6;
	return (address - 0x42308828u) / 0x31cu;
}

void lxr_update(s32 pitch_mod, char *v, const char *p)
{
	u32 track = lane(v);
	if (track >= 6)
		return;

	if ((u32)V32(0x2c) != 0x4c585231u) {
		lxr178_reset(track);
		V32(0x2c) = 0x4c585231u;
	}

	s32 decay = clip((s8)p[0x24], 0, 127);
	V32(0x250) = ((const s32 *)0x4011d84c)[decay];
	if (V32(0x38)) {
		V32(0x274) = V32(0x278) = 0x012c0f26;
		V32(0x280) = V32(0x284) = 0x001f7c5c;
		V32(0x290) = V32(0x294) = 0x7fffffff;
		V32(0x27c) = (s32)0x82581e4bu;
		V32(0x288) = (s32)0x803ef8b8u;
		V32(0x29c) = 0x7fffffff;
		V32(0x2a0) = V32(0x2a4) = 0x20000000;
		V32(0x48) = 0;
	}
	if (V32(0x38))
		dr_trig[track] = 1;

	s32 note = clip(pitch_mod + (s32)P16(0x14) * 256 - (64 << 16)
		+ ((s32)P16(0x22) - 0x4000) * 8, 0, 127 << 16);
	u32 index = (u32)note >> 16;
	u32 fraction = (u32)note & 65535;
	note_steps[track] = note_step[index]
		+ (((note_step[index + 1] - note_step[index]) >> 8) * (fraction >> 8) >> 8);

	s16 params[15] = {0};
	params[11] = P16(0x16);
	params[12] = P16(0x1a);
	params[13] = P16(0x1c);
	params[14] = (s16)clip(P16(0x18), 0, 7 << 8);
	lxr_params((s32)track, params);
}

void lxr_render(s32 *out, char *v)
{
	u32 track = lane(v);
	if (track >= 6) {
		for (u32 i = 0; i < 32; ++i)
			out[i] = 0;
		return;
	}

	lxr_fill((s32)track, note_steps[track], 24);
	((void (*)(char *, s32 *, s32 *))0x400a9f58)(v, sampler_buf, out);
	AMP_ENV(v);
	VCA(out, v);
}

/* Show the selected engine name in the SHAPE value views. */
#define UI_SHAPE (0x40a71754u + 100u * 52u)
#define OS_SPRINTF ((s32 (*)(char *, const char *, ...))0x40000e6e)
static u32 lxr_engine_ui[25];
static u8 lxr_engine_ui_ready;

static s32 lxr_engine_format(void *fn, s32 value, char *out)
{
	(void)fn;
	return OS_SPRINTF(out, "%s", lxr_engines[clip(value >> 8, 0, 7)]);
}

u32 lxr_state_at(s32 desc)
{
	(void)desc;
	if (!lxr_engine_ui_ready) {
		const u32 *shape = (const u32 *)UI_SHAPE;
		for (u32 i = 0; i < 25; ++i)
			lxr_engine_ui[i] = shape[i];
		lxr_engine_ui[8] = (u32)lxr_engine_format;
		lxr_engine_ui_ready = 1;
	}
	return (u32)lxr_engine_ui;
}

__asm__(
"\t.text\n"
"\t.globl\tlxr_state_connect\n"
"lxr_state_connect:\n"
"\tmove.l\t4(%sp), -(%sp)\n"
"\tjsr\tlxr_state_at\n"
"\taddq.l\t#4, %sp\n"
"\taddi.l\t#0x14, %d0\n"
"\tpea\t0x40a71500\n"
"\tmove.l\t12(%sp), -(%sp)\n"
"\tmove.l\t%d0, -(%sp)\n"
"\tjsr\t0x400ddf60\n"
"\tlea\t12(%sp), %sp\n"
"\tmove.l\t#0x40a71500, %d0\n"
"\trts\n"
);
