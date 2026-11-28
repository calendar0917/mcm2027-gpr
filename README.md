# MCM 2027 (UESTC sim) — Problem A: Mono-static SIMO GPR signal processing & imaging

Working notes / code / results for **2027 UESTC math-modeling simulation, Problem A**:
single-transmit multi-receive (SIMO) ground-penetrating radar — channel calibration,
direct-wave suppression, ranging, 2-D profile imaging, 3-D imaging.

Deadline: **2026-11-29 22:00**. Deliverable: English paper, ≤25 pages body
(+ 1-page summary, TOC, references, AI-usage report, code appendix).

> This repository intentionally contains **no raw measurement data** (778 MB, 881 `.dat` files).
> It holds the data card, processing code, figures and paper text only.

## Scene & system (from the problem statement)

- 64 Vivaldi antennas, staggered 8 rows x 16 columns, planar array.
- Transmit: real-valued LFM with Hamming window, digital sweep 0.3 -> 1.7 GHz,
  `fs = 4 GHz`, `Np = 4000` samples/period, `Tp = 1 us`, `B = 1.4 GHz`, `K = B/Tp`,
  `A = 30000`. RF signal used is the second-Nyquist-zone image: 3.7 -> 2.3 GHz.
- Each record: 16000 samples/channel (4 periods); attachments are the extracted
  **3 complete periods = 12000 samples** (3 packets of 4000).
- Ranging targets: metal plate and wall, front face parallel to the array at known
  distances (folder names `data1-42cm`).
- Imaging targets: wall scene (front wall A 10.5 cm, back wall B 35 cm thick) and
  metal targets (27 groups, array translated 5 cm per group).

## Repository layout

```
code/       processing scripts (numpy/scipy)
notes/      data card, problem statement text, design notes
figures/    generated figures used in the paper
paper/      paper source (markdown/LaTeX -> docx/pdf)
lanes/      Pi lane prompt files
```

## Data layout (not in repo)

```
附件1-数据读取函数/get_data_iq.m       reference MATLAB reader (ported to code/read_dat.py)
附件2-测距数据/空场数据/data1..10/     10 empty-room groups x 8 files
附件2-测距数据/金属板数据/dataN-XXcm/  20 groups x 8 files, XX = distance in cm
附件2-测距数据/墙体数据/dataN-XXcm/    20 groups x 8 files, XX = distance in cm
附件3-成像数据/墙体/                   33 groups x 8 files (264 files)
附件3-成像数据/金属柱和金属铲/         27 groups x 8 files (217 files present)
```

Each `.dat` = 3 IQ packets; each packet is int16 `8 x 16000`, time-major interleaved.
`.dat` suffix `_0 .. _7` indexes the 8 antenna blocks -> 64 channels per group.
