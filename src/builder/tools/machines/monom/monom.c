/* Monom monophonic oscillator, adapted from the PPPCCC M:C Mods design (MIT). */
#include <stdint.h>

#define BLOCK 32
#define CYC_VOICE0 0x42308828u
#define CYC_VSTRIDE 0x31c
#define MARK_OFF 0x2c
#define MARK 0x4d4f4e31
#define AMP_ENV(v) ((void (*)(char *))0x400a9252)(v)
#define VCA(o, v) ((void (*)(int32_t *, char *))0x400a9430)(o, v)
#define PUNCH(o, v) ((void (*)(int32_t *, char *))0x400a967a)(o, v)
#define LUT_DECAY ((const int32_t *)0x4011d84c)
#define V32(o) (*(int32_t *)(v + (o)))
#define P16(o) (*(const int16_t *)(p + (o)))

static const uint32_t note_inc[128] = {
0x0001d1b5,0x0001e9e9,0x0002034f,0x00021e02,0x00023a1c,0x000257aa,0x000276c9,0x00029788,
0x0002ba05,0x0002de52,0x00030481,0x00032ca5,0x000356d4,0x00038324,0x0003b1ab,0x0003e27f,
0x000415b8,0x00044b6f,0x000483bc,0x0004beca,0x0004fcba,0x00053dba,0x000581fa,0x0005c9ad,
0x0006140a,0x0006613c,0x0006b181,0x0007050d,0x00075c1b,0x0007b6e0,0x0008159e,0x0008789f,
0x0008e03f,0x00094cea,0x0009be15,0x000a3420,0x000aaf90,0x000b31f5,0x000bbbdd,0x000c4deb,
0x000ce8d1,0x000d8d1c,0x000e3b03,0x000ef33d,0x000fb67a,0x001085f0,0x001162e2,0x00124ed6,
0x00134a4e,0x001456e7,0x001575ba,0x0016a8a6,0x0017f1a9,0x001953f3,0x001ad1f3,0x001c6d9d,
0x001e2960,0x002008f5,0x00220fbd,0x002443a5,0x0026a49c,0x0029391c,0x002c05f8,0x002f0c60,
0x003250dc,0x0035d83b,0x0039a7e6,0x003dc4e0,0x004235d9,0x0047017a,0x004c2a61,0x0051b8c0,
0x0057b3b0,0x005e231b,0x00650b1a,0x006c7864,0x007471a8,0x007d00a5,0x00862f8f,0x00900c3f,
0x009aa5af,0x00a60d8b,0x00b256c3,0x00bf96fe,0x00cfe3c1,0x00e06e7a,0x00f20d27,0x01056a0d,
0x0119de4d,0x01300e3f,0x0147f2a0,0x0161a196,0x017d3b4e,0x019ad6c2,0x01ba8fa9,0x01dc8a1f,
0x0200e018,0x02278abc,0x02509ff6,0x027c1c18,0x02aa1e83,0x02dad5c4,0x030e66dc,0x0344f678,
0x037ea0e9,0x03bb867b,0x03fbe0f6,0x043fdc1d,0x04879d7b,0x04d34d0e,0x05231b33,0x05773e4e,
0x05d0f365,0x062f5dc8,0x0693edbf,0x06ff0bf0,0x0771142b,0x07ea7e2a,0x086bbbc7,0x08f55f1f,
0x0987fba1,0x0a24492e,0x0aca110d,0x0b7a3d8e,0x0c35ddf7,0x0cfb3059,0x0dcc77bf,0x0ea8fe6d
};
typedef struct { uint32_t p1, p2, sub, rng; int32_t note, target, wave, timbre, submix, drive, glide, noise, lp; } voice;
static voice voices[6];
static int track_of(const char *v) { return (int)(((uintptr_t)v - CYC_VOICE0) / CYC_VSTRIDE); }
static int32_t clip(int32_t x, int32_t lo, int32_t hi) { return x < lo ? lo : x > hi ? hi : x; }
static uint32_t inc_for(int32_t note)
{
    int32_t n=clip(note >> 16,0,127), f=(note >> 8)&255;
    uint32_t a=note_inc[n], b=note_inc[n<127?n+1:n];
    return a + (uint32_t)(((int32_t)(b-a)>>8)*f);
}
static uint32_t rnd(voice *s) { s->rng ^= s->rng<<13; s->rng ^= s->rng>>17; s->rng ^= s->rng<<5; return s->rng; }
static int32_t triangle(uint32_t p)
{
    uint32_t x = p < 0x80000000u ? p << 1 : (0xffffffffu-p) << 1;
    return (int32_t)(x - 0x7fffffffu);
}
static int32_t osc(uint32_t p, uint32_t inc, int wave, int shape, uint32_t *other)
{
    int32_t saw=(int32_t)p;
    uint32_t width=0x80000000u-(uint32_t)shape*0x00933333u;
    int32_t sq=(p < width) ? 0x50000000 : -0x50000000;
    switch (wave) {
    case 0: return saw;
    case 1: return sq;
    case 2: return sq;
    case 3: return (saw + sq) / 2;
    case 4: { int32_t x=triangle(p); int32_t fold=0x30000000+(shape<<22); return x > fold ? fold-(x-fold) : x < -fold ? -fold-(x+fold) : x; }
    case 5: { uint32_t q=*other; *other += inc * (1 + shape/18); if (*other < q) p=0; return (int32_t)p; }
    case 6: return saw;
    default: return ((int32_t)p >> 16) * ((int32_t)(*other) >> 16) >> 1;
    }
}
void monom_update(int32_t pmod, char *v, const char *p)
{
    int t=track_of(v), fresh=V32(MARK_OFF)!=MARK; voice *s=&voices[t]; int32_t dec=(int8_t)p[0x24];
    if (fresh) { unsigned i; for(i=0;i<sizeof(*s);i++) ((uint8_t *)s)[i]=0; s->rng=0x9e3779b9u*(uint32_t)(t+1); V32(MARK_OFF)=MARK; }
    dec=clip(dec,0,127); V32(0x250)=LUT_DECAY[dec];
    s->target=clip(pmod+((int32_t)P16(0x14)<<8)- (64<<16),0,127<<16);
    s->wave=clip(P16(0x16)>>8,0,7); s->timbre=clip(P16(0x18)>>8,0,127);
    s->submix=clip(P16(0x1a)>>8,0,127); s->drive=clip(P16(0x1c)>>8,0,127);
    s->glide=clip(P16(0x30)>>8,0,127); s->noise=clip(P16(0x32)>>8,0,127);
    if (fresh || !s->glide) s->note=s->target;
}
void monom_render(int32_t *out, char *v)
{
    int t=track_of(v), i; voice *s=&voices[t];
    uint32_t inc, subinc;
    if (s->glide) { int32_t d=s->target-s->note; int32_t step=d/(1+s->glide/6); if (!step && d) step=d>0?1:-1; s->note+=step; }
    else s->note=s->target;
    inc=inc_for(s->note); subinc=inc>>1;
    for(i=0;i<BLOCK;i++) {
        int32_t a,b,sub,x; s->p1+=inc; s->p2+=inc+(inc>>9); s->sub+=subinc;
        a=osc(s->p1,inc,s->wave,s->timbre,&s->p2);
        b=osc(s->p2,inc,s->wave,s->timbre,&s->p1);
        sub=(s->sub&0x80000000u)?0x30000000:-0x30000000;
        x=(a+b)/2 + (sub/127)*s->submix;
        s->lp += (x-s->lp)/4;
        x=s->lp;
        x += ((x/127)*(s->drive/4));
        x=clip(x,-0x60000000,0x60000000);
        x += (((int32_t)((rnd(s)>>16)&0xffffu)-32768)/127)*s->noise;
        out[i]=x/2;
    }
    AMP_ENV(v); VCA(out,v); PUNCH(out,v);
}
