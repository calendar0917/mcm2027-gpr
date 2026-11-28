Referee assessment

The data establish accurate plane localisation under the corrected geometry, but stage invariance and depth reproducibility do not, by themselves, establish the physical origin of a ridge. The 1.54 cm residual scatter is a localisation precision, not a two-reflector resolution limit or a universal uncertainty on ridge displacement.

(a) Discriminating observable: receiver-baseline differential group delay

Return to the complex, unmigrated channel data. The most promising unused observable is the wavefront curvature of the far-band residual, rather than another measurement of its migrated peak.

For a plane at physical depth 
𝑌
Y, with transmitter–receiver baseline 
𝑏
𝑖
b
i
	​

,

𝜏
𝑖
(
𝑌
)
−
𝜏
0
(
𝑌
)
=
𝑏
𝑖
2
+
4
𝑌
2
−
2
𝑌
𝑐
.
τ
i
	​

(Y)−τ
0
	​

(Y)=
c
b
i
2
	​

+4Y
2
	​

−2Y
	​

.

Its leading-order curvature is

𝜅
(
𝑌
)
=
∂
𝜏
∂
𝑏
2
≃
1
4
𝑐
𝑌
.
κ(Y)=
∂b
2
∂τ
	​

≃
4cY
1
	​

.

Estimate this from cross-spectral phase slopes after subtracting the calibrated background and fitted front-wall response. Compare the measured curvature and cross-channel delay residuals against the known-distance controls.

Hypothesis

	

Expected observable




Genuine second wall

	

Residual curvature consistent with 
𝜅
(
𝑌
𝐵
)
κ(Y
B
	​

), with small cross-channel delay errors.




Front-wall cancellation or sidelobe

	

Residual follows 
𝜅
(
𝑌
𝐴
)
κ(Y
A
	​

), or disappears after accurate front-wall subtraction.




Illumination/aperture structure

	

No necessary agreement with 
𝜅
(
𝑌
𝐵
)
κ(Y
B
	​

); potentially stronger agreement with metal or empty-field channel signatures.

Data required: the 33 wall shots, 27 metal shots, 10 empty-field groups and 20 known-distance groups, retaining complex frequency-domain information and individual receiver identities. Use calibrated physical distances rather than substituting apparent depths directly.

An additional validation is to fit the candidate plane on one receiver subset and predict its complex response on held-out receivers and frequency bands.

Conjecture: this could discriminate the mechanisms if their channel-domain signatures differ sufficiently. The demonstrated 7 ps agreement is encouraging, but it was obtained on strong known echoes and cannot automatically be assigned to the weaker far-band residual. Instrumental multipath could also reproduce a plane-like wavefront.

(b) Redesigning the coherence test

Consequence: adjacent-stage differencing cannot distinguish two genuinely stage-invariant mechanisms.

Define

𝐷
𝑗
(
𝑦
)
=
𝑃
𝑗
+
1
(
𝑦
)
−
𝑃
𝑗
(
𝑦
)
.
D
j
	​

(y)=P
j+1
	​

(y)−P
j
	​

(y).

Mechanism

	

Expected 
𝐷
𝑗
D
j
	​





Infinite parallel reflector

	

0




Stage-invariant instrumental structure

	

0




Finite reflector with changing illumination

	

Potentially nonzero

Furthermore, coherently stacking adjacent differences merely telescopes:

1
32
∑
𝑗
=
1
32
𝐷
𝑗
=
𝑃
33
−
𝑃
1
32
.
32
1
	​

j=1
∑
32
	​

D
j
	​

=
32
P
33
	​

−P
1
	​

	​

.

Instead, I recommend two tests.

1. Stage-dependent residual energy

𝐸
𝐵
=
1
33
∑
𝑗
∫
𝐵
∣
𝑃
𝑗
(
𝑦
)
−
𝑃
‾
(
𝑦
)
∣
2
 
𝑑
𝑦
.
E
B
	​

=
33
1
	​

j
∑
	​

∫
B
	​

∣P
j
	​

(y)−
P
(y)∣
2
dy.

Compare this against:

Empty-field and metal-scene residual energy, amplitude-normalised.

Synthetic infinite-plane injections.

Synthetic finite-plane injections incorporating changing aperture illumination.

Conjecture: excess residual energy matching the finite-plane prediction could support a physical reflector. A null result cannot exclude an extended wall.

2. Reference-subtracted coherent detection

Construct

𝑅
𝑗
=
𝑃
𝑗
−
𝑔
^
𝑃
r
e
f
,
𝑗
−
𝑄
^
𝐴
,
R
j
	​

=P
j
	​

−
g
^
	​

P
ref,j
	​

−
Q
^
	​

A
	​

,

using independently calibrated nuisance templates. Test whether the remaining coherent component satisfies the receiver-domain plane-delay law from (a). Compare against identically processed controls and synthetic injections of comparable amplitude.

This changes the question from is the ridge coherent? to is there coherent plane-like energy unexplained by the measured nuisance structure?

The fundamental limitation is identifiability: if both mechanisms produce the same complex data, no stage-domain transformation can separate them. A controlled standoff perturbation would provide stronger discrimination: a physical reflector should shift by approximately 
2
Δ
𝑌
/
𝑐
2ΔY/c in delay, whereas a strictly instrument-fixed structure should not. The known-distance groups validate this principle, but do not constitute that intervention on the disputed scene.

(c) Can the two-parameter counter-model be excluded?

No—not from the supplied statistics. However, the width and depth discrepancies provide a directly testable joint rejection criterion.

Fit the specified null model:

𝐻
0
:
𝑃
𝑊
=
𝑔
𝑃
𝑀
+
𝑎
𝑞
𝐴
,
H
0
	​

:P
W
	​

=gP
M
	​

+aq
A
	​

,

where 
𝑞
𝐴
q
A
	​

 is the fixed front-wall template.

Generate the fitted null profile and measure its peak depth 
𝑦
^
0
y
^
	​

0
	​

 and width 
𝑤
^
0
w
^
0
	​

 using exactly the original extraction algorithm.

Define

𝑑
=
(
𝑦
^
𝑊
−
𝑦
^
0


𝑤
^
𝑊
−
𝑤
^
0
)
,
𝑇
=
𝑑
⊤
Σ
𝑑
−
1
𝑑
.
d=(
y
^
	​

W
	​

−
y
^
	​

0
	​

w
^
W
	​

−
w
^
0
	​

	​

),T=d
⊤
Σ
d
−1
	​

d.

If the counter-model predicts the original metal ridge unchanged, the observed discrepancy vector is approximately

𝑑
=
(
±
3.75


15
)
cm
.
d=(
±3.75
15
	​

)cm.

Under an unbiased, approximately Gaussian null with known covariance,

𝑇
∼
𝜒
2
2
.
T∼χ
2
2
	​

.

Reject at the proposed 5% significance level if

𝑇
>
5.99
.
T>5.99
	​

.

Numbers still required:

Actual null-predicted depth and width.

Variance of the depth discrepancy.

Variance of the width discrepancy.

Covariance between those discrepancies.

Preferably, estimate the null distribution through a block bootstrap or calibrated null simulation, refitting both parameters and repeating peak extraction on every replicate. Preserve receiver, frequency and stage correlations, and propagate uncertainty in the metal and front-wall templates. If the band was selected retrospectively, reproduce that selection too.

The 1.54 cm known-wall residual cannot simply substitute for the depth-discrepancy standard deviation. Nor are 33 highly coherent shots 33 independent measurements of systematic uncertainty.

Referee verdict: prioritise receiver-domain wavefront discrimination and formal counter-model rejection. The second-wall interpretation remains a conjecture; the two-parameter alternative remains statistically unexcluded. Rejecting that particular alternative would still not, by itself, prove the existence of a second wall.