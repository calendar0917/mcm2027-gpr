Round 3. You are re-reviewing the same GPR competition paper. Last round you graded 1.1/1.2/1.3/3.1 ANSWERED and 2.1/2.2 PARTIAL, and said 3.2 had moved to ANSWERED. This reports the response to your three criticisms, then asks for a final grade and a freeze decision.

## Response

### 3.2 (you said: "17.6 vs 14.3 dB is a positive 3.3 dB difference; without a null distribution you cannot claim statistical equivalence; extended clutter remains a conjecture")
We removed the equivalence claim. The text now says: the far-region difference of +3.3 dB is a real excess of metal-specific energy, so we do not claim the differential is statistically equivalent to the null - with a single null realisation we cannot; what we claim is narrower, that no compact maximum appears and the excess is spread over the region. And explicitly: "that the excess is extended scattering rather than a weak compact return is a conjecture, not a demonstrated fact; distinguishing the two would need independent null realisations, which this data set does not contain." The detection limit is now stated as position-dependent (2 % of the direct wave at one position, 5 % at another), as empirical and conditional on the wall control, and explicitly not statistically calibrated; it is also stated that point-target recovery does not establish detectability of an extended object.

### 2.1 (you said: "the gain law is theoretically consistent, not experimentally validated; the 15 % gap being caused by lobe overlap is conjecture; invertible post-migration gain adds no detection information")
All three are now in the text verbatim in substance: the 15 % attribution is labelled a conjecture; the gain law is labelled theoretically consistent but not experimentally validated; and the paper states that validating it would need repeated returns from the same calibrated reflector at several known depths through the same wall with matched target-absent measurements, a configuration this data set does not contain. It also states that because the gain multiplies the migrated image it is invertible, so a gain-normalised statistic is unchanged and only an unnormalised display contrast changes. The earlier "improved back-wall visibility" claim is withdrawn.

### 2.2 (you proposed a block-bootstrap simultaneous confidence set)
Implemented. 27 registered metal-wall shot pairs, blocks of three consecutive shots, 2000 replicates with centred repeat residuals, estimator = summed per-shot differential plane-migration profile.
- point estimate of the differential-lobe maximum: 0.365 m apparent, 0.479 m after the +0.114 m zero point
- q.95 of max_z |P*_b(z) - P_hat(z)| = 0.239 of the peak
- simultaneous set C.95 = {z : P_hat(z) >= max P_hat - 2 q.95} spans 0.12-0.675 m apparent (0.23-0.79 m corrected), with one dominant component 0.12-0.60 m plus two isolated points at 0.63 and 0.67 m
- leave-three-consecutive-shots-out peak range: 0.365-0.400 m apparent, i.e. 0.479-0.514 m corrected
The paper reports the second as the localisation uncertainty and the first as the reason A is called "not uniquely located", and states that neither is a confidence interval in the strict sense because independent repeat residuals are limited.

## Unchanged facts you already have
- 20 wall standoffs RMSE 0.68 cm; 20 metal-plate standoffs RMSE 1.74 cm; per-channel delay residual 7 ps; injection +1 cm with 28-38 cm widths; 12-period averaging 0 dB gain; suppression -8.0 dB direct / -0.28 dB echo / +7.8 dB SCR; B not detected (empty-field significance 8.13 dB vs 3.61 dB in the wall scene).

## Questions
1. Final grade for each of the seven sub-problems, one line each. Be willing to keep PARTIAL; do not upgrade out of politeness.
2. For 2.2: is the pair (aperture-sensitivity interval 0.479-0.514 m, simultaneous set 0.23-0.79 m) the right way to present this, or does reporting two intervals of very different width invite a judge to mistrust the narrower one? Say which single number or interval you would print in the abstract.
3. Is the paper now internally consistent enough to freeze, or is there a remaining contradiction you can see from the numbers given above? Name it if so.
4. One sentence: the single change still worth making in the next three hours.

At most 600 words. Conjecture must be marked.
