You are re-reviewing a GPR competition paper, round 2. Last round you graded 1.1/1.2/1.3 ANSWERED, 2.1 PARTIAL, 2.2 PARTIAL, 3.1 ANSWERED, 3.2 PARTIAL, and named three fixes plus one experiment. This reports what was done in response, then asks you to grade again and to attack the two remaining PARTIALs.

## Response to your three criticisms

**"target-scene contrast never exceeds wall-scene contrast" was numerically false.** Corrected. The text now lists the four boxes individually: metal 0.80, 1.38, 1.37, 0.99 dB against control 0.69, 1.80, 1.83, 1.38 dB, and says explicitly that the metal scene is higher at one position by 0.11 dB and lower at the other three, which is not detection.

**The 2 dB detection limit had no experimental basis.** Withdrawn and replaced by an amplitude sweep (`code/r13_limit.py`). Null = even-minus-odd period averages of the same metal shots, registered the same way as the real differential; its box contrast is 8.66 dB. Criterion: a level is "detected" when its box contrast exceeds 8.66 + 3 dB = 11.66 dB.
| injected level | contrast at (0.90,1.90,0.50) | detected | contrast at (0.60,1.20,0.50) | detected |
|---|---|---|---|---|
| 0 % (real data) | 4.85 dB | no | 3.78 dB | no |
| 2 % (-34 dB) | 12.43 dB | yes | 7.47 dB | no |
| 5 % (-26 dB) | 17.55 dB | yes | 15.42 dB | yes |
Amplitude is a fraction of each channel's own direct wave. The paper states this is an empirical limit conditional on the wall-scene control, not a statistically calibrated one, and that synthetic point-target recovery does not establish detectability of arbitrary extended objects.

**The gain direction (1.69 -> 2.81 against a predicted 1.70).** We tested your three candidates and now write the verdict as definition + interpretation: (i) a gain growing with depth must decrease a ratio defined on fixed depths, so a rise cannot be evidence of compensation; (ii) the gain multiplies the migrated image, so dividing it out at fixed depths IS a valid inverse there and gives 1.69 -> 1.47 against 1.73 predicted; (iii) the naive ratio compares peak VALUES at 1.30 and 1.35 m, and the deeper peak moves 5 cm under the monotone gain, which accounts for the apparent rise. Residual 1.47 vs 1.73 is 15 %, attributed to the 1.35 m peak sitting on the skirt of the near lobe. The claim of "improved back-wall visibility" is withdrawn.

## The experiment you proposed, done

Registered complex differential back-projection (`code/r12_diff.py`). Metal shot j and wall shot j+4 are at the same absolute scene x (wall stage starts 20 cm earlier). After per-channel direct-wave complex registration we subtract in the complex domain before migration, then apply the same coherent 3-D operator. Null: the even-period minus odd-period averages of the same metal shots, registered identically - two records that should be identical.
Results: the differential's strongest voxel is still on direct-wave leakage (y = 0) at 9.5x the volume median, while the null gives 10.0x. In the far search region the differential contrast is 17.6 dB against a 14.3 dB null; in the mid region 10.1 dB against 10.2 dB. So the residual of a genuine metal scene is no more structured than the residual of two repeats of the same scene. The paper's reading: the metal objects add energy but as extended clutter that this aperture cannot focus into a point, not as a compact return that is merely too weak.

## Everything else unchanged from the version you graded
- 20 known wall standoffs: RMSE 0.68 cm, correlation 0.9995, slope 1.016, offset -5.03 cm.
- 20 known metal-plate standoffs: RMSE 1.74 cm, correlation 0.9973, de-biased 1.08 cm, max 3.49 cm.
- Per-channel echo-delay residual 7 ps (0.03 samples), echo coherence 0.876.
- Injection: planes at 0.50/1.90 m recovered at 0.51/1.91 m (+1 cm), widths 28 and 35-38 cm.
- 12-period coherent averaging: 0 dB peak gain (periods already coherent at 0.99996).
- Wall answers: A NOT uniquely located (near lobe spanning corrected 0.37-0.41 m, no resolvable second face between 0.30 and 0.47 m); B NOT detected (the 1.23 m ridge has 8.13 dB significance in the empty field versus 3.61 dB in the wall scene).
- Suppression: direct wave 0.877 -> 0.348 (-8.0 dB), wall echo 0.625 -> 0.605 (-0.28 dB), signal-to-clutter 0.71 -> 1.76 (+7.8 dB).
- Zero point: -11.4 cm is an empirical correction; a synthetic echo never traverses the real cables, trigger and wall, so the injection test cannot prove the real-scene failure is a scene property.

## Questions
1. Re-grade all seven sub-problems, one line each, no praise. Say explicitly whether 3.2 has now moved from PARTIAL to ANSWERED or is still PARTIAL, and why.
2. 2.1 is still PARTIAL. Is there anything further a paper can legitimately do for 2.1 with this data, or is "the gain law is correct, its benefit is display-only, and the detection statistic is unchanged" the strongest available answer? If something is missing, name the measurement.
3. 2.2 is still PARTIAL. We report A as not uniquely located and B as not detected, with a same-batch differential (the only bias-free control available) that isolates a wall-specific lobe at 0.22-0.50 m. Is there a way to turn "not uniquely located" into an interval with a defensible statistical meaning, using only data we already have (33 wall shots, 27 metal shots, 10 empty-field groups, 20 known standoffs)? Give the concrete statistic if so.
4. One sentence: the weakest remaining claim, and the single highest-value change in the next four hours.

At most 700 words. Mark conjecture as conjecture.
