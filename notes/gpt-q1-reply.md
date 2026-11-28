I have read the requested repository files, including the three PNG figures, and additionally checked geometry.py and q1_report.py against the numerical results.

My recommendation is to organize the paper around calibrated bistatic migration, weak-echo enhancement, and experimentally validated limits of coherent imaging. This gives Problems 1–3 a common mathematical framework rather than treating them as independent signal-processing exercises.

There are several implementation and reporting discrepancies in the repository worth correcting before submission. They do not invalidate the established LFM or wall-ranging results, but they matter for the claims made about calibration, metal-plate ranging and coherent imaging.

Q-A. Paper architecture: 25 pages

Suggested title:

Calibrated Bistatic Radar Ranging and Multidimensional Imaging with a Single-Transmit Multi-Receive Array

The problem statement explicitly excludes the appendix and AI usage report from the 25-page restriction.

A.1. Page allocation

Pages

	

Section

	

Principal content




1

	

Abstract

	

Methods, quantitative results, limitations




2

	

Contents

	

Section and subsection numbering




3–4

	

1. Problem formulation and data

	

Geometry, LFM signal, data organization, assumptions




5–7

	

2. Channel calibration (Q1.1)

	

Delay, amplitude and phase corrections




8–9

	

3. Direct-wave suppression (Q1.2)

	

Background model, complex LS, suppression evaluation




10–12

	

4. Target ranging (Q1.3)

	

Bistatic plane model, wall results, plate failure




13–14

	

5. Far-echo enhancement (Q2.1)

	

Gain model, parameter estimation, validation




15–17

	

6. Two-dimensional imaging (Q2.2)

	

Migration, wall extraction, enhancement comparison




18–19

	

7. Three-dimensional imaging framework

	

Synthetic aperture, coherence validation




20–21

	

7.1. Wall reconstruction (Q3.1)

	

Volume reconstruction, wall surfaces




22–23

	

7.2. Metal-target reconstruction (Q3.2)

	

Pole and shovel localization




24

	

8. Model evaluation and conclusions

	

Accuracy, robustness, limitations




25

	

References

	

Approximately 8–12 relevant references

Distribution of the 25-page budget

4

8

5

6

2

Front matter / data
Problem 1
Problem 2
Problem 3
Conclusion / references
A.2. Figures and tables

Section

	

Figures

	

Tables




Data and geometry

	

F1: array coordinates and processing pipeline

	

T1: acquisition parameters and datasets




Q1.1

	

F2: LFM and pulse compression; F3: calibration statistics; F4: before/after waveform and spectra

	

T2: calibration statistics




Q1.2

	

F5: direct-wave suppression, representative channels

	

T3: suppression at different time windows




Q1.3

	

F6: measured versus true range; F7: wall/plate depth profiles

	

T4: ranging performance; T5: plate results




Q2.1

	

F8: gain curve and enhanced depth profiles

	

T6: rear-wall visibility metrics




Q2.2

	

F9: 2D images before/after enhancement; extracted wall ridges

	

T7: wall position and orientation




Q3.1

	

F10: inter-shot coherence; F11: 3D wall volume and orthogonal projections

	

T8: reconstructed wall parameters




Q3.2

	

F12: metal-target volume, projections and extracted components

	

T9: pole/shovel coordinates

The appendix should contain the full 63-channel delay table, frequency-dependent amplitude and phase corrections, all 40 ranging records, parameter sensitivity plots, calibration/test group assignments, code, and computational settings.

The abstract should state the plate-ranging limitation explicitly, not leave it until the conclusion.

A.3. Mandatory corrections before typesetting

I found the following by comparing data-profile.md, q1-numbers.json, q1_report.py, and the actual figures.

Existing item

	

Required correction




fig1_lfm.png

	

Panel (b) uses an incorrect FFT correlation lag origin. Zero lag is at index 0 before shifting, not index 4000. Regenerate with an explicitly shifted lag axis and plot the analytic envelope.




fig2_calibration.png

	

The red fitted line is incorrect: sol is overwritten by the ranging regression before plotting the calibration regression.




fig3_ranging.png

	

Replace Chinese legend labels with English. Retain the plate outlier at 28.3 cm.




Wall RMSE of 0.68 cm

	

This is the residual RMSE around the fitted regression, not the raw distance RMSE or held-out prediction RMSE.




Metal-plate peaks

	

The JSON shows 18 peaks at 108–116 cm, one at 104.16 cm and one at 28.31 cm, rather than all 20 at 108–116 cm.




Direct-wave suppression

	

The JSON's 3.785 dB uses a different window and amplitude statistic from the verified 4.7 dB energy reduction. Label both definitions correctly.




Q1.1 completeness

	

The problem requests frequency-dependent amplitude and residual phase correction, and a calibration/test split. Scalar gains and relative delays alone are insufficient.

The original figures can be retained structurally, but they should not be inserted unchanged.

Sources: problem statement, Figure 1, Figure 2, Figure 3.

Q-B. Metal-plate ranging: recovery strategy and reporting
B.1. Diagnose the failure correctly

The present evidence points to a clutter-limited rather than bandwidth-limited estimation problem.

Indicator

	

Wall

	

Metal plate




Typical echo/direct-wave ratio

	

0 ± 2 dB

	

−4 to −12 dB




Energy at true delay/control-window energy

	

5.3–7.5

	

1.6–6.0




Median energy ratio

	

6.0

	

2.0




2D image contrast, existing experiments

	

5.1

	

2–3




Range correlation

	

0.9995

	

0.1585

The nonzero energy ratio at the expected plate delay justifies further recovery attempts. It does not establish that the plate is independently detectable.

In particular, the dominant rear-wall return is itself spatially coherent. Consequently, a conventional coherence factor can actually reinforce the wrong reflector.

Conceptual mechanism: a finite plate return competes with a larger reflecting surface. Not to scale.
B.2. First priority: correct the complex calibration path

Before introducing a new estimator, make the processing internally consistent.

The current ranging.py returns both a real compressed profile 
𝑝
𝑖
p
i
	​

 and its analytic representation 
𝑧
𝑖
z
i
	​

. However, q1suppress.py normalizes the real profile; the report script constructs the analytic signal afterwards. Also, the report's ranging loop integrates magnitudes without explicitly applying the estimated channel calibration table.

Preserve the established results as the baseline, but implement a separate, fully calibrated complex-processing branch.

Let 
𝐻
𝑖
(
𝑓
)
H
i
	​

(f) denote the physical-frequency channel response, 
𝑟
r the reference channel (index 36), and 
𝜏
𝑖
c
a
l
τ
i
cal
	​

 the predicted calibration-reflector delay. Estimate the geometry-corrected relative response:

𝐾
𝑖
(
𝑓
)
=
𝐻
𝑖
(
𝑓
)
𝐻
𝑟
(
𝑓
)
𝐴
𝑟
c
a
l
(
𝑓
)
𝐴
𝑖
c
a
l
(
𝑓
)
𝑒
𝑗
2
𝜋
𝑓
(
𝜏
𝑖
c
a
l
−
𝜏
𝑟
c
a
l
)
K
i
	​

(f)=
H
r
	​

(f)
H
i
	​

(f)
	​

A
i
cal
	​

(f)
A
r
cal
	​

(f)
	​

e
j2πf(τ
i
cal
	​

−τ
r
cal
	​

)

where 
𝐴
𝑖
c
a
l
A
i
cal
	​

 is an estimated geometric amplitude factor. If it is unknown, state that the resulting gain calibration is an effective channel correction.

Decompose

𝐾
𝑖
(
𝑓
)
=
𝐺
𝑖
(
𝑓
)
𝑒
−
𝑗
2
𝜋
𝑓
Δ
𝜏
𝑖
h
w
+
𝑗
𝜓
𝑖
(
𝑓
)
K
i
	​

(f)=G
i
	​

(f)e
−j2πfΔτ
i
hw
	​

+jψ
i
	​

(f)

and regularize the inverse:

𝐶
𝑖
(
𝑓
)
=
𝐾
𝑖
∗
(
𝑓
)
∣
𝐾
𝑖
(
𝑓
)
∣
2
+
𝜆
𝑖
.
C
i
	​

(f)=
∣K
i
	​

(f)∣
2
+λ
i
	​

K
i
∗
	​

(f)
	​

.

Estimate using the ten empty-field groups and known-distance calibration subsets. Use smoothed frequency responses and exclude low-SNR frequency bins.

For Q1.2, fit the direct-wave scaling only over a direct-wave window 
𝐷
𝑖
D
i
	​

, including wrapped negative lags where necessary:

𝛼
^
𝑖
=
∑
𝑡
∈
𝐷
𝑖
𝑏
𝑖
∗
(
𝑡
)
𝑧
𝑖
(
𝑡
)
∑
𝑡
∈
𝐷
𝑖
∣
𝑏
𝑖
(
𝑡
)
∣
2
,
𝑟
𝑖
(
𝑡
)
=
𝑧
𝑖
(
𝑡
)
−
𝛼
^
𝑖
𝑏
𝑖
(
𝑡
)
.
α
i
	​

=
∑
t∈D
i
	​

	​

∣b
i
	​

(t)∣
2
∑
t∈D
i
	​

	​

b
i
∗
	​

(t)z
i
	​

(t)
	​

,r
i
	​

(t)=z
i
	​

(t)−
α
i
	​

b
i
	​

(t).

This avoids allowing a full-record least-squares fit to partially absorb the target echo.

B.3. Second priority: rear-wall nuisance projection

This is the next experiment I would prioritize. It is materially different from subtracting the median over the 20 plate groups.

Construct a complex vector 
𝑟
𝑔
r
g
	​

 from the calibrated residual of group 
𝑔
g, stacking channels and usable frequency bins or time samples.

Model

𝑟
𝑔
=
𝑈
𝐵
𝛽
𝑔
+
𝑎
𝑔
ℎ
(
𝑑
𝑔
)
+
𝜖
𝑔
,
r
g
	​

=U
B
	​

β
g
	​

+a
g
	​

h(d
g
	​

)+ϵ
g
	​

,

where 
𝑈
𝐵
U
B
	​

 spans rear-wall clutter and 
ℎ
(
𝑑
)
h(d) is the predicted plate response.

Construct 
𝑈
𝐵
U
B
	​

 using rear-wall echoes from the empty-field data and calibration groups. Include a nominal rear-wall template and its delay derivative to accommodate small displacement or timing errors:

𝑈
𝐵
=
orth
⁡
[
𝑏
𝐵
	
∂
𝑡
𝑏
𝐵
	
𝑢
1
	
⋯
	
𝑢
𝐾
]
.
U
B
	​

=orth[
b
B
	​

	​

∂
t
	​

b
B
	​

	​

u
1
	​

	​

⋯
	​

u
K
	​

	​

].

The 
𝑢
𝑘
u
k
	​

 are dominant residual background modes from SVD. Try total ranks 1–5 rather than aggressive rank removal.

With noise whitening 
𝑊
W, define

𝑃
⊥
=
𝐼
−
𝑈
~
𝐵
𝑈
~
𝐵
𝐻
,
𝑈
~
𝐵
=
orth
⁡
(
𝑊
𝑈
𝐵
)
.
P
⊥
	​

=I−
U
B
	​

U
B
H
	​

,
U
B
	​

=orth(WU
B
	​

).

The projected matched-filter score is

𝑆
(
𝑑
)
=
∣
ℎ
𝑊
(
𝑑
)
𝐻
𝑃
⊥
𝑊
𝑟
𝑔
∣
2
ℎ
𝑊
(
𝑑
)
𝐻
𝑃
⊥
ℎ
𝑊
(
𝑑
)
+
𝜖
,
S(d)=
h
W
	​

(d)
H
P
⊥
	​

h
W
	​

(d)+ϵ
∣h
W
	​

(d)
H
P
⊥
	​

Wr
g
	​

∣
2
	​

,
ℎ
𝑊
(
𝑑
)
=
𝑊
ℎ
(
𝑑
)
,
𝑑
^
=
arg
⁡
max
⁡
𝑑
𝑆
(
𝑑
)
.
h
W
	​

(d)=Wh(d),
d
=arg
d
max
	​

S(d).

Importantly, project both the measurement and the target template. Otherwise the detector is mismatched.

Monitor the retained target energy:

𝜂
(
𝑑
)
=
∥
𝑃
⊥
ℎ
𝑊
(
𝑑
)
∥
2
2
∥
ℎ
𝑊
(
𝑑
)
∥
2
2
.
η(d)=
∥h
W
	​

(d)∥
2
2
	​

∥P
⊥
	​

h
W
	​

(d)∥
2
2
	​

	​

.

As an initial engineering criterion, reject clutter-removal settings with 
𝜂
(
𝑑
)
<
0.5
η(d)<0.5 in the target search region. This is especially important when plate and wall echoes are close in delay.

Subspace projection is an established approach to wall-clutter mitigation, although its effectiveness depends on the separation between target and clutter subspaces. 
www35.homepage.villanova.edu
+1

B.4. Third priority: specular-geometry channel weighting

For a plate parallel to the array at 
𝑦
=
𝑑
y=d, the specular point of channel 
𝑖
i is

𝑞
𝑖
=
(
𝑥
𝑇
+
𝑥
𝑖
2
,
 
𝑑
,
 
𝑧
𝑇
+
𝑧
𝑖
2
)
.
q
i
	​

=(
2
x
T
	​

+x
i
	​

	​

,d,
2
z
T
	​

+z
i
	​

	​

).

For plate centre 
(
𝑥
𝑝
,
𝑧
𝑝
)
(x
p
	​

,z
p
	​

), width 
𝐿
𝑥
L
x
	​

, height 
𝐿
𝑧
L
z
	​

, define

𝑤
𝑖
=
𝑞
𝑖
S
N
R
𝜎
𝑖
2
+
𝜖
1
(
∣
𝑞
𝑖
𝑥
−
𝑥
𝑝
∣
≤
𝐿
𝑥
/
2
)
1
(
∣
𝑞
𝑖
𝑧
−
𝑧
𝑝
∣
≤
𝐿
𝑧
/
2
)
,
w
i
	​

=
σ
i
2
	​

+ϵ
q
i
SNR
	​

	​

1(∣q
ix
	​

−x
p
	​

∣≤L
x
	​

/2)1(∣q
iz
	​

−z
p
	​

∣≤L
z
	​

/2),

where 
𝑞
𝑖
S
N
R
q
i
SNR
	​

 is a bounded channel-reliability factor and 
𝜎
𝑖
2
σ
i
2
	​

 is its residual clutter/noise variance.

If the dimensions are unavailable, test contiguous spatial subarrays and a small bank of plate-centre hypotheses determined on calibration groups.

Use a weighted estimator:

𝑆
p
l
a
t
e
(
𝑑
)
=
∣
∑
𝑖
𝑤
𝑖
𝑣
𝑖
(
𝑑
)
∣
2
∑
𝑖
𝑤
𝑖
2
𝜎
𝑖
2
+
𝜖
.
S
plate
	​

(d)=
∑
i
	​

w
i
2
	​

σ
i
2
	​

+ϵ
∣∑
i
	​

w
i
	​

v
i
	​

(d)∣
2
	​

.

Here 
𝑣
𝑖
(
𝑑
)
v
i
	​

(d) must be a consistently phase-aligned complex return.

The nearest-channel approach already failed, but specular-point selection is not equivalent to nearest-channel selection.

B.5. Sparse recovery: only after the preceding tests

If the residual contains evidence of two competing reflectors, solve a joint two-component inversion:

min
⁡
𝑎
,
𝛽
1
2
∥
𝑊
(
𝑟
−
𝐻
𝑎
−
𝑈
𝐵
𝛽
)
∥
2
2
+
𝜆
∥
𝑎
∥
1
.
a,β
min
	​

2
1
	​

∥W(r−Ha−U
B
	​

β)∥
2
2
	​

+λ∥a∥
1
	​

.

Use a plane-reflector dictionary

𝐻
(
𝑖
,
𝑓
)
,
𝑘
=
𝐴
𝑖
(
𝑑
𝑘
,
𝑓
)
𝑒
−
𝑗
2
𝜋
𝑓
𝜏
𝑖
(
𝑑
𝑘
)
H
(i,f),k
	​

=A
i
	​

(d
k
	​

,f)e
−j2πfτ
i
	​

(d
k
	​

)

with a 5 mm depth grid and normalized columns. Choose 
𝜆
λ from the maximum matched-filter response of empty-field residuals.

A grid spacing of 5 mm does not imply 5 mm range resolution. The nominal free-space resolution is

Δ
𝑦
=
𝑐
2
𝐵
=
10.7
 
c
m
.
Δy=
2B
c
	​

=10.7 cm.

Sparse inversion is unlikely to recover a physically unobserved echo or reliably separate highly correlated plate and wall templates.

Priority

	

Method

	

Recommendation




1

	

Complex calibration and restricted LS subtraction

	

Essential implementation correction




2

	

Rear-wall subspace projection

	

Highest-priority new experiment




3

	

Specular-geometry weighting

	

Test alongside projection




4

	

Joint sparse inversion

	

Conditional on identifiable target evidence




5

	

Subband/time-frequency masking

	

Only if calibration data show a frequency-dependent target advantage




6

	

Conventional coherence factor

	

Already failed; do not repeat without changing the signal model

Use a distance-stratified 10/10 calibration/test split for each target class, keeping repeated measurements at the same distance together where practical. Select the processing parameters on calibration groups only.

A reasonable stopping criterion is failure to improve held-out target detection, range RMSE and false-alarm performance after the first three methods. Do not keep searching parameter combinations until the known plate distances appear.

B.6. What to report for the 20 plate groups

The following distinction is important for the final paper. Based on the saved per-group values in q1-numbers.json, the actual raw ranging errors are:

Statistic

	

Wall

	

Metal plate




Mean signed error

	

−3.84 cm

	

+40.30 cm




Raw RMSE

	

3.92 cm

	

45.59 cm




Raw MAE

	

3.84 cm

	

42.67 cm




Maximum raw absolute error

	

5.07 cm

	

66.78 cm




Regression residual RMSE

	

0.68 cm

	

18.13 cm




Maximum regression residual

	

1.50 cm

	

76.02 cm

These are summaries of the stored estimates, not a rerun of Q1.

The raw plate results are as follows:

Group

	

True (cm)

	

Peak (cm)

	

Group

	

True (cm)

	

Peak (cm)




1

	

69

	

115.70

	

11

	

62

	

108.36




2

	

48

	

111.99

	

12

	

55

	

112.22




3

	

54

	

112.11

	

13

	

52

	

28.31




4

	

87

	

111.77

	

14

	

48

	

114.78




5

	

60

	

115.74

	

15

	

53

	

111.59




6

	

99

	

104.16

	

16

	

59

	

112.07




7

	

91

	

108.71

	

17

	

65

	

111.44




8

	

83

	

108.28

	

18

	

70

	

115.85




9

	

76

	

111.53

	

19

	

74

	

110.94




10

	

70

	

112.14

	

20

	

68

	

111.26

Wall versus metal-plate ranging
Wall
Plate
Dashed: ideal estimate
Saved Q1 results, before range-bias correction.

Only one plate group has a raw estimate within one nominal range-resolution cell of the true distance, and even this does not prove that the detected echo originated from the plate.

If recovery still fails, report the dominant candidate depth for each group and mark the plate distance as not reliably resolved. Do not label a background peak as a valid plate estimate.

Suggested paper wording

For the 20 metal-plate measurements, the proposed baseline estimator exhibits a correlation coefficient of 0.158 and a raw ranging RMSE of 45.59 cm. Eighteen estimated depths concentrate between 1.08 and 1.16 m, consistent with a dominant background reflector rather than the changing plate position. Nevertheless, the residual energy within the expected plate-echo window exceeds that of the control window by a median factor of 2.0, indicating the presence of weak target-related responses. These observations identify insufficient target-to-clutter separation as the principal limitation of the baseline estimator. Reliable metal-plate ranging cannot therefore be established from the dominant-peak criterion alone.

Do not claim that the plate is tilted: the problem specifies nominally parallel placement. Finite target size, phase mismatch and specular coverage are plausible explanations, not established causes.

Q-C. Q2.1: far-echo enhancement
C.1. Distance-dependent gain model

Use a capped time-varying gain (TVG) with spreading compensation and an additional smooth correction for transmission through the front wall.

Define equivalent range 
𝑑
=
𝑐
𝑡
/
2
d=ct/2 after time-zero correction:

𝑔
(
𝑑
)
=
min
⁡
{
𝑔
max
⁡
,
(
max
⁡
(
𝑑
,
𝑑
0
)
𝑑
0
)
𝑝
10
𝐿
𝐴
ℎ
(
𝑑
)
/
20
}
g(d)=min{g
max
	​

,(
d
0
	​

max(d,d
0
	​

)
	​

)
p
10
L
A
	​

h(d)/20
}
	​


where

ℎ
(
𝑑
)
=
1
1
+
exp
⁡
[
−
(
𝑑
−
𝑑
𝐴
)
/
𝑤
]
.
h(d)=
1+exp[−(d−d
A
	​

)/w]
1
	​

.

Parameter

	

Meaning

	

Initial choice




𝑑
0
d
0
	​


	

Reference range

	

Front-wall estimated depth




𝑝
p

	

Empirical spreading exponent

	

1.0, test 0.5–2.0




𝑑
𝐴
d
A
	​


	

Centre of transmission-loss ramp

	

Beyond front-wall interface




𝑤
w

	

Ramp width

	

0.05–0.10 m




𝐿
𝐴
L
A
	​


	

Additional two-way loss compensation

	

Fit on calibration data




𝑔
max
⁡
g
max
	​


	

Maximum amplitude gain

	

Initially 3.16, i.e. +10 dB

Apply the gain to compressed residuals:

𝑟
𝑖
(
𝑔
)
(
𝑡
)
=
𝑔
(
𝑐
𝑡
/
2
)
𝑟
𝑖
(
𝑡
)
.
r
i
(g)
	​

(t)=g(ct/2)r
i
	​

(t).

Alternatively, apply a common gain after migration to prevent bistatic channels sampling the same voxel from receiving slightly different depth gains.

Illustrative TVG parameter model
Example only: front-wall reference 0.60 m, attenuation ramp centred at 0.85 m. These are adjustable design values, not measured wall positions.
Spreading exponent p

1.0

Additional wall loss L_A

3 dB

Maximum gain

10 dB

Gain at 0.60 m
0.0 dB
Gain at 1.14 m
8.6 dB
C.2. Calibration using empty-field records

Empty-field data alone cannot identify physical front-wall attenuation, because they do not provide a known reflector viewed through that wall. They can, however, determine how much amplification the residual noise and background can tolerate.

Use the ten empty-field groups in leave-one-out processing:

𝑒
𝑚
,
𝑖
(
𝑡
)
=
𝑧
𝑚
,
𝑖
(
𝑡
)
−
𝛼
^
𝑚
,
𝑖
𝑏
−
𝑚
,
𝑖
(
𝑡
)
.
e
m,i
	​

(t)=z
m,i
	​

(t)−
α
m,i
	​

b
−m,i
	​

(t).

Estimate a robust residual power profile:

𝑁
^
(
𝑡
)
=
median
⁡
𝑚
,
𝑖
{
1
∣
𝑊
𝑡
∣
∑
𝑢
∈
𝑊
𝑡
∣
𝑒
𝑚
,
𝑖
(
𝑢
)
∣
2
}
.
N
(t)=median
m,i
	​

{
∣W
t
	​

∣
1
	​

u∈W
t
	​

∑
	​

∣e
m,i
	​

(u)∣
2
}.

Use a moving window of approximately 1 ns and smooth the resulting curve.

Limit gain amplification further by

𝑔
f
i
n
a
l
(
𝑡
)
=
min
⁡
{
𝑔
(
𝑐
𝑡
/
2
)
,
𝑁
max
⁡
𝑁
^
(
𝑡
)
+
𝜖
}
,
g
final
	​

(t)=min{g(ct/2),
N
(t)+ϵ
N
max
	​

	​

	​

},

where 
𝑁
max
⁡
N
max
	​

 is a permitted amplified clutter/noise power established on the calibration data.

Estimate spreading from the known-distance wall calibration measurements:

log
⁡
𝐴
𝑚
=
𝑎
−
𝑝
log
⁡
𝑑
𝑚
+
𝜖
𝑚
,
logA
m
	​

=a−plogd
m
	​

+ϵ
m
	​

,

using robust regression of gated echo amplitude 
𝐴
𝑚
A
m
	​

.

For the wall imaging scene, estimate the observed rear/front amplitude deficit on a calibration subset of shots:

𝐷
𝐴
𝐵
=
20
log
⁡
10
𝐴
𝐴
𝐴
𝐵
.
D
AB
	​

=20log
10
	​

A
B
	​

A
A
	​

	​

.

Then set the additional compensation approximately to

𝐿
𝐴
=
[
𝐷
𝐴
𝐵
−
20
𝑝
log
⁡
10
𝑑
𝐵
𝑑
𝐴
]
+
.
L
A
	​

=[D
AB
	​

−20plog
10
	​

d
A
	​

d
B
	​

	​

]
+
	​

.

This avoids double-counting the spreading loss. The measured 5–10 dB deficit suggests a total relative enhancement in that range as a sensible initial target.

Treat 
𝐿
𝐴
L
A
	​

 as an effective echo-balancing parameter, not an independently measured dielectric attenuation coefficient.

C.3. Quantitative success criteria

Use fixed front-wall and rear-wall regions 
Ω
𝐴
,
Ω
𝐵
Ω
A
	​

,Ω
B
	​

 and adjacent background regions 
Ω
𝐶
Ω
C
	​

, defined on calibration shots and frozen before test evaluation.

For amplitude image 
𝐼
I, define regional power:

𝑃
Ω
=
1
∣
Ω
∣
∑
𝑝
∈
Ω
𝐼
2
(
𝑝
)
.
P
Ω
	​

=
∣Ω∣
1
	​

p∈Ω
∑
	​

I
2
(p).

Report three quantities:

Metric

	

Formula

	

Proposed acceptance target




Rear/front balance

	

20
log
⁡
10
(
𝐴
𝐵
/
𝐴
𝐴
)
20log
10
	​

(A
B
	​

/A
A
	​

)

	

Improve by 5–10 dB




Rear-wall SCR

	

10
log
⁡
10
(
𝑃
𝐵
/
𝑃
𝐶
)
10log
10
	​

(P
B
	​

/P
C
	​

)

	

At least 6 dB




Ridge coverage

	

Fraction of expected visible lateral extent with detected rear-wall ridge

	

At least 70%

For ridge coverage, require a local maximum exceeding the calibrated background threshold and separated from the front-wall ridge.

Additionally, verify that the rear-wall ridge persists in independent odd/even shot reconstructions.

Important mathematical limitation: multiplying target and noise by the same local gain cannot improve local SNR:

∣
𝑔
(
𝑡
)
𝑠
(
𝑡
)
∣
2
𝑔
2
(
𝑡
)
𝜎
2
(
𝑡
)
=
∣
𝑠
(
𝑡
)
∣
2
𝜎
2
(
𝑡
)
.
g
2
(t)σ
2
(t)
∣g(t)s(t)∣
2
	​

=
σ
2
(t)
∣s(t)∣
2
	​

.

TVG improves dynamic-range balance and visual accessibility. Local detectability improvement must come from clutter suppression, coherent integration or other processing that distinguishes the echo from background.

Use identical display limits for the before/after images; do not independently normalize both images to their own maximum.

Q-D. Q2.2: two-dimensional wall-section imaging
D.1. Row selection

Use row 4 as the primary row, with row 5 as the validation row.

Property

	

Row 4

	

Row 5




Height

	

54.5 cm

	

47.5 cm




Receive channels

	

7

	

8




Vertical difference from Tx

	

0

	

7 cm




Horizontal antenna span

	

49 cm

	

49 cm




Advantage

	

Exact coplanar Tx/Rx geometry

	

Strong reference channel and complete row

Row 4 minimizes elevation mismatch for the requested horizontal section. Its transmitter channel must be excluded. If row 5 demonstrates substantially better held-out clutter-normalized imaging, it is an acceptable alternative, using the true three-dimensional Tx and Rx coordinates in the travel-time calculation.

For the primary result set

𝑧
=
𝑧
4
=
0.545
 
m
.
z=z
4
	​

=0.545 m.
D.2. Coordinate conventions

The statement contains an inconsistency between the named array plane and scan direction. The imaging coordinates and ranging law are consistent with an array in the 
𝑥
𝑂
𝑧
xOz plane at 
𝑦
=
0
y=0, with positive 
𝑦
y pointing into the scene. Use that convention explicitly.

The physical array contains eight antennas per row, not sixteen. Sixteen refers to staggered schematic columns.

For row 
𝑟
=
1
,
…
,
8
r=1,…,8, antenna 
𝑘
=
1
,
…
,
8
k=1,…,8,

𝑐
𝑟
𝑘
=
{
2
𝑘
−
1
,
	
𝑟
 odd
,


2
𝑘
,
	
𝑟
 even
,
c
rk
	​

={
2k−1,
2k,
	​

r odd,
r even,
	​

𝑧
𝑟
=
0.755
−
0.07
(
𝑟
−
1
)
.
z
r
	​

=0.755−0.07(r−1).

The transmitter occupies schematic column 8, row 4.

Since the stated positive scan direction is toward schematic column 1, define the receiver's lateral offset relative to Tx as

𝛿
𝑥
𝑟
𝑘
=
0.035
(
8
−
𝑐
𝑟
𝑘
)
.
δx
rk
	​

=0.035(8−c
rk
	​

).

For the wall sequence,

𝑥
𝑗
=
−
0.20
+
0.05
(
𝑗
−
1
)
,
𝑗
=
1
,
…
,
33.
x
j
	​

=−0.20+0.05(j−1),j=1,…,33.

Thus

𝑇
𝑗
=
(
𝑥
𝑗
,
0
,
0.545
)
,
T
j
	​

=(x
j
	​

,0,0.545),
𝑅
𝑗
,
𝑟
𝑘
=
(
𝑥
𝑗
+
𝛿
𝑥
𝑟
𝑘
,
0
,
𝑧
𝑟
)
.
R
j,rk
	​

=(x
j
	​

+δx
rk
	​

,0,z
r
	​

).
Tx
Selected receivers
Other receivers
Staggered array, viewed from the front. The transmitter is the fourth antenna of row 4.

Do not simply add the shot coordinates to geometry.py's absolute column coordinates. First make Tx the local origin and verify the lateral sign.

D.3. Bistatic migration formula

For a pixel 
𝑝
=
(
𝑥
,
𝑦
,
𝑧
4
)
p=(x,y,z
4
	​

), compute the exact spherical-wave delay:

𝜏
𝑗
𝑖
(
𝑝
)
=
∥
𝑝
−
𝑇
𝑗
∥
+
∥
𝑝
−
𝑅
𝑗
𝑖
∥
𝑐
τ
ji
	​

(p)=
c
∥p−T
j
	​

∥+∥p−R
ji
	​

∥
	​

	​


For an explicitly time-zero-calibrated complex residual 
𝑟
𝑗
𝑖
r
ji
	​

, define

𝑣
𝑗
𝑖
(
𝑝
)
=
𝐼
{
𝑟
𝑗
𝑖
}
(
𝜏
𝑗
𝑖
(
𝑝
)
)
,
v
ji
	​

(p)=I{r
ji
	​

}(τ
ji
	​

(p)),

where 
𝐼
I denotes interpolation.

If traces have instead been aligned so that the direct pulse occurs at zero delay, the sampling argument becomes

𝜏
𝑗
𝑖
r
e
l
(
𝑝
)
=
𝜏
𝑗
𝑖
(
𝑝
)
−
∥
𝑇
𝑗
−
𝑅
𝑗
𝑖
∥
𝑐
,
τ
ji
rel
	​

(p)=τ
ji
	​

(p)−
c
∥T
j
	​

−R
ji
	​

∥
	​

,

subject to any fitted residual reference offset. Do not mix absolute-delay and direct-relative-delay conventions.

A robust envelope baseline, requiring no cross-shot phase stability, is

𝐼
e
n
v
(
𝑥
,
𝑦
)
=
∑
𝑗
,
𝑖
𝑤
𝑗
𝑖
(
𝑝
)
∣
𝑣
𝑗
𝑖
(
𝑝
)
∣
∑
𝑗
,
𝑖
𝑤
𝑗
𝑖
(
𝑝
)
+
𝜖
.
I
env
	​

(x,y)=
∑
j,i
	​

w
ji
	​

(p)+ϵ
∑
j,i
	​

w
ji
	​

(p)∣v
ji
	​

(p)∣
	​

.

Use all 33 shots and seven receivers per shot, giving 231 bistatic measurements.

For calibrated coherent data, use the physical-frequency migration in Q-E below.

D.4. Numerical settings

Setting

	

Choice




𝑥
x range

	

−0.20 to 1.40 m




𝑦
y range

	

0 to 2.50 m




Grid spacing

	

0.01 m




Image dimensions

	

161 × 251




Section height

	

0.545 m




Interpolation

	

Complex band-limited interpolation, or 8× FFT upsampling followed by linear interpolation




Channel taper

	

Mild Tukey taper, parameter 0.3




Shot weighting

	

Pixel-dependent illumination and inverse noise variance




Display

	

Fixed 35–40 dB amplitude dynamic range

For weights, use

𝑤
𝑗
𝑖
(
𝑝
)
=
𝑎
𝑖
 
𝑏
𝑗
 
𝑉
𝑗
𝑖
(
𝑝
)
𝜎
𝑗
𝑖
2
+
𝜖
,
w
ji
	​

(p)=
σ
ji
2
	​

+ϵ
a
i
	​

b
j
	​

V
ji
	​

(p)
	​

,

where 
𝑎
𝑖
a
i
	​

 is the row taper, 
𝑏
𝑗
b
j
	​

 a mild shot-aperture taper, and 
𝑉
𝑗
𝑖
V
ji
	​

 a valid-illumination mask or measured antenna-pattern weight.

Avoid an aggressive global Hann window across all 33 shots: it would unnecessarily suppress the lateral ends of an extended wall.

The physical sampling interval corresponds to a monostatic depth increment

𝑐
𝑇
𝑠
2
=
3.75
 
c
m
.
2
cT
s
	​

	​

=3.75 cm.

Interpolation gives smoother migration and peak localization, but does not increase the acquired bandwidth.

D.5. Propagation through wall A

A free-space migration provides the apparent range of the rear wall. It does not necessarily give its physical depth.

For a ray passing through dielectric layers, use the optical travel time

𝜏
(
𝑝
)
=
1
𝑐
min
⁡
Γ
[
∑
ℓ
𝑛
ℓ
𝐿
ℓ
(
Γ
)
]
,
𝑛
ℓ
=
𝜖
𝑟
,
ℓ
,
τ(p)=
c
1
	​

Γ
min
	​

[
ℓ
∑
	​

n
ℓ
	​

L
ℓ
	​

(Γ)],n
ℓ
	​

=
ϵ
r,ℓ
	​

	​

,

evaluated separately for Tx-to-target and target-to-Rx paths.

At approximately normal incidence, a simple correction for transmission through front wall A is

𝜏
𝐵
≈
𝜏
𝐵
,
a
i
r
+
2
𝑡
𝐴
(
𝜖
𝑟
,
𝐴
−
1
)
𝑐
.
τ
B
	​

≈τ
B,air
	​

+
c
2t
A
	​

(
ϵ
r,A
	​

	​

−1)
	​

.

Consequently,

𝑦
𝐵
,
p
h
y
s
i
c
a
l
≈
𝑦
𝐵
,
a
p
p
a
r
e
n
t
−
𝑡
𝐴
(
𝜖
𝑟
,
𝐴
−
1
)
.
y
B,physical
	​

≈y
B,apparent
	​

−t
A
	​

(
ϵ
r,A
	​

	​

−1).

With 
𝑡
𝐴
=
10.5
t
A
	​

=10.5 cm, assumed relative permittivities of 4–9 would imply apparent-depth biases of 10.5–21 cm. This is a sensitivity example, not a measurement of the wall material.

Without an independently established permittivity, report apparent range and a material-dependent correction interval. Through-wall focusing and amplitude enhancement solve different problems. 
mdpi.com

D.6. Image-quality metrics

Extract front and rear ridges using constrained local peak tracking followed by robust line fitting:

𝑦
^
𝑚
(
𝑥
)
=
𝑎
𝑚
𝑥
+
𝑏
𝑚
,
𝑚
=
𝐴
,
𝐵
.
y
	​

m
	​

(x)=a
m
	​

x+b
m
	​

,m=A,B.

Metric

	

Computation




Wall orientation

	

𝜃
𝑚
=
arctan
⁡
(
𝑎
𝑚
)
θ
m
	​

=arctan(a
m
	​

)




Ridge straightness

	

RMS deviation of detected ridge from fitted line




Apparent range resolution

	

Median −3 dB power-profile width across the visible wall ridge




Rear-wall SCR

	

10
log
⁡
10
(
𝑃
𝐵
/
𝑃
𝐶
)
10log
10
	​

(P
B
	​

/P
C
	​

) in fixed wall/background ROIs

Additionally report rear-wall ridge coverage and the rear/front power ratio from Q2.1.

The requested result is wall location and orientation, not wall thickness estimation. In particular, the 10.5 cm front-wall thickness is comparable to the nominal free-space range-resolution scale.

Q-E. Q3: three-dimensional imaging and synthetic aperture
E.1. Should all shots be combined coherently?

Use a hybrid architecture: coherent integration within each validated aperture block, followed by incoherent combination between blocks.

Full-aperture coherent reconstruction is preferable for localized targets only when the data demonstrate sufficient phase and positional stability. It should be an evaluated enhancement, not an untested assumption.

First, correct the aperture lengths.

Quantity

	

Wall scene

	

Metal scene




Shots

	

33

	

27




Tx scan length

	

1.60 m

	

1.30 m




Physical horizontal array width

	

0.525 m

	

0.525 m




Total receiver-position span

	

2.125 m

	

1.825 m




Approximate bistatic midpoint span

	

1.863 m

	

1.563 m




Valid Tx–Rx measurements

	

2,079

	

1,701

The wall aperture is not 2.8 m according to the provided geometry. Moreover, the Tx moves with the receivers, so these measurements are not equivalent to a single stationary transmitter and a long receive array.

Horizontal synthetic-aperture geometry
Blue dots represent transmitter positions; outlined regions represent the physical receive array at the ends of the scan.
E.2. Four factors that limit coherent combination
(1) RF phase convention — critical

The physical transmitted band is not 0.3–1.7 GHz. That is the aliased digital band.

𝑓
𝑅
=
𝑓
𝑠
−
𝑓
𝐷
,
f
R
	​

=f
s
	​

−f
D
	​

,
𝑓
𝑅
∈
[
2.3
,
3.7
]
 
G
H
z
,
𝑓
𝑐
𝑅
=
3.0
 
G
H
z
.
f
R
	​

∈[2.3,3.7] GHz,f
c
R
	​

=3.0 GHz.

For positive-frequency digital spectra, the physical positive-frequency response can be recovered, under the ideal second-Nyquist-zone sampling model, by conjugation and frequency reversal:

𝐻
𝑅
(
𝑓
𝑅
)
=
𝐻
𝐷
∗
(
𝑓
𝑠
−
𝑓
𝑅
)
.
H
R
	​

(f
R
	​

)=H
D
∗
	​

(f
s
	​

−f
R
	​

).

Perform calibration and background subtraction using a consistent convention.

The FC = 1.0e9 operation in ranging.py is not a complete physical-frequency phase compensation. Using it uncritically for coherent synthetic-aperture imaging risks incorrect focusing.

(2) Positioning error

The phase error caused by total propagation-path error 
𝛿
𝐿
δL is

𝛿
𝜙
=
2
𝜋
𝜆
𝛿
𝐿
.
δϕ=
λ
2π
	​

δL.

For a phase-error tolerance of 
𝜋
/
4
π/4,

∣
𝛿
𝐿
∣
≤
𝜆
8
.
∣δL∣≤
8
λ
	​

.

Quantity

	

At 3.0 GHz

	

At 3.7 GHz




Wavelength

	

10.0 cm

	

8.1 cm




Allowed total path error

	

1.25 cm

	

1.01 cm




Equivalent radial error, monostatic approximation

	

6.25 mm

	

5.1 mm




Equivalent timing error

	

41.7 ps

	

33.8 ps

The measured 27 ps median channel-delay repeatability is encouraging, but does not establish inter-shot phase stability.

The 0.29 ns residual delay corresponds to 8.7 cm of total propagation path, or 4.35 cm of monostatic depth. It must not be treated as negligible for coherent processing.

(3) Spatial sampling

For translation along 
𝑥
x, the phase variation between shots is approximately

Δ
𝜙
=
2
𝜋
Δ
𝑥
𝜆
(
sin
⁡
𝜃
𝑇
+
sin
⁡
𝜃
𝑅
)
.
Δϕ=
λ
2πΔx
	​

(sinθ
T
	​

+sinθ
R
	​

).

Avoiding spatial aliasing requires

∣
sin
⁡
𝜃
𝑇
+
sin
⁡
𝜃
𝑅
∣
≤
𝜆
2
Δ
𝑥
.
∣sinθ
T
	​

+sinθ
R
	​

∣≤
2Δx
λ
	​

.

For 
Δ
𝑥
=
5
Δx=5 cm and approximately equal Tx/Rx look angles, the highest RF frequency gives an unaliased angular region of approximately

∣
𝜃
∣
≤
24
∘
.
∣θ∣≤24
∘
.

The staggered receive positions provide additional sampling diversity, but do not automatically eliminate all grating lobes. Evaluate the actual bistatic point-spread function.

(4) Near-field curvature

The physical array and synthetic aperture operate in the near field over much of the requested volume.

For example, taking 
𝐷
=
1.6
D=1.6 m and 
𝜆
=
0.10
λ=0.10 m gives a nominal Fraunhofer distance

𝑅
𝐹
=
2
𝐷
2
𝜆
=
51.2
 
m
.
R
F
	​

=
λ
2D
2
	​

=51.2 m.

The image depth is at most 2.5 m.

Therefore:

Do not use a far-field plane-wave steering model.

Do not use a simple monostatic virtual phase centre as the exact geometry.

Calculate the full bistatic spherical-wave propagation path.

Near-field curvature does not inherently prevent coherence; an incorrect propagation model does.

E.3. Cross-shot coherence tests

Perform these tests before selecting the final integration strategy.

Test 1 — acquisition consistency. Sort all shots by timestamp, verify row completeness, exclude the incomplete extra metal timestamp described in the data card, and check the packet synchronization counters returned by gload.py. Selecting the last packet of each file independently should not silently mix acquisition epochs.

Test 2 — common delay and phase drift. Since Tx–Rx separation does not change during rigid translation, use the direct-wave response as a reference.

For a strong reference direct-wave spectrum 
𝐷
𝑗
(
𝑓
)
D
j
	​

(f), fit

unwrap
⁡
arg
⁡
[
𝐷
𝑗
(
𝑓
)
𝐷
0
∗
(
𝑓
)
]
≈
𝜙
𝑗
−
2
𝜋
𝑓
𝛿
𝑗
.
unwraparg[D
j
	​

(f)D
0
∗
	​

(f)]≈ϕ
j
	​

−2πfδ
j
	​

.

Correct the measured response by

𝑅
~
𝑗
𝑖
(
𝑓
)
=
𝑅
𝑗
𝑖
(
𝑓
)
𝑒
−
𝑗
𝜙
^
𝑗
+
𝑗
2
𝜋
𝑓
𝛿
^
𝑗
.
R
ji
	​

(f)=R
ji
	​

(f)e
−j
ϕ
	​

j
	​

+j2πf
δ
j
	​

.

Use a robust fit across reliable frequencies and channels. Check whether the same common correction explains all channels.

Test 3 — scene coherence. After migration, define the phase coherence of a candidate reflector across 
𝐽
J shots:

𝐶
𝜙
(
𝑝
)
=
∣
∑
𝑗
𝑞
𝑗
𝐴
𝑗
(
𝑝
)
/
∣
𝐴
𝑗
(
𝑝
)
∣
∣
∑
𝑗
𝑞
𝑗
.
C
ϕ
	​

(p)=
∑
j
	​

q
j
	​

	​

∑
j
	​

q
j
	​

A
j
	​

(p)/∣A
j
	​

(p)∣
	​

	​

.

Exclude shots with insufficient signal strength.

For walls, additionally evaluate consistency using the plane-reflector delay law, because different shots can illuminate different specular patches. A coherent planar return is useful evidence of stability but does not by itself establish point-target coherence.

For metal targets, use candidate locations from an incoherent reconstruction and verify them on withheld shot subsets.

Suggested aperture decision rule
The 0.8 coherence threshold is a proposed engineering criterion, to be checked against held-out image quality.

Also compare odd/even shot reconstructions. A genuine localized target should persist spatially, rather than appear only under one particular phase correction.

E.4. Unified three-dimensional reconstruction formula

Let 
𝑅
𝑗
𝑖
(
𝑓
ℓ
)
R
ji
	​

(f
ℓ
	​

) be the calibrated, background-suppressed physical-frequency response.

Define the migrated complex contribution:

𝑣
𝑗
𝑖
(
𝑝
)
=
∑
ℓ
𝑊
ℓ
𝑅
𝑗
𝑖
(
𝑓
ℓ
)
𝑒
𝑗
2
𝜋
𝑓
ℓ
𝜏
𝑗
𝑖
(
𝑝
)
v
ji
	​

(p)=
ℓ
∑
	​

W
ℓ
	​

R
ji
	​

(f
ℓ
	​

)e
j2πf
ℓ
	​

τ
ji
	​

(p)
	​


with exact bistatic or wall-aware delays.

This can be evaluated efficiently using a baseband inverse Fourier transform:

𝑢
𝑗
𝑖
(
𝑡
)
=
∑
ℓ
𝑊
ℓ
𝑅
𝑗
𝑖
(
𝑓
ℓ
)
𝑒
𝑗
2
𝜋
(
𝑓
ℓ
−
𝑓
𝑐
𝑅
)
𝑡
,
u
ji
	​

(t)=
ℓ
∑
	​

W
ℓ
	​

R
ji
	​

(f
ℓ
	​

)e
j2π(f
ℓ
	​

−f
c
R
	​

)t
,
𝑣
𝑗
𝑖
(
𝑝
)
=
𝑢
𝑗
𝑖
(
𝜏
𝑗
𝑖
)
𝑒
𝑗
2
𝜋
𝑓
𝑐
𝑅
𝜏
𝑗
𝑖
.
v
ji
	​

(p)=u
ji
	​

(τ
ji
	​

)e
j2πf
c
R
	​

τ
ji
	​

.

This explicitly avoids double-counting the carrier phase.

The normalized per-shot image is

𝐴
𝑗
(
𝑝
)
=
∑
𝑖
𝑤
𝑗
𝑖
(
𝑝
)
𝑣
𝑗
𝑖
(
𝑝
)
∑
𝑖
𝑤
𝑗
𝑖
(
𝑝
)
+
𝜖
.
A
j
	​

(p)=
∑
i
	​

w
ji
	​

(p)+ϵ
∑
i
	​

w
ji
	​

(p)v
ji
	​

(p)
	​

.

If within-shot phase coherence is not validated, replace the complex sum by an envelope sum.

For aperture blocks 
𝐵
𝑏
B
b
	​

,

𝐴
𝑏
(
𝑝
)
=
∑
𝑗
∈
𝐵
𝑏
𝑞
𝑗
𝐴
𝑗
(
𝑝
)
∑
𝑗
∈
𝐵
𝑏
𝑞
𝑗
+
𝜖
.
A
b
	​

(p)=
∑
j∈B
b
	​

	​

q
j
	​

+ϵ
∑
j∈B
b
	​

	​

q
j
	​

A
j
	​

(p)
	​

.

The recommended final intensity volume is

𝐼
3
D
(
𝑝
)
=
∑
𝑏
𝑄
𝑏
∣
𝐴
𝑏
(
𝑝
)
∣
2
∑
𝑏
𝑄
𝑏
+
𝜖
.
I
3D
	​

(p)=
∑
b
	​

Q
b
	​

+ϵ
∑
b
	​

Q
b
	​

∣A
b
	​

(p)∣
2
	​

	​

.
	​


This framework includes three special cases:

Block size

	

Reconstruction




1 shot

	

Incoherent multi-shot fusion




4–8 shots

	

Local coherent aperture, robust block fusion




All shots

	

Full coherent synthetic-aperture BP

Compare these variants using localization consistency, peak-to-sidelobe ratio, SCR and wall or target focus.

E.5. Q3.1 — wall-scene reconstruction

Use the specified volume:

𝑥
∈
[
−
20
,
140
]
,
 
𝑦
∈
[
0
,
250
]
,
 
𝑧
∈
[
20
,
80
]
 
c
m
x∈[−20,140], y∈[0,250], z∈[20,80] cm
	​


Recommended algorithm:

Process the 33 chronologically ordered measurements using the common calibration and suppression chain.

Apply the Q2.1 gain and exact bistatic delays using all 63 receivers.

Reconstruct a preliminary volume with 2 cm isotropic grid spacing.

Test coherence and combine shots using the aperture-block method.

Extract front and rear wall surfaces using depth-direction local maxima.

Fit each surface with robust plane regression and refine around it using a 1 cm grid.

Represent the two walls as

Π
𝑚
:
𝑦
=
𝑎
𝑚
𝑥
+
𝑏
𝑚
𝑧
+
𝑑
𝑚
,
𝑚
=
𝐴
,
𝐵
.
Π
m
	​

:y=a
m
	​

x+b
m
	​

z+d
m
	​

,m=A,B.

The plane normal is

𝑛
𝑚
=
(
−
𝑎
𝑚
,
1
,
−
𝑏
𝑚
)
𝑎
𝑚
2
+
𝑏
𝑚
2
+
1
.
n
m
	​

=
a
m
2
	​

+b
m
2
	​

+1
	​

(−a
m
	​

,1,−b
m
	​

)
	​

.

Report:

Apparent depth 
𝑑
𝑚
d
m
	​

, and corrected depth if permittivity is established.

Horizontal and vertical orientation angles.

RMS surface-fitting residual.

Detected surface coverage.

Rear-wall SCR before and after enhancement.

The 2 cm initial grid contains 
81
×
126
×
31
=
316,386
81×126×31=316,386 voxels.

For publication, show orthogonal slices, maximum-intensity projections and the extracted wall surfaces.

E.6. Q3.2 — metal-target reconstruction

Use the separate specified volume:

𝑥
∈
[
0
,
130
]
,
 
𝑦
∈
[
0
,
250
]
,
 
𝑧
∈
[
20
,
80
]
 
c
m
x∈[0,130], y∈[0,250], z∈[20,80] cm
	​


with

𝑥
𝑗
=
0.05
(
𝑗
−
1
)
,
𝑗
=
1
,
…
,
27.
x
j
	​

=0.05(j−1),j=1,…,27.

The 2 cm grid contains 
66
×
126
×
31
=
257,796
66×126×31=257,796 voxels.

Unlike Q3.1, the walls are nuisance reflectors here. Apply the validated background-projection strategy from Q-B where appropriate.

Reconstruct using the following procedure:

Form an incoherent reference volume.

Identify provisional localized peaks after suppressing extended wall-like responses.

Test local and full-aperture coherence around these candidates.

Reconstruct the final hybrid or coherent volume.

Apply locally adaptive background thresholding and extract 3D connected components.

Refine the components on a 1 cm grid and verify their persistence in odd/even shot subsets.

An initial candidate threshold is

𝐼
(
𝑝
)
>
median
⁡
Ω
𝐶
𝐼
+
5
(
1.4826
)
MAD
⁡
Ω
𝐶
𝐼
,
I(p)>median
Ω
C
	​

	​

I+5(1.4826)MAD
Ω
C
	​

	​

I,

with the threshold multiplier selected on calibration/control regions rather than tuned to the desired number of targets.

For component 
Ω
𝑘
Ω
k
	​

, estimate its intensity-weighted location:

𝑝
^
𝑘
=
∑
𝑝
∈
Ω
𝑘
𝐼
2
(
𝑝
)
𝑝
∑
𝑝
∈
Ω
𝑘
𝐼
2
(
𝑝
)
.
p
	​

k
	​

=
∑
p∈Ω
k
	​

	​

I
2
(p)
∑
p∈Ω
k
	​

	​

I
2
(p)p
	​

.

Calculate its weighted spatial covariance

Σ
𝑘
=
∑
𝑝
∈
Ω
𝑘
𝐼
2
(
𝑝
)
(
𝑝
−
𝑝
^
𝑘
)
(
𝑝
−
𝑝
^
𝑘
)
𝑇
∑
𝑝
∈
Ω
𝑘
𝐼
2
(
𝑝
)
.
Σ
k
	​

=
∑
p∈Ω
k
	​

	​

I
2
(p)
∑
p∈Ω
k
	​

	​

I
2
(p)(p−
p
	​

k
	​

)(p−
p
	​

k
	​

)
T
	​

.

Eigenvectors of 
Σ
𝑘
Σ
k
	​

 describe the principal spatial orientations. Use them, together with component extents and the scene description, to distinguish a pole-like response from the shovel-like response, where resolution permits.

The final results table should have the following form:

Target

	

𝑥
x (cm)

	

𝑦
y (cm)

	

𝑧
z (cm)

	

Bounding extent

	

SCR

	

Split-aperture discrepancy




Metal pole

	

Measured

	

Measured

	

Measured

	

Measured

	

Measured

	

Measured




Metal shovel

	

Measured

	

Measured

	

Measured

	

Measured

	

Measured

	

Measured

Do not assign precise coordinates or claim successful target separation until the volume actually supports those conclusions.

E.7. Required implementation changes

The existing imaging.py is a useful starting point, but it is currently an envelope-based, single-position 2D implementation.

Issue

	

Change




FFT lag origin

	

Correct unshifted correlation indexing




Envelope

	

Use an analytic envelope, not simply absolute real samples




Channel calibration

	

Explicitly apply frequency-dependent corrections




Physical RF phase

	

Implement second-Nyquist-zone mapping




Geometry

	

Use Tx-relative coordinates and timestamp-indexed translation




Imaging

	

Extend pixel grid to 3D voxel grid




Inter-shot integration

	

Implement envelope, coherent and hybrid variants




Computational complexity

	

Precompute interpolable traces and process voxel chunks

Do not describe the currently committed imaging.py function itself as coherent backprojection. The separate coherent experiments you reported may be valid, but that implementation does not perform them.

Recommended experimental priorities

Given the contest time budget, I would proceed in the following order:

Priority

	

Task

	

Deliverable




P0

	

Correct lag indexing, calibration application and RF phase conventions

	

Reproducible common processing chain




P0

	

Establish calibration/test splits

	

Defensible Q1 accuracy statistics




P1

	

Test rear-wall nuisance projection

	

Metal-plate recovery or quantified failure




P1

	

Implement capped TVG and row-4 migration

	

Complete Q2 images and visibility metrics




P1

	

Reconstruct incoherent 3D volumes

	

Baseline answers to both Q3 tasks




P2

	

Validate inter-shot coherence and aperture blocks

	

Higher-resolution reconstruction where supported




P3

	

Sparse inversion

	

Optional improvement if evidence justifies it

The central contribution of the paper should be the unified geometry-aware reconstruction model:

Calibration
→
Clutter suppression
→
Distance compensation
→
Bistatic migration
Calibration→Clutter suppression→Distance compensation→Bistatic migration
	​


This is sufficiently substantial for a graduate-level mathematical-contest paper without adding unnecessary machine-learning methods.

Verification boundary: I inspected all the requested text files, source code and figures through GitHub. I did not rerun the raw radar acquisitions. The Q2/Q3 algorithms, gain limits, coherence thresholds, grid settings and row selection above are proposed design decisions, not measured results. The reporting discrepancies identified in Q1 should be reconciled before submission, particularly the distinction between regression residuals and genuine held-out ranging errors.