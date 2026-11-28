You are reviewing a GPR (ground-penetrating radar) analysis for a modelling competition. Answer as a signal-processing referee. I give four facts and ask three questions. Do not re-derive the whole chain; concentrate on the three questions.

## FACT 1 — geometry corrected to xOz, verified at 7 ps

Array: one transmitter, 63 receivers, 8 rows x 16 staggered columns of Vivaldi antennas.
Rows 1..8 at z = 75.5, 68.5, ..., 26.5 cm. Odd rows occupy odd columns, even rows even columns, column pitch 3.5 cm, in-row pitch 7 cm, so row r has its 8 antennas at x = 0,7,...,49 cm (odd r) or 3.5,10.5,...,52.5 cm (even r). The array translates along +x by 5 cm per shot and faces +y (the yOz reading of the problem statement is geometrically impossible because it would require the array to move along its own normal through the wall).
Transmitter = "8th column of the 4th row" = channel 27, which is a dead channel in the data (rms 26.5 vs 1.1e4 for the loudest channel). It sits at (x,z) = (24.5, 54.5) cm.

Evidence for xOz and for the channel map:
- Within one row, the lag of a strong echo varies with the square of the in-plane transmitter-receiver distance dx (predicted slope for xOz 2.62 ns/m^2, for yOz 1.31 ns/m^2); the measured slope on dx^2 is 4.05 +- 13.0 and on dz^2 is -0.011 +- 0.030, i.e. the dependence is on dx, not on dz.
- Per-channel echo-path delay residual, measured on 20 groups of known distance by FFT-oversampled cross-correlation inside the echo window: common offset 0.00 samples, cross-channel spread 0.03 samples = 7 ps, repeatability 0.03 samples over the 20 groups, echo coherence |sum|/sum|.| = 0.876. So the 64 channels agree with the plane-mirror delay sqrt(b_i^2+4y^2)/c to 7 ps with no free parameters.
- Known-truth wall control, 20 groups, standoff 42-121 cm, envelope plane migration: recovered = 1.026 (+-0.017) * true - 13.29 (+-1.30) cm, correlation 0.9995, residual scatter 1.54 cm, post-fit residual offset 0.00 +- 0.36 cm. A separate synthetic-injection test on real empty-field data recovers planes injected at 0.50 and 1.90 m at 0.51 and 1.91 m (+1 cm), both -3 dB widths 28-38 cm.

## FACT 2 — under xOz this operator's discrimination is 1.5 cm, not 15 cm

The compressed pulse is 1 ns = 15 cm two-way, but because the operator averages 63 channels and 33 shots over a plane model, a *shift* of a stage-invariant ridge is reproducible to 1.5 cm (that is the 1.54 cm residual above). Widths are much less reliable: the -3 dB width of a peak measured on a sloped skirt moves by tens of cm.

## FACT 3 — the metal scene

27 shots, 5 cm stage, same room and session as the wall scene. Result: no laterally localised target is resolved. The per-shot argmax stays at x = 32-35 cm in the ARRAY frame (it follows the illuminated aperture, not a target); the 63-channel stacked image in the 0.95-1.15 m band varies only 0.75 to 1.00 over the full 130 cm of travel. Two narrow flat features appear in the far band: 1.87 m apparent in 87 of 161 columns and 1.60-1.65 m in the rest. Positive control: a synthetic point target injected at scene (x=60 cm, y=100 cm) into the 27 real records is recovered at 60.0 +- 8.1 cm, slope against stage 0.058 (correct 0), intercept 56.2 cm; a negative control that double-counts the stage moves the peak to 95 cm (error >= 35 cm).

## FACT 4 — cross-shot coherence, three bands, measured

Wall scene, 33 shots. Complex plane profile P_j(y) per shot; coherent stack S = mean_j P_j; incoherent mean I = mean_j |P_j|.

| band | floor single | floor 33 | peak single | peak 33 | gain floor dB | gain peak dB | phasor |
|---|---|---|---|---|---|---|---|
| A: 0.36-0.51 m | 2.20 | 2.42 | 3.52 | 3.17 | +0.84 | -0.90 | 0.93 |
| B: 1.15-1.35 m | 4.37 | 4.42 | 6.23 | 6.20 | +0.10 | -0.03 | 1.00 |
| control 0.28-0.32 m | 3.37 | 3.20 | 4.06 | 3.53 | -0.47 | -1.21 | 0.92 |

Control for the metric itself: a plane injected at 1.90 m into the same 33 shots with a FIXED phase keeps its peak (peak gain 0.0 dB); the same plane with an independent random phase per shot loses 18.9 dB. sqrt(33) would be 15 dB.

Current interpretation: the gain is ~0 dB everywhere including the direct-wave control because the profile is indexed by apparent depth and a plane parallel to the scan axis has a stage-invariant apparent depth, so there is nothing random to average down; the shots are identical, not incoherent (phasor 0.92-1.00). Therefore this test does not promote or demote either ridge.

Also relevant: the wall scene minus metal scene differential is +6.0..+6.9 units in 0.25-0.50 m (the only wall-specific feature: call it front wall A, at 0.36 m apparent) and -5.2..-6.9 units at 1.15-1.25 m (the ridge is weaker in the wall scene). A two-parameter model P_wall = g*P_metal + Q_A with g = 0.59 (least squares over 1.10-1.40 m) and Q_A fixed at 0.30 m reproduces the ridge height to 0.4 dB and the near lobe to 0.4 units, i.e. it reproduces both differentials without any second wall; it does not reproduce the 40 % width increase (37 -> 52 cm) or the one-sample (3.75 cm) depth shift of the ridge.

## QUESTIONS

(a) Under xOz with 1.5 cm depth discrimination, what OTHER observable, computable from these data, could separate a genuine second wall from (i) coherent cancellation of the front-wall return and (ii) an illumination/aperture structure? Name the quantity, give its expected value under each hypothesis, and say what data it needs. Prefer quantities already computable from 33 wall shots + 27 metal shots + 10 empty-field groups + 20 known-distance groups.

(b) The 33-shot coherent gain comes out ~0 dB in every band, including the direct-wave control, with phasor ~1. Do not tell me the test is fine; tell me how to redesign it so that it actually separates a stage-invariant real reflector from a stage-invariant instrument structure. Is there a variant (e.g. differencing adjacent stage positions in the complex domain before stacking, or using the stage-dependent part only) that has discriminating power here, and what exactly should it be compared against?

(c) Can the two-parameter counter-model P_wall = g*P_metal + Q_A be excluded on these data? Give a COMPUTABLE criterion, not a discussion: a statistic, its null distribution or a threshold, and the numbers you would need. If it cannot be excluded, say so plainly.

Answer in at most 900 words, with formulas where they help, and mark explicitly which statements are conjectures rather than consequences of the numbers above.
