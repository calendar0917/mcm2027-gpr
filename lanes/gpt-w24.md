You are an MCM/ICM judge (SIAM-style, applied-mathematics emphasis). Below is the summary sheet of a paper for a GPR problem: 64-element staggered Vivaldi array, one transmitter and 63 receivers, real LFM 0.3-1.7 GHz sampled at 4 GHz in the second Nyquist zone, 12 identical periods per record. Sub-problems: 1.1 channel calibration, 1.2 direct-wave suppression, 1.3 range a metal plate or a wall at known standoffs, 2.1 range-dependent gain, 2.2 2-D section of a wall scene (front wall A, back wall B), 3.1 3-D image of that wall scene, 3.2 3-D image of a metal cylinder and a metal shovel.

Judge it on the summary alone, the way a first-round judge will.

Return, in this order, and nothing else:

1. For each of the seven sub-problems: does the summary answer it, with a number and a validation, or does it dodge? One line each, verdict word first (ANSWERED / PARTIAL / DODGED).
2. The five weakest points, ranked by how much score they cost.
3. What a judge would look for and not find here.
4. Three concrete changes that would most raise the score, each doable in under two hours, each stated as an instruction.
5. One sentence: what is the strongest single thing in this summary.

Be blunt. No praise padding, no restating the text.

=== SUMMARY ===

We process a 64-channel LFM/FMCW ground-penetrating-radar data set acquired with one transmitter and 63 receivers on a staggered 8 x 16 Vivaldi array. Each file holds three packets of 8 channels x 16000 samples, so a group gives 64 channels of 48000 samples at fs = 4 GHz: 12 complete 1 µs LFM/FMCW periods. Adjacent periods correlate at 0.99996 and are coherently averaged. The digital band is 0.3-1.7 GHz with the physical 2.3-3.7 GHz band folded into the second Nyquist zone, and the transmitter is channel 27, identified by a dead-channel test (rms 26.5 against 1.1×104).

For Problem 1.1 we estimate a per-channel delay, gain and residual phase by a frequency-weighted least-squares fit against reference channel 36 on the empty-field records, and apply it as an explicit multiplicative correction in the complex frequency domain. The delays repeat to 26.7 ps and the gains to 0.15 dB, and the delays follow the array geometry (slope 1.04 against a theoretical 1.00). Calibration raises the direct-wave inter-channel coherence from 0.276 to 0.508 and the 63-channel coherent gain from 25.6 to 31.1 dB against a 36.0 dB ceiling. For Problem 1.2 a channel-domain least-squares template subtraction reduces the direct wave from 0.555 to 0.359 (3.8 dB) while keeping the wall echo at -9.3 dB. For Problem 1.3 the twenty known wall standoffs (42-121 cm) are ranged with 0.68 cm RMSE and 0.9995 correlation. The metal-plate batch is ranged separately in Section 8 with 1.7 cm RMSE, so both targets of Problem 1.3 are answered.

For Problem 2.1 a gain (max(y, y0)/y0)α with α = 0.79 spans 1.26 to 5.51 between 0.4 and 2.6 m and raises the front-to-back peak ratio from 1.69 to 2.81 against a predicted 1.70. Before imaging we inject a synthetic plane into real empty-field data: a plane at 0.50 m is recovered at 0.51 m and one at 1.90 m at 1.91 m, with -3 dB widths of 28 and 35-38 cm and both peaks separable, which excludes a factor-of-two depth error and fixes the operator bias at +1 cm. Independently, the per-channel echo-path delay residual measured on the twenty known distances is 7 ps with 0.876 echo coherence: the 64 channels are already aligned, validating the array geometry and the operator. The migration bias is a constant -11.38 cm with a 1.64 cm spread, i.e. a 1.64 cm de-biased RMSE, and it is traced to a 0.76 ns delay zero rather than to c/2B.

For Problem 2.2 the 33 wall shots are imaged on a 5 cm grid. In absolute units (sum of 63 channel envelopes, direct wave = 1 per channel) the wall scene adds +6.0 to +6.9 units between 0.22 and 0.50 m relative to the metal scene and nothing beyond 0.55 m. With the measured +11.4 cm zero point the feature lies at 0.37-0.41 m apparent-corrected, but the near-field lobe is a single monotone structure with no second maximum: we therefore report front wall A as not uniquely located, with the feature confined to 0.37-0.41 m rather than pinned to one surface. The back wall B was not detected: the 1.23 m ridge appears in the metal scene and in the empty field with higher significance (4.9 and 8.1 dB) than in the wall scene (3.6 dB), so it is a scene-independent instrument structure rather than a wall. The inter-channel coherence inside the two bands is 0.20 and 0.10 against 0.876 for a known wall echo, so even the A position is an estimate of a feature, not a confirmed surface; the 5 mm estimator grid limits all of these depths to about one grid step.

For Problem 3 a full 63-channel three-dimensional back-projection reproduces the two wall bands (1.26 ± 0.04 m and 1.70 ± 0.12 m apparent). For Problem 3.2 we report that no laterally localised metal target is resolved: the metal scene adds a stage-invariant response at 1.87 m apparent and a second flat feature at 1.60-1.65 m, but the per-shot peak follows the illuminated aperture rather than a target, and a synthetic point target imaged through the same chain is recovered at 60.0 ± 8.1 cm against an injected 60 cm, which places the failure in the scene rather than in the operator. The height coordinate is unresolved to ± 20 cm by this aperture.

Keywords: ground-penetrating radar; staggered array; channel calibration; direct-wave suppression; envelope back-projection; synthetic injection; negative results.

Contents