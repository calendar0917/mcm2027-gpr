You are a modelling-competition judge re-reviewing a GPR (ground-penetrating radar) paper after a revision round. Your previous review graded 1.1 ANSWERED, 1.2 PARTIAL, 1.3 ANSWERED, 2.1 PARTIAL, 2.2 PARTIAL, 3.1 DODGED, 3.2 PARTIAL, and asked for three concrete changes. This message reports what was done, with the new numbers, and asks you to grade each sub-problem again and name the next most valuable change. Be blunt; do not praise.

## What the three requested changes produced

### (1) Unified depth-coordinate table (was: 2.2 says no wall feature beyond 0.55 m, 3.1 reports bands at 1.26 and 1.70 m)
One table now lists every feature with raw depth / +0.114 m zero point / corrected depth / empty-field significance / wall-scene significance / verdict:

| feature, estimator | raw (m) | corrected (m) | empty-field sig | wall sig | verdict |
|---|---|---|---|---|---|
| near lobe, 2-D differential | 0.30 | 0.414 | 3.12 dB | 7.85 dB | wall-specific, A not uniquely located |
| near band, 3-D volume | 0.20-0.42 | 0.31-0.53 | - | 1.09 dB | same volume feature |
| 1.23 m ridge, 2-D | 1.27 | 1.384 | 8.13 dB | 3.61 dB | not detected, stronger with no wall |
| 1.26 m band, 3-D | 1.26 | 1.374 | - | - | SAME ridge, different estimator |
| 1.70 m band, 3-D | 1.70 | 1.814 | - | - | shoulder, IQR 0.12 m |

The explanation is that the 3-D 1.26 m band is the same 1.23 m ridge seen by a different estimator, and the 1.70 m band is its shoulder with a 0.12 m interquartile spread; so the two problems no longer disagree, and neither 3-D band is independent evidence for a wall.

### (2) 3-D result (was: DODGED, "two scalar depth bands")
We now give XY, XZ and YZ maximum-intensity projections of both volumes on ONE common 40 dB scale, candidate coordinates, localisation widths, contrast and a detection limit:

| scene | box x=0.40 | x=0.70 | x=1.00 | x=1.25 | 99.9th pct |
|---|---|---|---|---|---|
| wall (control) | 0.69 dB | 1.80 dB | 1.83 dB | 1.38 dB | -0.18 dB |
| metal (target) | 0.80 dB | 1.38 dB | 1.37 dB | 0.99 dB | -0.10 dB |

Boxes are at y_a = 1.80 m, z = 0.50 m. Strongest connected cavity outside the direct-wave band: wall (0.95, 0.30, 0.53) m -> corrected 0.41 m; metal (0.88, 1.19, 0.50) m -> corrected 1.30 m. Per-column far-band peaks move with the stage (slopes -0.63, +0.08, -0.60 in three bands).

Conclusion written: the cylinder and the shovel are reported SEPARATELY, both as not localised; the target-scene contrast is no larger than the wall-only control at any candidate position, so no object is declared detected, and the quantitative limit is stated: under this operator a target needs more than about 2 dB local contrast to be distinguishable from the wall-only scene.

### (3a) Direct-wave suppression (was: 3.8 dB, no echo-preservation baseline)
Recomputed over all twenty known wall groups with the same complex least-squares projection against the empty-field template:
- direct wave 0.877 -> 0.348, i.e. -8.0 dB
- wall echo (geometric window) 0.625 -> 0.605, i.e. -0.28 dB
- signal-to-clutter ratio 0.71 -> 1.76, i.e. +7.8 dB
The old 3.8 dB was a single group in a narrower window; it is replaced.

### (3b) Range-gain (was: measured 2.81 vs predicted 1.70, direction suspicious)
We computed both definitions. For the two fixed peaks the raw ratio is 1.69 ungained; after dividing the applied gain out it is 1.47, against 1.73 predicted. The apparent rise to 2.81 comes from comparing different columns, because the deeper peak moves from 1.30 to 1.35 m when the monotone gain is applied. The paper now says: the gain law behaves as predicted, and the earlier "improvement" was a peak-selection artefact of an inconsistently defined ratio.

### (3c) Over-claiming
- Precision vocabulary is now explicit in three places: 5 mm is the search-grid spacing, the empirical localisation scatter is about one grid step, and 11.4 cm is a systematic bias, not an uncertainty.
- The +1 cm synthetic bias and the -11.38 cm measured migration bias are NOT reconciled. The text now says: the operator's own bias is +1 cm; the -11.4 cm is not the operator, but a synthetic echo never traverses the real cables, trigger and wall, so the injection test cannot prove that the real-scene failure is a scene property rather than an operator defect; the physical origin of the zero point is left unresolved.

## Facts you should use
- 20 known wall standoffs (42-121 cm): RMSE 0.68 cm, correlation 0.9995, slope 1.016, offset -5.03 cm.
- 20 known metal-plate standoffs (48-99 cm), reprocessed coherently: RMSE 1.74 cm, correlation 0.9973, de-biased 1.08 cm, max error 3.49 cm.
- Per-channel echo-delay residual on 20 known distances: 7 ps (0.03 samples), echo coherence 0.876.
- Synthetic injection into real empty-field data: planes at 0.50 and 1.90 m recovered at 0.51 and 1.91 m (+1 cm), -3 dB widths 28 and 35-38 cm.
- Coherent 3-D operator injection self-test: four zero-noise points recovered with 0.0 cm error on every axis; a target injected into a real record recovered exactly.
- 12-period coherent averaging gives 0 dB peak gain, because the periods are already coherent to 1e-4 (inter-period correlation 0.99996); the record floor is ~50 dB below the compressed peak.
- Inter-channel coherence inside the two wall candidate bands is 0.20 and 0.10, against 0.876 on a known wall echo.

## Current answers
- 2.2: A reported as NOT uniquely located (near lobe spanning corrected 0.37-0.41 m, no resolvable second face between 0.30 and 0.47 m); B NOT detected (the 1.23 m ridge is strongest in the empty field, 8.1 dB).
- 3.1: no wall resolved in 3-D; the volume reproduces the same two features as 2-D.
- 3.2: neither metal object localised; detection limit given.

## Questions
1. Grade each sub-problem again: ANSWERED / PARTIAL / DODGED, one line each, no praise.
2. Given that four independent operators (incoherent envelope, coherent phase-preserving, 12-period averaged, and a point-focus 3-D back-projection that passes injection tests) all fail to localise the metal objects, is "not localised, with a stated detection limit" now a defensible answer to 3.2, or is there one more cheap experiment that could still recover a position? Name it concretely if so.
3. The paper's weakest remaining claim, in one sentence. Then the single change with the best score-per-hour for the remaining six hours.

Answer in at most 800 words. Mark conjectures as conjectures.
