# Data profile and Q1 chain — measured numbers

All numbers below are produced by `code/q1_report.py` (figures + `notes/q1-numbers.json`)
and the scripts named in each section. Run with `.venv/bin/python`.

## 0. Correction notice (important)

An earlier reading of the attachments reported "no usable LFM in the data". **That was wrong.**
`code/read_dat.py` unpacked the int16 block as `reshape(8, -1)`, i.e. it treated 8 *consecutive
sample times* as the 8 channels of one instant. The buffer is time-major: every sample time
carries 8 int16, one per channel. With `data.reshape(-1, 8).T` the data behave exactly as the
problem statement describes:

| check | value |
|---|---|
| matched-filter peak with the reference LFM (normalised cross-correlation, 63 live channels) | 0.29 … 0.90, median **0.70** |
| correlation between the three complete transmit periods | 0.997 … 1.000 (median **0.998**) |
| compressed pulse width | 0.7 ns = 1/B |

So every conclusion of the form "the data contain no chirp", "channel structure is anomalous",
"only a 0.176 GHz narrowband component exists" is withdrawn. The 0.176 GHz line reported earlier
is an artefact of the same transposition.

## 1. Acquisition and file layout (confirmed)

* 8 files per group, suffix `_n` = array row `n+1` (`n = 0..7`); each file holds 8 channels,
  column `k` = antenna `k+1` of that row, left to right. Channel index `= 8*row + k`.
* 16000 samples per channel = 4 transmit periods of `Np = 4000` (1 µs). The record usually
  starts inside a period, so 3 complete periods are kept after locating the period grid with
  the LFM (`code/gload.py`, `find_period_offset`: lag of the matched-filter peak, taken mod 4000).
  Metal-plate groups give `phi` in two clusters (1611–1626 and 1729–1737 samples), wall groups
  all 3203 — different acquisition sessions.
* Dead channel: index **27** (row 4, antenna 4). rms 26.5 against 305–10983 for the rest;
  gain table shows +40.5 dB of "loss". The problem states row 4 / column 8 is the transmitter,
  so this channel is the transmit antenna seen as a receive channel. It is excluded everywhere.
* No 0-byte or duplicate files: all 8 files of every group exist and have distinct hashes.

## 2. Channel calibration (Q1.1)

Reference channel = index 36 (row 5, antenna 5), highest rms. Delay estimate by band-limited
cross-correlation with parabolic interpolation (`code/q1delay.py`), computed independently on
each of the 10 empty-field groups:

| quantity | value |
|---|---|
| repeatability of `Δτ_i` across the 10 acquisitions | median std **27 ps** (0.11 sample) |
| gain spread (median of per-channel gain in dB) | −15.3 dB … +15.5 dB, i.e. **31 dB** |
| gain spread within one row | 6–15 dB |
| geometric direct-wave delay vs measured `Δτ_i` | corr **0.69**, slope 1.04, rms residual **0.29 ns** |

Per-channel values (median over the 10 empty groups), `Δτ` in ns relative to channel 36,
gain in dB relative to the median channel:

| row | height cm | Δτ (ns), antenna 1..8 | gain (dB), antenna 1..8 |
|---|---|---|---|
| 1 | 75.50 | +0.56 +0.01 +0.03 +0.49 +0.47 +0.02 +0.51 +0.55 | +6.6 +6.7 +5.7 +1.1 +0.8 +5.9 +6.4 +7.2 |
| 2 | 68.50 | +0.76 +0.69 +0.67 +0.71 +0.20 +0.73 +0.97 +0.77 | +1.6 −0.9 −4.3 −9.9 −2.6 −0.4 +7.9 +2.6 |
| 3 | 61.50 | +0.48 +0.03 −0.30 −0.49 −0.17 −0.39 +0.25 +0.49 | +0.4 −2.2 −6.3 −12.8 −13.2 −5.2 −1.1 +1.0 |
| 4 | 54.50 | +0.54 +0.24 −0.00 **+1.75** +0.04 +0.23 +0.98 +0.49 | −5.3 −8.3 −13.7 **+40.5** −14.4 −8.3 +1.4 −5.0 |
| 5 | 47.50 | +0.50 +0.28 +0.18 +0.02 +0.00 +0.07 +0.28 +0.49 | −2.8 −2.4 −7.4 −14.3 −15.3 −9.4 −3.5 −2.4 |
| 6 | 40.50 | +0.49 +0.30 −0.22 +0.31 +0.42 +0.38 +0.48 +0.55 | +1.0 −2.3 −5.4 −10.3 −6.7 −1.5 +0.9 +7.6 |
| 7 | 33.50 | +1.01 +1.01 +0.04 +0.97 +0.98 +0.48 +0.48 +1.02 | +3.9 +4.5 +4.2 −3.9 −4.7 +4.4 +3.9 +2.2 |
| 8 | 26.50 | +0.63 +0.74 +1.16 +1.00 +1.06 +0.75 +0.71 +1.23 | +10.8 +11.3 +7.6 +3.5 +7.8 +12.7 +15.5 +14.9 |

The delays follow the geometry only partially: the residual 0.29 ns (≈ 4.4 cm of path) is
larger than the geometric spread itself (0–1.32 ns predicted), so most of `Δτ_i` is hardware,
not propagation. That is why the calibration is estimated from data and not from geometry.
`figures/fig2_calibration.png`.

## 3. Direct-wave suppression (Q1.2)

Route: empty-field baseline (`code/q1suppress.py`)

1. each record is pulse-compressed and divided by its own complex direct-wave peak — this
   removes the gain/phase drift between sessions;
2. the empty-field baseline is the median of the 10 normalised empty records;
3. each test record is further scaled per channel by the complex least-squares factor
   `α_i = <z_b, z_i> / <z_b, z_b>` which minimises the residual energy (nulls the static
   background: direct wave + room echoes).

Measured on the direct-wave window (energy, `figures/fig1_lfm.png` shows the compression):

| window | before (normalised) | after | suppression |
|---|---|---|---|
| t < 0.6 ns | 0.492 | 0.167 | **4.7 dB** |
| t < 1.0 ns | 0.459 | 0.175 | 4.2 dB |
| t < 1.5 ns | 0.382 | 0.165 | 3.6 dB |

What survives is a per-channel shape mismatch, not a bulk amplitude: the direct pulse is 0.7 ns
wide (2.8 samples) and its shape differs between sessions, so no scalar can cancel it sample by
sample. The important property is that this residual is *incoherent* across channels, while the
target echo is coherent: summing 63 channels reduces it by ≈ 8×.

Echo strength relative to the direct wave (±0.6 ns window at `2d/c`):

| set / group | echo level vs direct wave |
|---|---|
| wall 42 cm | +1.3 dB |
| wall 48 cm | +0.9 dB |
| wall 65 cm | −0.8 dB |
| wall 121 cm | −5.4 dB |
| metal plate 48 cm | −9.3 dB |
| metal plate 62 cm | −11.8 dB |
| metal plate 76 cm | −11.9 dB |
| metal plate 99 cm | −4.1 dB |

Walls return strongly (0 ± 2 dB, large surface, wide beam); the plates return 4–12 dB weaker,
which is why they are marginal after suppression (see §5).

## 4. Ranging (Q1.3), walls

Estimator: for a plane at depth `y` the round-trip delay of channel `i` is
`τ_i(y) = sqrt(Δx_i² + Δz_i² + 4y²)/c` with `(Δx_i, Δz_i)` the Tx–Rx offset. The residual
profiles are sampled at `τ_i(y)`, summed over the 63 receive channels, and the peak in `y`
(parabolic interpolation on a 5 mm grid) is the estimate. `code/ranging.py`, `code/yscan2` logic
in `code/q1_report.py`.

20 wall groups (42 … 121 cm):

| quantity | value |
|---|---|
| slope (estimate vs truth) | **1.016** |
| offset | **−5.0 cm** |
| correlation | **0.9995** |
| RMSE | **0.68 cm** |
| max abs error | **1.5 cm** |

Examples: 42 → 38.2, 48 → 43.8, 65 → 61.6, 105 → 100.5, 121 → 118.9 cm. The −5 cm offset is
systematic and is attributed to the reference plane of the array (antenna phase centres sit
ahead of the mechanical plane) plus the 0.29 ns calibration residual; it is applied as a
single constant, not per group. `figures/fig3_ranging.png`.

Verification independent of the imaging: with the true distance defining the window, the
residual energy at `2d/c` is **5.3–7.5×** (median 6.0) the energy in a control window 2–6 ns
later, for all 20 wall groups.

## 5. Ranging, metal plates — open problem

The same estimator fails on the 20 metal-plate groups: every group peaks at 108–116 cm,
i.e. the rear wall of the room, not at the plate.

| quantity | value |
|---|---|
| slope | 0.21 |
| correlation | 0.16 |
| RMSE | 18.1 cm |
| max error | 76 cm |

Evidence collected:

* the plate echo is 4–12 dB below the direct wave (§3) versus 0 ± 2 dB for walls, so after a
  ≈ 5 dB bulk suppression it sits at the clutter level;
* the energy test at the true `2d/c` gives only **1.6–6.0×** (median 2.0) over the control
  window, i.e. some echo is present at the predicted delay but weak;
* coherent 2D backprojection (`code/imaging.py`) focuses the walls at their true depth
  (contrast 5.1) but the plates at 1.04–1.18 m (contrast 2–3);
* two-stage background removal (median over the 20 groups) and a coherence-factor estimator
  were both tried and do not recover the plate depth.

Hypotheses still open: the plate is small and its specular lobe misses most of the array;
the plate may be tilted with respect to the array plane; or the plate is mounted above/below
the array aperture. Wall ranging does not depend on this and is considered closed.

## 6. What this means for Q2 / Q3

* The far wall (rear wall B, 35 cm thick) must be imaged behind the front wall. With the same
  processing it appears in the depth profile at 1.08–1.20 m and its echo is a further 5–10 dB
  below the front-wall one → Q2.1 needs a time/depth-dependent gain (spreading + attenuation
  compensation), which can be calibrated from the empty-field record.
* `code/imaging.py` already provides delay-and-sum backprojection on a point grid
  `I(x,y,z) = Σ_i env_i(τ_i)`, `τ_i = (|T−p| + |P_i−p|)/c`; a single row gives the Q2.2
  section (x ∈ [−20,140], y ∈ [0,250] cm), all 63 channels give Q3.
