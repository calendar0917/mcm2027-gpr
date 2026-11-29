1. Round 2 grading

Based on the reported results, without independently inspecting the scripts or original competition rubric:

Sub-problem

	

Grade

	

Reason




1.1

	

ANSWERED

	

Known-standoff ranging errors are quantitatively established.




1.2

	

ANSWERED

	

Timing calibration and inter-channel coherence are quantified.




1.3

	

ANSWERED

	

Synthetic reconstruction accuracy, spatial resolution and averaging limitations are established.




2.1

	

PARTIAL

	

Gain implementation is explained, but physical compensation and improved detectability remain unverified.




2.2

	

PARTIAL

	

Neither requested wall position is uniquely established; the negative findings are defensible.




3.1

	

ANSWERED

	

Direct-wave suppression and wall-echo preservation are quantified separately.




3.2

	

ANSWERED

	

Moved from PARTIAL: registered differential imaging and amplitude injection now support a conditional negative detection result.

3.2 is ANSWERED as a detection investigation, not as a successful localization or an established failure mechanism. The experiment establishes failure to recover a convincing compact return. It does not distinguish extended scattering from insufficient amplitude, phase mismatch or subtraction residuals.

Moreover, 17.6 versus 14.3 dB is a positive 3.3 dB difference in the far region. Without a null distribution, you cannot claim statistical equivalence. Extended clutter remains a conjecture, and the injection results establish position-dependent recovery at the tested amplitudes, not a universal detection limit.

2. Sub-problem 2.1 — Gain compensation

You have nearly exhausted what this dataset can establish, but your proposed conclusion needs two qualifications:

The gain law is theoretically consistent, not experimentally validated. The remaining 15% discrepancy being caused by lobe overlap is conjecture.

Invertible post-migration gain adds no detection information. A consistently gain-normalized detection statistic is unchanged, although an unnormalized contrast statistic may change.

The missing measurement: repeated returns from the same calibrated reflector at multiple known depths through the same wall, with matched target-absent measurements. This would independently establish amplitude decay and depth-dependent signal-to-clutter ratio.

Unless the existing standoff measurements satisfy those conditions, additional processing cannot supply that evidence.

3. Sub-problem 2.2 — A statistically meaningful interval

Yes, for the location of the differential lobe, but not necessarily for the physical wall face.

Construct a simultaneous confidence set for the depth-profile maximum:

Use the 27 matched shot pairs, preserving absolute aperture coordinates.

Define a depth profile 
𝑃
(
𝑧
)
P(z) as the integrated differential-image energy within a fixed lateral search region.

Generate 2,000 fixed-design block-bootstrap replicates using centered repeat-measurement residuals, where available, preserving spatial and channel correlations. Repeat registration and migration.

Calculate the 95th percentile 
𝑞
.95
q
.95
	​

 of

𝑇
𝑏
=
max
⁡
𝑧
∣
𝑃
𝑏
∗
(
𝑧
)
−
𝑃
^
(
𝑧
)
∣
.
T
b
	​

=
z
max
	​

∣P
b
∗
	​

(z)−
P
^
(z)∣.

5. Report the following confidence set:

𝐶
.95
=
{
𝑧
:
𝑃
^
(
𝑧
)
≥
max
⁡
𝑢
𝑃
^
(
𝑢
)
−
2
𝑞
.95
}
.
C
.95
	​

={z:
P
^
(z)≥
u
max
	​

P
^
(u)−2q
.95
	​

}.

This retains every depth that cannot be excluded as the profile maximum by the simultaneous confidence band. Report its enclosing interval and any disconnected components.

Limitations:

Approximate 95% coverage requires a defensible residual and dependence model. If independent repeat residuals are insufficient, use leave-contiguous-block-out analysis and call the result an aperture-sensitivity interval, not a confidence interval.

Ten empty-field groups cannot independently establish a distribution-free 5% false-alarm threshold.

The 20 known standoffs can inform calibration uncertainty, but in-sample calibration residuals are not independent validation errors.

Same-batch subtraction reduces confounding; it does not guarantee absence of bias.

Do not simply relabel 0.22–0.50 m as a confidence interval. Even a statistically precise lobe maximum does not resolve two physically overlapping wall faces.

I would retain PARTIAL for 2.2 but replace qualitative ambiguity with this quantified localization uncertainty.

4. Four-hour priority

The weakest remaining claim is that extended scattering rather than insufficient compact-return amplitude explains metal non-detection; the highest-value change is to compute and report the differential-lobe localization uncertainty for A, with its statistical assumptions explicitly stated.