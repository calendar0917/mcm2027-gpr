## Context

MCM/ICM-style competition paper (English, 25-page body limit), due in 8 hours. Problem: ground-penetrating radar, 64-element staggered Vivaldi array, ONE transmitter + 63 receivers, real-valued LFM 0.3-1.7 GHz digitally swept, fs = 4 GHz, 1 us per period (4000 samples), 12 identical periods per acquisition, used in the second Nyquist zone (3.7-2.3 GHz). Tasks: (1.1) channel calibration, (1.2) direct-wave suppression, (1.3) range a metal plate or a wall at known standoffs, (2.1) range-dependent gain, (2.2) 2-D section of a wall scene (front wall A, back wall B 35 cm behind), (3.1) 3-D image of that wall scene, (3.2) 3-D image of metal cylinder + metal shovel. Array translates 5 cm per shot (33 shots wall scene, 27 shots metal scene). One transmitter is channel 27, which is dead in the data.

Our current paper is written; it uses an envelope (non-coherent) migration operator everywhere, reports wall A at 0.47 +- 0.06 m, calls B a candidate, and answers 1.3 and 3.2 negatively.

An independent referee re-implemented the whole chain from the raw `.dat` files (Python 3.13, numpy/scipy, separate code base, no access to our scripts) and filed a report. We have **8 hours** left before submission. I need your judgement on four things, then a writing task.

## What the referee confirmed (we keep)

- Array geometry, channel map, dead channel 27 (rms 24.6 vs 10230), baselines 7.0–39.6 cm, stage 5 cm, all group counts.
- Periodicity: autocorrelation 0.999 at lag 4000; packet-to-packet correlation 0.9989; block correlation 0.9996–0.9997 within a packet.
- Direct-wave channel coherence Γ ≈ 0.20–0.36.
- The 20 known walls are consistent with sqrt(b²+4d²); at 42 cm the far channel shows a −1 dB secondary peak at 7–9 samples vs 7.11 predicted — so the calibration really works.

## What it says is wrong (I need your physics ruling)

1. **Data model text is wrong.** Each packet is 8 channels × 16000 samples; three packets concatenated = 48000 samples/channel. Our §2.1 and abstract say "4000 samples". Our own code is right (`reshape(-1,8).T`, `NPOK=3`). Text also says "packet 0", code uses `packet=-1`.

2. **"No copy of the nominal LFM correlates with the data" is false.** With an **analytic (complex) reference** the matched filter gives a 250:1 peak-to-median main lobe, normalised correlation 0.70, main-lobe width 3–4 samples, and the lag moves monotonically with wall distance (42→62→121 cm gives offsets 16→22→35 samples). The referee's explanation: records are real, the delay carries a carrier phase exp(j2π fs τ), and fs·Ts = 1 makes that phase invariant to integer-sample shifts, so a **real** correlation gets weighted by cos(2π fs τ) and can vanish by bad luck. This is exactly the second-Nyquist folding we discuss in §2.2 — we mistook its consequence for "the data contains no chirp".

3. **Direct-wave arrival is not at lag 0 in all shots** (one wall group peaks at lag 3203, an empty-field group at 640). Our "3999 or 0 in every shot" is only true after per-shot re-zeroing; must be worded as such.

4. **Path-difference sentence contradicts itself**: 0.33 m is a one-way baseline difference; the two-way path difference is b²/(4d) ≈ 0.13 ns at 1 m — we state both 1.09 ns and 0.13 ns in the same sentence.

5. **Two incompatible biases** for the same quantity: §5.1 peak fit gives −5.03 cm (RMSE 0.68 cm), §5.2 migrated operator gives −11.38 cm (RMSE 1.64 cm). Difference 6.35 cm ≈ 0.42 ns, unexplained; abstract quotes 0.68 while the imaging chain uses 1.64.

6. **False precision**: every value in `notes/q25-rmse.json` is a multiple of 5 mm, i.e. the depth grid is 5 mm; 0.68 cm ≈ 1.4 grid steps, 1.64 cm ≈ 3.3. Reporting two significant figures is invented precision.

7. **Wall A position contradicts itself**: §8.2/Table 5/7 say 0.47 ± 0.06 m "established"; §9.1 says the strongest voxel is at y = 0.22 m "on the direct-wave leakage"; Table 10 says the 0.25–0.70 m band peak is 0.26 m, IQR 0.00, "direct-wave leakage, not a target". Numerically 0.26 m + 0.114 m offset = 0.37 m, outside 0.47 ± 0.06.

8. **Back wall B is very weak evidence**: the 1.23 m ridge also appears in the **empty-field** batch with 8.0 dB prominence (vs 3.6 dB in the wall scene); the referee's minimal explanation is instrument structure, i.e. B was not detected. Also "0.28 m from a comb tooth" has p ≈ 0.12 (comb period 0.6375 m, uniform phase), so it is not evidence.

9. **12 identical periods, we used 1–3.** Packet correlation 0.9989 → 29.5 dB per-sample SNR; coherently averaging 12 periods buys +10.8 dB. We use "packet 0" and throw that away.

## The referee's central criticism

We measure channel coherence 0.876, shot-to-shot phase 0.92–1.00 and a 7 ps (0.03 sample) delay residual — all of which say coherent processing is available — and then we process entirely non-coherently, citing fragility. Consequence: Problem 1.3 (metal plate ranging) is abandoned with an untested physical excuse, and 3.2 (metal cylinder + shovel) is answered "not resolved". The referee suspects "the target is invisible" is **our operator's fault, not the data's**.

## Questions (answer these first, briefly, no essay)

Q1. Do you accept the referee's reading in item 2 — that an analytic complex reference restores the nominal chirp, and that our "no correlation" claim was an artefact of real-valued correlation? If yes, state the correct 3-sentence physics we should put in §2.1/§2.2, and what we must delete.

Q2. Given 12 coherently reproducible periods, 63 channels, 0.876 channel coherence and 7 ps residuals, design the **minimal** coherent chain that could recover (a) the 20 metal-plate standoffs 48–99 cm and (b) the metal cylinder/shovel in the 27-shot scene. Be concrete: reference construction, range compression, calibration (complex, per channel, frequency dependent), direct-wave suppression in the complex domain, migration, what to average over (periods? shots? channels?), and the order of operations. Say which of these is likely to be the failure mode.

Q3. What should the paper now claim about A and B? Pick one defensible statement for each, with error bars consistent with a 5 mm depth grid, and say what evidence we must show to support it.

Q4. Priorities. We have 8 hours, a paper that is already 21 pages of body text, and two negative results to overturn. Rank: (a) coherent re-processing of 1.3 and 3.2, (b) template compliance (we are missing the Chinese pledge page and the control sheet, and our section names do not follow the template), (c) P0 text fixes, (d) 1.1 deliverables (frequency-response curves, before/after waveform+spectrum figure, 63-row delay table). What do we abandon if time runs out?

## Writing task (after Q1–Q4)

Then draft, in English, tight competition prose:
1. A replacement for §2.1 "File structure and the 64-channel mapping" — correct 8×16000/48000 numbers, correct zeroing caveat, correct path-difference arithmetic.
2. A replacement for the §2.2 passage on the nominal chirp: second-Nyquist folding, real vs analytic correlation, and the correct statement of what is measurable.
3. A 200-word revised Summary paragraph covering: calibration numbers, ranging accuracy, the coherent statement about A and B, and the metal-scene answer (use placeholders like `{{METAL_RANGE_RMSE}}` where we do not yet have a number — I will fill them).
Do not invent numbers; use `{{...}}` for anything we must measure.
