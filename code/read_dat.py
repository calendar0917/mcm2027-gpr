#!/usr/bin/env python3
"""Read radar .dat files (port of 附件1-数据读取函数/get_data_iq.m).

Packet layout (little-endian):
  uint32 magic == 963072
  uint32 total_len          (bytes, includes this field)
  uint32 type               (102 = IQ sample packet)
  float32 freq              (header frequency field, unused)
  uint32 sync_packet_cnt
  uint32 num
  uint32 len                (num*len bytes of int16 samples)
  int16  samples[num*len/2] interleaved: time-major, 8 channels per time index
"""
from __future__ import annotations

import numpy as np

MAGIC = 963072
TYPE_IQ = 102
NCH = 8


def read_dat(path):
    """Return (packets, sync_counts). packets: list of (8, N) float arrays."""
    raw = np.fromfile(path, dtype=np.uint8)
    # scan for the magic as uint32 at any byte offset
    if raw.size < 8:
        return [], []
    u32 = raw[: (raw.size // 4) * 4].view(np.uint32)
    hits = np.nonzero(u32 == MAGIC)[0] * 4
    packets, syncs = [], []
    for off in hits:
        if off + 24 > raw.size:
            break
        total_len = int(np.frombuffer(raw[off + 4:off + 8], dtype=np.uint32)[0])
        ptype = int(np.frombuffer(raw[off + 8:off + 12], dtype=np.uint32)[0])
        if ptype != TYPE_IQ:
            continue
        freq = float(np.frombuffer(raw[off + 12:off + 16], dtype=np.float32)[0])
        sync = int(np.frombuffer(raw[off + 16:off + 20], dtype=np.uint32)[0])
        num = int(np.frombuffer(raw[off + 20:off + 24], dtype=np.uint32)[0])
        ln = int(np.frombuffer(raw[off + 24:off + 28], dtype=np.uint32)[0])
        nbytes = num * ln
        start = off + 28
        if start + nbytes > raw.size:
            break
        data = np.frombuffer(raw[start:start + nbytes], dtype=np.int16).astype(np.float64)
        # samples are time-major, 8 channels per time index -> (num, 8)
        packets.append(data.reshape(-1, NCH).T)
        syncs.append(sync)
    return packets, np.array(syncs)


if __name__ == '__main__':
    import sys
    for p in sys.argv[1:]:
        pk, sy = read_dat(p)
        print(p)
        print(f'  packets={len(pk)} shapes={[x.shape for x in pk[:3]]} syncs={sy[:5]}')
        if pk:
            x = pk[-1]
            print(f'  last packet dtype={x.dtype} min={x.min():.0f} max={x.max():.0f} '
                  f'rms_ch={np.sqrt((x ** 2).mean(axis=1))[:4].round(1)}')
