1. Revised grades

Grading against the previous review criteria, since the original competition questions are not reproduced verbatim.

Sub-problem

	

Grade

	

Reason




1.1

	

ANSWERED

	

Wall-distance estimation is quantitatively validated across 20 known standoffs; distinguish calibrated RMSE from raw regression residuals.




1.2

	

ANSWERED

	

Coherent metal-plate reprocessing provides sufficient empirical validation, including maximum error and systematic bias.




1.3

	

ANSWERED

	

Per-channel delay residuals and echo coherence provide quantitative timing validation.




2.1

	

PARTIAL

	

Direct-wave suppression and echo preservation are established, but the range-gain validation remains incomplete.




2.2

	

PARTIAL

	

B's non-detection is defensible, but A remains ambiguously located and the physical depth correction is unresolved.




3.1

	

ANSWERED

	

Actual 3-D reconstruction, spatial projections and quantitative analysis now constitute an answer, albeit a negative one.




3.2

	

PARTIAL

	

Separate non-localisation conclusions are defensible, but the claimed 2 dB detection limit is not experimentally established.

Total: 4 ANSWERED, 3 PARTIAL, 0 DODGED.

Two remaining technical problems should not be overlooked:

If the gain is purely multiplicative at the evaluation stage, dividing it out at identical fixed coordinates should reproduce the ungained ratio. The discrepancy between 1.69 and 1.47 still requires explanation. If gain is applied before migration, output-level division may not be a valid inverse.

The injection tests establish consistency with the assumed forward model. They do not justify the categorical statement that the −11.4 cm measured bias is not attributable to the operator under real acquisition conditions.

2. Is the negative answer to 3.2 defensible?

Yes as a non-localisation result. No as a calibrated detection limit.

The four operators are not four independent experiments. They process substantially the same observations, while the 12-period averaging adds practically no independent information.

Furthermore, the statement that target-scene contrast never exceeds wall-scene contrast is numerically false: at x = 0.40 m, 0.80 dB exceeds 0.69 dB. That difference is not convincing detection evidence, but the statement must be corrected.

There is one remaining cheap experiment worth conducting, assuming the wall-only and metal-target acquisitions have matching geometry.

Registered complex differential back-projection

Register the wall-only and metal-target records using the direct wave or another target-free reference window.

Estimate constrained per-channel amplitude, phase and timing corrections using only that reference.

Subtract the registered complex wall-only record from the metal-target record before migration.

Apply the existing coherent 3-D back-projection to the differential residual.

Evaluate the cylinder and shovel search regions separately, against a null residual obtained from independent wall-only acquisitions, if available.

Conjecture: The metal echoes may be obscured by reproducible wall clutter rather than being intrinsically unrecoverable. Complex subtraction could expose them where changing reconstruction operators cannot.

This experiment changes the input information rather than merely changing the imaging operator.

If no stable, spatially concentrated peak emerges after registration and subtraction, stop attempting localisation. Another migration variant is unlikely to justify its cost.

3. Weakest remaining claim and best use of six hours

Weakest claim: The assertion that a target requires approximately 2 dB local contrast to be distinguishable is unsupported because four wall-control box measurements do not establish a statistical detection threshold or minimum detectable target strength.

Single highest-value change: controlled differential injection-recovery experiment

Combine the differential reconstruction above with an amplitude-swept synthetic injection into the real differential residual.

Time budget

	

Task




1 hour

	

Register and subtract matched scene records.




1 hour

	

Reconstruct differential volume and inspect both target regions.




2 hours

	

Sweep injected target amplitudes and positions; measure recovery against available null controls.




1 hour

	

Produce contrast-versus-recovery and localisation-error plots.




1 hour

	

Revise conclusions and audit numerical consistency.

Use a predefined detection statistic, localisation tolerance and false-positive criterion. Do not tune the criterion retrospectively to make a candidate peak pass.

If independent null records are unavailable, explicitly describe the resulting threshold as empirical and conditional on the available control, not a statistically calibrated detection limit. Synthetic point-target recovery also does not establish detectability for arbitrary extended metal objects.

The experiment has two useful outcomes:

Positive: recover a defensible candidate position for either metal object.

Negative: quantify the strength of a modelled target that the existing acquisition and reconstruction pipeline can recover under measured clutter.

Either outcome materially strengthens 3.2. Spending the remaining six hours on another reconstruction operator, finer search grids or additional noise-free injection tests would be a lower-value use of time.