Yes. The reported analytic matched-filter results are strong evidence against your original claim. A normalized correlation of 0.70 is particularly encouraging: under the usual normalization, correlating a real sinusoidal signal with its complex analytic reference has an ideal correlation close to 
1
/
2
=
0.707
1/
2
	​

=0.707.

The correct three-sentence physics for §2.1/§2.2 is:

Sampling the 2.3–3.7 GHz second-Nyquist-zone waveform at 4 GHz folds its spectrum into the digital band of 0.3–1.7 GHz with spectral inversion. For a propagation delay 
𝜏
τ, the positive-frequency digital analytic signal acquires an additional phase factor 
exp
⁡
(
𝑗
2
𝜋
𝑓
𝑠
𝜏
)
exp(j2πf
s
	​

τ), which can attenuate or nearly cancel the peak of a real-valued matched filter. Complex matched filtering retains both quadratures, allowing delay estimation from the correlation magnitude while preserving phase information for coherent imaging.

Delete the following claims:

No copy of the nominal LFM correlates with the recorded data.

The transmitted chirp cannot be recovered or used for matched filtering.

Coherent processing is inherently unavailable because the recorded data are real.

Any explanation of the negative metal-target results that relies on these premises.

One qualification: the analytic correlation establishes the presence of the nominal chirp structure and its usefulness for delay estimation. It does not, by itself, establish absolute phase calibration or guarantee successful coherent imaging.

Q2. Minimal coherent processing chain

Do not rewrite the entire pipeline. Retain the validated geometry, data loader and channel map. Replace the signal compression, calibration and migration kernels.

48,000 samples per channel

12 periods × 4,000 samples
Period alignment and coherent averaging
Analytic matched filtering
Shot synchronization and complex channel calibration
Complex background subtraction

1.3: Plate

Coherent planar range search

3.2: Metal scene

Coherent 3-D backprojection

Magnitude or intensity calculated last

Step 1. Average all 12 periods

Reshape each complete acquisition to 
64
×
12
×
4000
64×12×4000, following your validated channel ordering. Exclude channel 27 and verify period alignment before averaging:

𝑥
ˉ
𝑠
,
𝑐
[
𝑛
]
=
1
12
∑
𝑝
=
1
12
𝑥
𝑠
,
𝑐
,
𝑝
[
𝑛
]
.
x
ˉ
s,c
	​

[n]=
12
1
	​

p=1
∑
12
	​

x
s,c,p
	​

[n].

The correlation of 0.9989 implies approximately 29.5 dB SNR under an independent additive-noise model. Averaging all 12 periods should provide up to 10.8 dB improvement relative to one period, or 6 dB relative to three periods.

This does not remove repeatable instrumental clutter. Measure the actual improvement.

Step 2. Construct the analytic reference and compress

For a digital upward sweep, construct the nominal reference

𝑞
[
𝑛
]
=
exp
⁡
[
𝑗
2
𝜋
(
𝑓
0
𝑡
𝑛
+
𝐾
2
𝑡
𝑛
2
)
]
,
q[n]=exp[j2π(f
0
	​

t
n
	​

+
2
K
	​

t
n
2
	​

)],

where

𝑓
0
=
0.3
 
G
H
z
,
𝐾
=
1.4
 
G
H
z
1
 
𝜇
s
,
𝑡
𝑛
=
𝑛
/
𝑓
𝑠
.
f
0
	​

=0.3 GHz,K=
1 μs
1.4 GHz
	​

,t
n
	​

=n/f
s
	​

.

Use the actual sweep direction and endpoint convention.

Apply circular FFT correlation over one period:

𝑀
𝑠
,
𝑐
(
𝑓
)
=
𝑋
𝑠
,
𝑐
(
𝑓
)
𝑄
∗
(
𝑓
)
.
M
s,c
	​

(f)=X
s,c
	​

(f)Q
∗
(f).

Retain the complex result and positive digital frequencies within the occupied band. Use a mild spectral taper if sidelobes are problematic.

The nominal reference is already independently validated. Do not spend an hour trying to estimate a better chirp unless this version fails reproduction.

Step 3. Calibrate complex channel responses

Use the empty-field direct wave to estimate the common trigger offset of each acquisition, and align all channels to a consistent time origin. Preserve the physical baseline delays and all applied phase corrections.

Estimate a complex response for each receiver:

𝐻
𝑐
(
𝑓
)
=
𝐴
𝑐
(
𝑓
)
𝑒
𝑗
𝜙
𝑐
(
𝑓
)
.
H
c
	​

(f)=A
c
	​

(f)e
jϕ
c
	​

(f)
.

The existing delay calibration supplies a starting phase slope. Estimate the remaining amplitude and phase response from geometrically aligned, gated calibration returns.

For example, a regularized relative calibration is

𝑀
~
𝑠
,
𝑐
(
𝑓
)
=
𝑀
𝑠
,
𝑐
(
𝑓
)
𝐻
𝑐
∗
(
𝑓
)
∣
𝐻
𝑐
(
𝑓
)
∣
2
+
𝜖
.
M
s,c
	​

(f)=M
s,c
	​

(f)
∣H
c
	​

(f)∣
2
+ϵ
H
c
∗
	​

(f)
	​

.

Use smooth frequency-dependent estimates and avoid inverting spectral nulls. Direct coupling is not necessarily an accurate model of the antenna response to target reflections; validate the resulting calibration on held-out known-wall acquisitions.

Your 7 ps delay residual corresponds to only about 9° of phase at 3.7 GHz. This supports testing coherence, although it does not bound all sources of phase error.

Step 4. Suppress the direct wave in the complex domain

Use an aligned, channel-specific empty-field template 
𝐷
𝑐
(
𝑓
)
D
c
	​

(f):

𝑅
𝑠
,
𝑐
(
𝑓
)
=
𝑀
~
𝑠
,
𝑐
(
𝑓
)
−
𝛼
𝑠
,
𝑐
𝐷
𝑐
(
𝑓
)
.
R
s,c
	​

(f)=
M
s,c
	​

(f)−α
s,c
	​

D
c
	​

(f).

Fit the complex scalar 
𝛼
𝑠
,
𝑐
α
s,c
	​

 using only a direct-wave-dominated delay window, rather than the complete trace. Use the same calibration and phase convention for the template and scene.

Avoid subtracting the mean over all shots as your primary suppression method. A stationary wall may itself be nearly invariant over the aperture and consequently be removed.

Likewise, the low direct-wave interchannel coherence of 0.20–0.36 argues against using a single common template for all 63 channels.

Step 5. Implement physically correct coherent migration

This is the most important technical detail: summing complex compressed traces is not sufficient by itself. You must account for the second-Nyquist-zone phase.

For the positive digital-frequency convention above,

𝑓
R
F
=
𝑓
𝑠
−
𝑓
.
f
RF
	​

=f
s
	​

−f.

The folded spectrum of a delayed point return has the propagation factor

exp
⁡
 ⁣
[
𝑗
2
𝜋
(
𝑓
𝑠
−
𝑓
)
𝜏
]
.
exp[j2π(f
s
	​

−f)τ].

Consequently, the coherent backprojection operator is

𝐼
(
𝑟
)
=
∣
∑
𝑠
,
𝑐
,
𝑓
𝑤
𝑠
,
𝑐
,
𝑓
𝑅
𝑠
,
𝑐
(
𝑓
)
𝑒
−
𝑗
2
𝜋
(
𝑓
𝑠
−
𝑓
)
𝜏
𝑠
,
𝑐
(
𝑟
)
∣
I(r)=
	​

s,c,f
∑
	​

w
s,c,f
	​

R
s,c
	​

(f)e
−j2π(f
s
	​

−f)τ
s,c
	​

(r)
	​

	​


with the exact bistatic delay

𝜏
𝑠
,
𝑐
(
𝑟
)
=
∥
𝑟
−
𝑟
T
x
,
𝑠
∥
+
∥
𝑟
−
𝑟
R
x
,
𝑠
,
𝑐
∥
𝑣
.
τ
s,c
	​

(r)=
v
∥r−r
Tx,s
	​

∥+∥r−r
Rx,s,c
	​

∥
	​

.

Use 
𝑣
=
𝑐
0
v=c
0
	​

 for propagation in air. Use an appropriate propagation model for paths through dielectric walls or ground.

This is the standard near-field coherent backprojection principle, with the phase sign adapted to your folded digital-frequency representation. 
PubMed Central (PMC)
+1

Fast implementation: compute the complex compressed trace 
𝑧
𝑠
,
𝑐
(
𝑡
)
=
IFFT
⁡
(
𝑅
𝑠
,
𝑐
)
z
s,c
	​

(t)=IFFT(R
s,c
	​

) once, interpolate it at each predicted delay, and apply the folding-phase correction:

𝐼
(
𝑟
)
=
∣
∑
𝑠
,
𝑐
𝑤
𝑠
,
𝑐
 
𝑧
𝑠
,
𝑐
(
𝜏
𝑠
,
𝑐
)
𝑒
−
𝑗
2
𝜋
𝑓
𝑠
𝜏
𝑠
,
𝑐
∣
.
I(r)=
	​

s,c
∑
	​

w
s,c
	​

z
s,c
	​

(τ
s,c
	​

)e
−j2πf
s
	​

τ
s,c
	​

	​

.

This expression assumes that the complex traces have been calibrated to a common propagation-delay origin. If you retain channel-specific reference origins, incorporate their delays and phases consistently.

Use fractional-delay interpolation, preferably with 8–16× FFT oversampling. Nearest-sample lookup is inadequate for coherent focusing.

Step 6. Apply the chain separately to the two metal experiments
	

1.3: Metal plate

	

3.2: Cylinder and shovel




Forward model

	

Planar specular reflection

	

Bistatic point scattering




Predicted path

	

𝑏
𝑐
2
+
4
𝑑
2
b
c
2
	​

+4d
2
	​


	

Tx–voxel–Rx distance




Search

	

1-D depth, 5 mm grid

	

Coarse 3-D volume, followed by local refinement




Coherent sum

	

63 receivers

	

63 receivers × 27 shots




Calibration

	

Known-wall data, independent of test standoffs

	

Same frozen calibration




Validation

	

RMSE, bias, successful ranging count

	

Spatial localization, subaperture stability, background rejection

For the 20 plate standoffs, calculate

𝑑
^
𝑖
=
arg
⁡
max
⁡
𝑑
𝐼
𝑖
(
𝑑
)
.
d
^
i
	​

=arg
d
max
	​

I
i
	​

(d).

Use the same physically plausible search interval for all measurements, not narrow windows centered on their individual known distances. Otherwise, the apparent ranging accuracy is contaminated by ground truth.

For the 27-shot metal scene, first reconstruct at approximately 2 cm voxel spacing, then refine credible target regions to 5 mm. Compare the resulting components with the empty-field reconstruction and with independent shot and receiver subsets.

For the range-dependent gain task, apply a bounded, real-valued gain after direct-wave suppression. Keep the gain fixed across comparison runs.

What should be averaged?

Dimension

	

Treatment




12 identical periods

	

Coherently average immediately




Three packets

	

Include all aligned periods




63 receivers

	

Sum coherently after geometry and phase compensation




27 or 33 translated shots

	

Sum coherently during migration




Independent target standoffs

	

Never average together




Complex magnitude

	

Calculate only after the coherent sum

Which failure mode is most likely?

My ranking of hypotheses to test is:

Incorrect matched-filter quadrature handling and missing folding-phase compensation.

Inadequate channel-dependent complex calibration or trigger synchronization.

Residual direct-wave leakage dominating weak target reflections.

Genuine limitations of aperture sampling, target scattering, bandwidth and SNR.

The first three are processing deficiencies that can be tested tonight. The fourth remains physically plausible, particularly for distinguishing the shapes of the cylinder and shovel.

Run three controlled versions with otherwise identical settings:

A

Original envelope migration

B

Analytic compression + envelope migration

C

Same calibrated complex data as B + coherent migration with folding-phase correction

This is a high-value experiment because it distinguishes the benefit of recovering the nominal chirp from the additional benefit of coherent focusing.

Do 1.3 before 3.2. A one-dimensional plate-range search is a much cheaper diagnostic of the calibration and phase model than a complete 3-D reconstruction.

Q3. What should the paper now claim about walls A and B?

Based on the evidence currently available, I would downgrade both claims.

Wall

	

Defensible conclusion

	

Depth estimate




A

	

Not uniquely localized in the current reconstruction

	

Not established




B

	

Not detected above the instrumental background

	

Not established

Wall A

Use this statement:

The reconstruction contains near-range energy that may include a contribution from wall A; however, direct-wave leakage prevents an unambiguous determination of its position.

Withdraw 
0.47
±
0.06
0.47±0.06 m as an established measurement. Your strongest voxel, restricted-band maximum and reported calibrated position are inconsistent.

Current wall A localization inconsistency
Raw peaks
Offset-corrected band peak
Reported estimate
The offset-corrected peak is approximately 0.374 m, outside the reported 0.41–0.53 m interval. This is an inconsistency diagnostic, not a revised target location.

To reinstate a numerical estimate for A, show a coherent depth profile, the corresponding empty-field profile on the same intensity scale, and depth stability across receiver and shot subsets.

Wall B

Use this statement:

Wall B could not be reliably detected. The candidate ridge near 1.23 m also occurs in the empty-field acquisition, preventing its attribution to a physical reflector.

Prominence of the candidate B ridge
Reported measurements, dB

Wall scene

3.6

Empty field

8.0

The candidate feature has greater prominence in the target-free acquisition.

The instrumental explanation is currently more economical than the target explanation. Delete the comb-tooth argument: 
𝑝
≈
0.12
p≈0.12 is not persuasive evidence.

To claim detection of B, require a new, background-rejected coherent ridge, stable across aperture subsets and consistent with the expected A–B separation after accounting for propagation velocity. The known 35 cm separation must not itself be treated as independent evidence of detection.

Precision and the two calibration biases

The referee is correct that the two bias corrections cannot be used interchangeably. However, different estimators can legitimately have different biases.

Estimator

	

Reported bias

	

Sensibly rounded RMSE




Peak fitting

	

−5.03 cm

	

0.7 cm




Envelope migration

	

−11.38 cm

	

1.6 cm

These are estimator-specific calibration results, not interchangeable estimates of a universal hardware delay. Refit the bias for the coherent operator and validate it on held-out calibration measurements.

Also distinguish depth sampling from physical range resolution:

Δ
𝑑
g
r
i
d
=
5
 
m
m
,
Δd
grid
	​

=5 mm,
Δ
𝑑
r
e
s
o
l
u
t
i
o
n
≈
𝑐
0
2
𝐵
≈
10.7
 
c
m
.
Δd
resolution
	​

≈
2B
c
0
	​

	​

≈10.7 cm.

High-SNR localization can be substantially finer than nominal range resolution. Furthermore, RMSE calculated across multiple grid-quantized measurements need not itself be a multiple of 5 mm. Nevertheless, excessive reporting precision should be avoided.

Report individual depth estimates and uncertainty bounds on the 5 mm grid, with uncertainty determined by calibration error and reconstruction stability—not simply by voxel size. For A and B, no defensible numerical error bars exist until localization is demonstrated.

Q4. What should you prioritize in the remaining eight hours?

My submission-risk ranking is (b) → (c) → (d) → (a), but allocate the largest block of working time to (a).

Rank

	

Task

	

Reason




1

	

(b) Template compliance

	

Potential administrative rejection regardless of scientific quality




2

	

(c) P0 text corrections

	

Known false claims undermine the entire paper




3

	

(d) Core 1.1 deliverables

	

Explicit task requirements with relatively low implementation risk




4

	

(a) Coherent reprocessing

	

Largest scientific upside, but experimental success is uncertain

The coherent calibration and 1.1 deliverables share much of the same work, so implement them together.

Eight-hour rescue plan

00:00–00:30

Compliance

Pledge, control sheet, mandatory headings

00:30–01:15

P0 corrections

Data model, chirp, bias, wall claims

01:15–03:15

Coherent chain + 1.3

Analytic compression, phase calibration, plate ranging

03:15–04:00

1.1 deliverables

Response curves, comparison figure, delay table

04:00–06:00

Coherent 3-D imaging

Metal scene and wall-scene verification

06:00–07:15

Paper integration

Replace figures, tables, results and Summary

07:15–08:00

Final verification

Page count, consistency, PDF and submission
Hard stopping rules

If coherent plate ranging cannot be made physically consistent within two hours, freeze the best validated result rather than repeatedly tuning parameters.

If 3-D imaging reveals stable scatterers but cannot distinguish the cylinder and shovel, report partial localization rather than claiming object recognition.

Abandon elaborate gain optimization, advanced migration algorithms, decorative figures, speculative B interpretation and extensive 3-D parameter sweeps.

Do not abandon mandatory submission documents, known factual corrections, or the core calibration deliverables.

You have only four unused body pages. Replace obsolete results rather than appending new sections. A 63-channel delay table can be compactly arranged into three side-by-side groups of 21 receivers.

I cannot verify the competition's exact administrative requirements without its template, so I am treating the pledge, control sheet and prescribed section headings as mandatory based on your description.

Part II — Replacement competition prose

The following passages are written for direct insertion into the paper. Placeholders identify results or processing choices that must be confirmed before submission.

1. Replacement §2.1 — File structure and the 64-channel mapping
无标题
2.1 File Structure and the 64-Channel Mapping

The radar employs a staggered 64-element Vivaldi antenna array comprising one transmitter and 63 receivers. Channel 27 corresponds to the transmitting element and is therefore excluded from receiver processing. The transmitter–receiver baselines range from 7.0 to 39.6 cm.

Each data packet contains eight interleaved channel streams, with 16,000 samples per channel. Deinterleaving produces an 8 × 16,000 matrix. Concatenating three successive packets within each channel group yields 48,000 samples per channel, corresponding to twelve repetitions of the 4,000-sample excitation period at a sampling frequency of 4 GHz. Packet-level diagnostics use the final packet (index −1), while coherent averaging incorporates {{PERIODS_USED}} aligned excitation periods.

The raw direct-wave arrival varies between acquisitions because the recording origin is not synchronized to the propagation-delay origin. Direct-wave peaks at circular lags 0 or 3,999 are observed after re-zeroing, rather than being intrinsic properties of the raw recordings.

The baseline span of 0.326 m corresponds to a direct-path delay difference of approximately 1.09 ns. For a planar reflector at distance d, however, the bistatic reflection path is L = √(4d² + b²). At d = 1 m, the reflection-path difference between the shortest and longest baselines is approximately 0.038 m, equivalent to 0.13 ns. The direct-path and reflection-path delay differences must therefore be distinguished.

The array is translated by 5 cm between consecutive acquisitions, producing 33 measurement positions for the wall scene and 27 for the metal-object scene.

2. Replacement §2.2 — Nominal chirp and second-Nyquist-zone sampling
无标题
2.2 Excitation Waveform and Second-Nyquist-Zone Sampling

The nominal excitation is a linear frequency-modulated waveform with a digital frequency range of 0.3–1.7 GHz and a period of 1 μs. Operation in the second Nyquist zone maps this waveform to the physical frequency band of 2.3–3.7 GHz with spectral inversion, while preserving its bandwidth of 1.4 GHz.

For a propagation delay τ, a physical frequency f_RF = f_s − f is mapped to the positive digital frequency f. Under the positive-frequency analytic convention, the corresponding propagation phase becomes

exp[j2π(f_s − f)τ] = exp(j2πf_sτ) exp(−j2πfτ).

The additional phase factor exp(j2πf_sτ) is absent from a conventional digital delay model. Consequently, real-valued correlation retains only one quadrature of the compressed response, and its peak amplitude may be substantially reduced by the unknown propagation phase. Weak real-valued correlation therefore does not establish the absence of the nominal excitation.

Complex matched filtering resolves this ambiguity by preserving both quadratures. The resulting response exhibits a peak-to-median ratio of approximately 250:1, a normalized correlation of 0.70, and a main-lobe width of three to four samples. Furthermore, the matched-filter peak shifts consistently with reflector distance.

These observations establish that the recorded data retain the nominal chirp structure and support propagation-delay estimation. The complex compressed response also preserves phase information for coherent reconstruction, provided that channel responses, acquisition timing offsets, and second-Nyquist-zone phase inversion are appropriately compensated.

3. Revised Summary — Approximately 200 words
无标题
Summary

We develop a calibrated bistatic radar imaging framework for a 64-element staggered Vivaldi array comprising one transmitter and 63 receivers. Each acquisition contains twelve repeated 4,000-sample excitation periods. Analytic matched filtering recovers the nominal chirp from second-Nyquist-zone recordings, yielding a normalized correlation of 0.70 and a peak-to-median ratio of approximately 250:1.

Calibration diagnostics indicate a channel coherence of 0.876 and a delay residual of approximately 7 ps. Measurements of known walls agree with the bistatic planar-reflection model. The calibrated ranging operator achieves a validation RMSE of {{WALL_RANGE_RMSE}}. For the 20 metal-plate standoffs, {{METAL_RANGE_SUCCESS_COUNT}} reliable estimates are obtained, with a ranging RMSE of {{METAL_RANGE_RMSE}} over {{METAL_RANGE_EVALUATION_SET}}.

Complex direct-wave suppression and range-dependent gain are combined with coherent backprojection using exact bistatic propagation distances and physical radio-frequency phase compensation. In the wall scene, wall A is {{WALL_A_STATUS_AND_DEPTH_INTERVAL}}, while wall B is {{WALL_B_STATUS}}. The ridge near 1.23 m is not independently attributable to wall B because it also appears in empty-field measurements.

Reconstruction of the 27-position metal-object scene yields {{METAL_SCENE_RESULT}}, supported by {{METAL_SCENE_VALIDATION}}. The proposed framework distinguishes physically supported target localization from persistent instrumental artifacts and identifies the limitations imposed by calibration uncertainty, residual clutter, and finite aperture sampling.

Keywords: Ground-penetrating radar; channel calibration; analytic matched filtering; coherent backprojection; bistatic ranging.

Conservative placeholder replacements if the new experiments fail

Placeholder

	

Defensible fallback




WALL_A_STATUS_AND_DEPTH_INTERVAL

	

not uniquely localized owing to residual direct-wave leakage




WALL_B_STATUS

	

not reliably detected above the instrumental background




METAL_SCENE_RESULT

	

scattering responses that do not permit reliable separation of the cylinder and shovel




METAL_SCENE_VALIDATION

	

comparison with empty-field measurements and reconstruction stability tests, if performed

The revised Summary assumes that the coherent pipeline is actually implemented and evaluated. If you cannot complete it, change the relevant methodological sentences to describe the operator that was actually used. I have not inspected the raw data or run the proposed reconstruction, so no new detection or ranging accuracy can yet be asserted.

Final recommendation

The referee has given you a credible recovery route eight hours before submission. In particular, the analytic matched-filter result fundamentally changes the interpretation of the dataset.

Your most valuable experiment is now the coherent 20-standoff metal-plate range sweep. It is computationally inexpensive, has quantitative ground truth, tests the phase model, and can potentially convert an entire negative subproblem into a validated positive result.

If it succeeds, proceed immediately to coherent 3-D imaging. If it fails, preserve the scientifically valid distinction between:

The target is physically undetectable.

The evaluated processing method did not reliably detect the target.

Your current evidence supports only the second statement. That distinction should govern every negative conclusion in the revised paper.
