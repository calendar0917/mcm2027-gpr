> **CORRECTION (2026-11-28).** The earlier statement in this card that the data contain no
> correlatable LFM came from a transposition bug in the reader (`reshape(8,-1)` instead of
> `reshape(-1,8).T`). With the reader fixed the data behave exactly as the problem states:
> LFM matched-filter peak 0.29–0.90 (median 0.70), period-to-period correlation 0.998.
> See `notes/data-profile.md` for the verified numbers; anything below that contradicts it is
> obsolete.

# Data card — Problem A (SIMO GPR)

Compiled from the problem PDF and a direct read of the attachments (881 `.dat`, 778 MB).
Anything marked **?** still needs to be confirmed from the data.

## 1. Acquisition parameters (given in the problem statement)

| item | value |
|---|---|
| sample rate | `fs = 4 GHz` (`Ts = 0.25 ns`) |
| samples per period | `Np = 4000` |
| period | `Tp = 1 us` |
| digital sweep | `fstart = 0.3 GHz` -> `fstop = 1.7 GHz`, `B = 1.4 GHz`, `K = B/Tp` |
| transmit waveform | real LFM, Hamming-windowed, amplitude `A = 30000` |
| RF (physical) band | second Nyquist zone, `3.7 GHz -> 2.3 GHz` (`fR = fs - fD`) |
| record length | 16000 samples/channel = 4 periods; attachments keep **3 complete periods = 12000** |
| array | 64 Vivaldi antennas, 8 rows x 16 columns, staggered, in the `yOz`-parallel plane |

## 2. File format

`code/read_dat.py` ports `附件1-数据读取函数/get_data_iq.m`. Each `.dat` is a packet stream:

```
uint32 magic = 963072
uint32 total_len
uint32 type = 102 (IQ packet)
float32 freq (unused)
uint32 sync_packet_cnt
uint32 num, uint32 len          -> num*len bytes of int16
int16 samples[num*len/2]        interleaved time-major, 8 channels per sample time
```

Verified on `data1-69cm/2026-11-12-16-53-26_16000_0.dat`: **3 packets x (8 x 16000) int16**,
`sync_packet_cnt = [522, 523, 524]`, i.e. one packet = 4 periods of 4000 samples.

**Packet count varies per file**: 2, 3, 4, 5 or 6 packets (file sizes 512056 / 768084 /
1024112 / 1280140 / 1536168 bytes). One 0-byte file exists (metal scene
`2026-11-12-22-50-31_16000_0.dat`). Code must not assume 3.

Channel order across the `_0 .. _7` file suffixes -> the 64 antennas **?** (needs confirmation).

## 3. Datasets

### Ranging (`附件2-测距数据`, 400 `.dat`, 308 MB)

| set | groups | files/group | total | known distance |
|---|---|---|---|---|
| empty room (`空场数据/data1..data10`) | 10 | 8 | 80 (75.8 MB) | none (baseline) |
| metal plate (`金属板数据/dataN-XXcm`) | 20 | 8 | 160 (112.7 MB) | `XX = 48 .. 99 cm` (18 distinct) |
| wall (`墙体数据/dataN-XXcm`) | 20 | 8 | 160 (119.8 MB) | `XX = 42 .. 121 cm` (20 distinct) |

Each group = 8 files = 64 receive channels, 3 packets each.

### Imaging (`附件3-成像数据`, 481 `.dat`, 493 MB)

| scene | groups | files | total | note |
|---|---|---|---|---|
| wall | 33 | 8 | 264 (283.7 MB) | array along x, 5 cm step, group j at `(-20 + 5(j-1), 0)` cm |
| metal (pole + shovel) | 28 timestamps | 8 | 217 (209.2 MB) | 27 groups x 8 files + 1 extra timestamp with a single file; group j at `(5(j-1), 0)` cm |

## 4. Scene geometry

- Ranging: target front face parallel to the array, directly in front; folder suffix is the
  perpendicular distance from the array plane in cm.
- Wall imaging: front wall A `10.5 cm` thick, back wall B `35 cm` thick.
- 2-D imaging window: `x in [-20, 140]`, `y in [0, 250]` cm.
- 3-D wall window: same x/y, `z in [20, 80]` cm.
- 3-D metal window: `x in [0, 130]`, `y in [0, 250]`, `z in [20, 80]` cm.

## 5. Open questions to resolve from data

1. Channel index -> physical antenna position mapping (needed for `xOy` coordinates).
2. Per-channel time offsets (fraction of a sample?) and amplitude/phase response.
3. Packets per file vary (2..6): use the first, the last, or average? Are they contiguous
   acquisitions (sync counter increments) or repeated captures?
4. Metal scene has 28 timestamps (27 groups x 8 files + `2026-11-12-22-50-31` with a single
   0-byte file) — is the 28th timestamp a failed acquisition to drop?
5. Empty-room baseline: one per session or per distance block?
