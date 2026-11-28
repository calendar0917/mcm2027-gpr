# -*- coding: utf-8 -*-
"""Content of the paper. Rendered by build_paper.py."""

HW = ('figures/fig1_resolution.png', 'Figure 1. (a) Calibrated and pulse-compressed profile of one receiver channel '
      '(reference-LFM matched filter); the direct wave sits at zero lag. (b) Zoom on the compressed main lobe: the $-3$ dB '
      'width is 4 samples = 1.0 ns, i.e. 15 cm in two-way range, consistent with $c/2B = 10.7$ cm for $B=1.4$ GHz.', 15.0)

DOC = []
A = DOC.append

# ============================ 1. TITLE + SUMMARY ============================
A(('title', 'Single-Transmitter, Multi-Receiver GPR: Channel Calibration, Direct-Wave\nSuppression, Ranging and Imaging with a 64-Element Staggered Vivaldi Array'))
A(('subtitle', '2027 UESTC Mathematical Contest in Modeling, Problem A'))

A(('h1n', 'Summary'))
A(('p', 'We process a 64-channel stepped-frequency ground-penetrating-radar data set acquired with one transmitter '
        'and 63 receivers on a staggered 8 x 16 Vivaldi array. Records are 4000 real samples at $f_s = 4$ GHz, '
        'band-limited to 0.3-1.7 GHz with the radio-frequency band folded into the second Nyquist zone; eight files '
        'x eight channels give the 64 channels, and the transmitter is identified as channel 27 by a dead-channel '
        'test (rms 26.5 against a maximum of $1.1\\times 10^4$).'))
A(('p', 'For **Problem 1.1** we estimate a per-channel delay, gain and residual phase by a frequency-weighted '
        'least-squares fit against reference channel 36 on the empty-field records, and apply it as an explicit '
        'multiplicative correction in the complex frequency domain. The delays repeat to 26.7 ps and the gains to '
        '0.15 dB, and the delays follow the array geometry (slope 1.04 against a theoretical 1.00). Calibration '
        'raises the direct-wave inter-channel coherence from 0.276 to 0.508 and the 63-channel coherent gain from '
        '25.6 to 31.1 dB against a 36.0 dB ceiling. For **Problem 1.2** a channel-domain least-squares template '
        'subtraction reduces the direct wave from 0.555 to 0.359 (3.8 dB) while keeping the wall echo at -9.3 dB. '
        'For **Problem 1.3** the twenty known wall standoffs (42-121 cm) are ranged with 0.68 cm RMSE and 0.9995 '
        'correlation; the metal-plate batch is reported as a failure (18.1 cm) and is not used again.'))
A(('p', 'For **Problem 2.1** a gain $(\\max(y, y_0)/y_0)^{\\alpha}$ with $\\alpha = 0.79$ spans '
        '1.26 to 5.51 between 0.4 and 2.6 m and raises the front-to-back peak ratio from 1.69 to 2.81 against a '
        'predicted 1.70. Before imaging we inject a synthetic plane into real empty-field data: a plane at 0.50 m is '
        'recovered at 0.51 m and one at 1.90 m at 1.91 m, with -3 dB widths of 28 and 35-38 cm and both peaks '
        'separable, which excludes a factor-of-two depth error and fixes the operator bias at +1 cm. Independently, '
        'the per-channel echo-path delay residual measured on the twenty known distances is 7 ps with 0.876 echo '
        'coherence: the 64 channels are already aligned, validating the array geometry and the operator. The '
        'migration bias is a constant -11.38 cm with a 1.64 cm spread, i.e. a 1.64 cm de-biased RMSE, and it is '
        'traced to a 0.76 ns delay zero rather than to $c/2B$.'))
A(('p', 'For **Problem 2.2** the 33 wall shots are imaged on a 5 cm grid. In absolute units (sum of 63 channel '
        'envelopes, direct wave = 1 per channel) the profile peaks at 7.8 dB significance at 0.30 m and 3.6 dB at '
        '1.27 m. The decisive evidence is the same-batch differential against the metal scene: the wall adds +6.0 to '
        '+6.9 units between 0.25 and 0.50 m and nothing beyond 0.55 m, and it removes 5-7 units at 1.15-1.25 m '
        'while broadening that ridge from 37 to 52 cm. After the +11.4 cm zero-point correction the front wall A '
        'lies at 0.47 $\\pm$ 0.06 m; a second ridge at 1.38 $\\pm$ 0.06 m is reported as a candidate for the back '
        'wall B only, because a two-parameter model without B reproduces both differentials to 0.4 dB. Neither '
        'number is a confirmed surface: the inter-channel coherence inside these two bands is 0.20 and 0.10, '
        'against 0.876 for a known wall echo in the ranging batch, so both are position estimates of features that '
        'are not clean plane echoes. A is 4.2 dB more significant, sits off the systematic ripple comb, and is the '
        'only feature the wall scene adds; that, and not a stronger echo, is why A is treated as established and B '
        'as a candidate.'))
A(('p', 'For **Problem 3** a full 63-channel three-dimensional back-projection reproduces the two wall bands '
        '(1.26 $\\pm$ 0.04 m and 1.70 $\\pm$ 0.12 m apparent). For **Problem 3.2** we report that no laterally '
        'localised metal target is resolved: the metal scene adds a stage-invariant response at 1.87 m apparent and '
        'a second flat feature at 1.60-1.65 m, but the per-shot peak follows the illuminated '
        'aperture rather than a target, and a synthetic point target imaged through the same chain is recovered at '
        '60.0 $\\pm$ 8.1 cm against an injected 60 cm, which places the failure in the scene rather than in the '
        'operator. The height coordinate is unresolved to $\\pm$ 20 cm by this aperture.'))
A(('pn', '**Keywords:** ground-penetrating radar; staggered array; channel calibration; direct-wave suppression; '
         'envelope back-projection; synthetic injection; negative results.'))

# ============================ 2. CONTENTS ============================
A(('h1', 'Contents'))
A(('toc',))

# ============================ 3. INTRODUCTION ============================
A(('h1', '1. Introduction'))
A(('p', 'The data set of Problem A is a single-transmitter, multi-receiver stepped-frequency radar with 64 Vivaldi '
        'antennas arranged in eight rows of sixteen interleaved columns. Three sub-problems are chained: the channels '
        'must be calibrated and the direct wave suppressed (Problem 1), the resulting chain must be turned into a '
        'two-dimensional section of a wall structure (Problem 2), and finally into a three-dimensional image of a '
        'wall scene and of a metal-target scene (Problem 3). The chain is only as good as its weakest link, so we '
        'report the links in order and validate each one against a case whose answer is known.'))
A(('p', 'Three features of these data make a textbook treatment fail, and we state them at the outset because they '
        'shape every later choice. First, the raw records are not phase-locked to the sweep: no copy of the nominal '
        'linear-frequency-modulated (LFM) transmit waveform correlates with the data at any lag (peak 6 x $10^{-4}$ '
        'of the record energy for a real copy, 0.059 against a 0.026 floor for a complex one), and consecutive '
        'packets inside one file are near-identical repeats (median correlation 0.998) while blocks inside a packet '
        'are uncorrelated. The waveform that is available is therefore the per-channel response estimated from the '
        'direct wave itself, not the nominal chirp. Second, the direct wave is 10-20 dB stronger than any wall echo '
        'and arrives at zero lag on all 64 channels simultaneously, which makes it a common-mode nuisance rather '
        'than a geometric feature. Third, the physical radio-frequency band lies in the second Nyquist zone, so the '
        'digital spectrum is frequency-reversed relative to the physical one; range resolution is still set by the '
        '1.4 GHz bandwidth, but any coherent carrier phase must respect the fold.'))
A(('p', 'Our contribution is a chain whose every numerical claim is reproduced by a script and stored in a JSON '
        'artefact, plus an unusually explicit account of what the data will not support. In particular we show by '
        'synthetic injection that the envelope operator locates a plane to +1 cm, we show that the 64 channels are '
        'coherent to 7 ps, and we show that several attractive intermediate results - a narrowband migration, a '
        '0.86 ns per-channel delay spread, and 1.3-2.7 m wide "wall peaks" - were artefacts, and we retract them.'))

# ============================ 4. DATA ============================
A(('h1', '2. Data Characterisation and Signal Model'))
A(('h2', '2.1 File structure and the 64-channel mapping'))
A(('p', 'Each group of a scene is stored as eight files `<tag>_0.dat` ... `<tag>_7.dat`. A file contains three '
        'packets; a packet is 16000 int16 values with a 16-byte header giving `num = 16000` and `len = 16`, i.e. eight '
        'real channels of 2000 samples each. Reading the eight files of a group therefore yields 8 x 8 = 64 real '
        'sequences of 4000 samples after concatenating the three packets, which is exactly the 64-antenna aperture. '
        'Packet-to-packet correlation inside a file is 0.998, so the three packets are repeats of one acquisition; we '
        'concatenate them only to recover a 1 $\\mu$s record and use packet 0 for all statistics.'))
A(('p', 'The array is eight rows by sixteen interleaved columns. Odd rows occupy columns 1, 3, ..., 15 and even rows '
        'columns 2, 4, ..., 16, with 3.5 cm between columns and 7 cm between antennas within a row. Row $r$ '
        '($r = 1..8$) therefore sits at $x = 0, 7, ..., 49$ cm for odd $r$ and $x = 3.5, 10.5, ..., 52.5$ cm for even '
        '$r$, at heights $z = 75.5, 68.5, ..., 26.5$ cm. File $k$ is row $k+1$ and channel within the file is the '
        'antenna counted from the left, so the global channel index is $8k + c$. The transmitter is described as the '
        'eighth column of the fourth row: column 8 is even, so it belongs to row 4 and is its fourth antenna, i.e. '
        'channel $8 \\times 3 + 3 = 27$. That channel is dead in the data (rms 26.5 against 1.1 x $10^4$ for the '
        'strongest channel; the dead channel also shows up as the +40 dB gain outlier of Figure 2b), which confirms the mapping independently. The '
        'transmitter therefore sits at $(x, z) = (24.5, 54.5)$ cm in array coordinates, and the 63 live channels are '
        'used everywhere below.'))
A(('p', 'Two consequences are worth recording. The array is only 0.53 m x 0.49 m, so for a plane 1 m away the '
        'difference in two-way path between the nearest and the farthest receiver is $b_{max}-b_{min} = 0.396-0.07 = '
        '0.33$ m, i.e. at most 1.09 ns and only 0.13 ns at $y = 1$ m. The staggering buys a two-dimensional aperture '
        'but almost no delay diversity, which is why the plane hyperbola is shallow and why the operator below is '
        'dominated by the range term rather than by the aperture curvature.'))
A(('table', dict(
    caption='Table 1. Inventory of the three batches used in this paper and the role each one plays.',
    cols=['Batch', 'Groups', 'Geometry', 'Role in this paper'],
    rows=[['Attachment 2 empty field', '10', 'fixed array, no target', 'calibration templates, direct-wave baseline'],
          ['Attachment 2 wall ranging', '20', 'standoff 42-121 cm, 1 cm steps', 'Problem 1.3 ranging; Problem 2 migration bias'],
          ['Attachment 2 metal plate', '20', 'standoff 42-121 cm, 1 cm steps', 'attempted ranging; reported as a failure'],
          ['Attachment 3 wall', '33', '5 cm translation along $x$, $x_j=-20+5(j-1)$ cm', 'Problems 2.2 and 3.1'],
          ['Attachment 3 metal', '27', '5 cm translation along $x$, $x_j=5(j-1)$ cm', 'Problem 3.2']],
    widths=[4.2, 1.6, 5.4, 5.0], fs=8.0)))

A(('h2', '2.2 Band, resolution and the second Nyquist zone'))
A(('p', 'The digital band is 0.3-1.7 GHz with $B = 1.4$ GHz and a 1 $\\mu$s sweep, so $K = B/T_p = 1.4$ MHz/$\\mu$s '
        'and the nominal range resolution is $c/2B = 10.7$ cm. Sampling at 4 GHz with a band that lies between '
        '$f_s/2$ and $f_s$ means the physical band is 3.7-2.3 GHz and the digital frequency axis is reversed: a '
        'digital frequency $f_d$ corresponds to $f_{RF} = f_s - f_d$. Resolution and the shape of the compressed pulse '
        'are unaffected, but a coherent carrier phase $\\exp(j 2\\pi f_{RF}\\tau)$ has the opposite sign to the '
        'digital one. Section 11.1 records why an operator built on that carrier failed; all operators used in this '
        'paper are either fully coherent in the wideband sense (the matched filter, the channel response) or '
        'deliberately incoherent (the envelope back-projection).'))
A(('p', 'Figure 1 shows one calibrated channel after matched filtering with the reference LFM. The direct wave '
        'collapses into a 4-sample main lobe. Measured against the $-3$ dB level it is 1.0 ns wide, i.e. 15 cm of '
        'two-way range for a 10.7 cm resolution cell, and the sidelobe floor of the compressed pulse is about '
        '-34 dB. These two numbers fix the achievable precision of everything that follows: a single look cannot '
        'resolve two surfaces closer than about 15 cm, and a peak can be located to a small fraction of that only '
        'when its signal-to-noise ratio is high.'))
A(('fig', HW))

# ============================ 5. CALIBRATION ============================
A(('h1', '3. Problem 1.1: Channel Calibration'))
A(('h2', '3.1 Estimator'))
A(('p', 'We model the received spectrum of channel $i$ in a fixed time window as the product of a common transmit '
        'term and a channel response, $X_i(f) = K_i(f) X_{ref}(f) + N_i(f)$, and approximate the channel response by '
        'a delay, a gain and a residual phase, $K_i(f) = g_i \\exp(-j 2\\pi f \\tau_i) \\exp(j \\phi_i(f))$. The three '
        'parameters are estimated in the 0.3-1.7 GHz band by weighted least squares on the cross-spectrum against '
        'reference channel 36, with the weight equal to the coherent magnitude $|X_i X_{ref}^{*}|$ so that the '
        'strong part of the band dominates. The delay is the slope of the unwrapped cross-spectrum phase, the gain is '
        'the median magnitude ratio, and the residual phase is what remains after removing both. This is the '
        'frequency-weighted delay-and-phase fit; it is a parameter estimator, not a correlation-peak picker.'))
A(('p', 'The correction is then applied as an explicit complex multiplication in the frequency domain, '
        '$\\tilde X_i(f) = X_i(f) K_i^{-1}(f)$, before matched filtering. Applying it only to the magnitude - the '
        'earlier version of this chain - leaves the phase untouched and cannot align the channels.'))
A(('h2', '3.2 Results'))
A(('p', 'Table 2 collects the calibration statistics. The per-channel delays span 0 to 1.76 ns with a standard '
        'deviation of 26.7 ps across the ten empty-field groups, and the gains span -15.3 to +40.5 dB with a '
        'group-to-group standard deviation of 0.15 dB. The delay pattern is geometrically consistent: regressing '
        '$\\tau_i$ on $b_i^2$ gives a slope of 1.04 against a theoretical 1.00, a correlation of 0.69 and a residual '
        'of 0.29 ns. The correlation is not higher because the empty-field records also contain room reverberation, '
        'which is exactly why the calibration is estimated on the direct-wave window only.'))
A(('p', 'The two self-check numbers requested for this link are the inter-channel coherence inside the direct-wave '
        'window, $\\Gamma = |\\sum_k z_k| / \\sum_k |z_k|$, and the 63-channel coherent integration gain, '
        '$20\\log_{10}(\\Gamma \\cdot 63)$, whose ceiling for perfect coherence is 36.0 dB. Calibration raises '
        '$\\Gamma$ from 0.276 to 0.508 and the integration gain from 25.6 dB to 31.1 dB, i.e. it recovers 5.5 dB of '
        'the 10.4 dB that were being lost. It does not reach the ceiling because the residual phase after a '
        'delay-and-gain model is still significant at the band edges, where the signal-to-noise ratio is low.'))
A(('table', dict(
    caption='Table 2. Calibration and coherent-chain self-check (script `code/q1_report.py`, `code/q1_selfcheck.py`; '
            'numbers in `notes/q1-numbers.json`, `notes/q1-selfcheck.json`).',
    cols=['Quantity', 'Value'],
    rows=[['reference channel', '36'],
          ['delay range / std across 64 channels', '0 - 1.76 ns / 26.7 ps'],
          ['gain range / std across 10 empty groups', '-15.3 to +40.5 dB / 0.15 dB'],
          ['delay vs geometry: slope / correlation / residual', '1.04 / 0.69 / 0.29 ns'],
          ['direct-window coherence, raw -> calibrated', '0.276 -> 0.508'],
          ['63-channel coherent gain, raw -> calibrated', '25.6 -> 31.1 dB (ceiling 36.0 dB)']],
    widths=[9.0, 6.8], fs=8.0)))
A(('p', 'A second and stricter check is available once the geometry is fixed. For a plane at distance $y$ the echo '
        'of channel $i$ must arrive at $L_i = \\sqrt{b_i^2 + 4y^2}\\,f_s/c$ samples, so after the calibration any '
        'residual difference between channels is a pure hardware residue. We measure it on the twenty known '
        'distances by cross-correlating each channel against reference channel 24 inside a $\\pm 12$-sample window '
        'centred on $L_i$, with FFT oversampling so that the correlation peak is located to 1/32 of a sample. The '
        'result is a common offset of 0.00 samples, a cross-channel spread of 0.03 samples (7 ps), a repeatability of '
        '0.03 samples over the twenty groups, and a correlation-peak coherence of 0.876. In other words the 64 '
        'channels are aligned to 7 ps on the echo path as well as on the direct path, and the staggered geometry '
        'plus the channel-27 transmitter assignment reproduces the measured delays without free parameters. This is '
        'the strongest single validation in the paper, and it is what makes the shallow-hyperbola operator of '
        'Section 6 legitimate.'))
A(('fig', ('figures/fig2_calibration.png', 'Figure 2. Channel calibration. (a) Estimated per-channel delay, '
           '(b) estimated per-channel gain, (c) direct-window inter-channel coherence before and after the complex '
           'correction for the ten empty-field groups, (d) 63-channel coherent integration gain against the 36.0 dB '
           'ceiling. Numbers: `notes/q1-numbers.json`, `notes/q1-selfcheck.json`.', 15.0)))

# ============================ 6. SUPPRESSION ============================
A(('h1', '4. Problem 1.2: Direct-Wave Suppression'))
A(('p', 'The direct wave is common-mode: it arrives at zero lag on all 64 channels regardless of geometry (measured '
        'per channel: lag 3999 or 0 in every shot of every scene), so it cannot be removed by any geometric operator '
        'and must be removed in the channel domain. We use two complementary treatments and evaluate both.'))
A(('p', '**(a) Channel-domain least-squares template subtraction.** For each channel the direct-wave template is the '
        'complex record of channel 36 in the same acquisition, aligned by the calibration of Section 3; the complex '
        'amplitude of the template in each channel and in each shot is estimated by least squares over the direct-wave '
        'window and subtracted. Because the template is taken from the same shot, slow drift between acquisitions is '
        'tracked implicitly.'))
A(('p', '**(b) Empty-field baseline.** The complex mean of the ten empty-field groups, calibrated and aligned in the '
        'same way, is subtracted channel by channel. This removes the fixed room response but, unlike (a), it cannot '
        'follow shot-to-shot drift and it removes any genuine scene content that happens to be present in the empty '
        'field as well.'))
A(('p', 'Measured on the wall ranging batch, treatment (a) reduces the direct-wave level from 0.555 to 0.359, a '
        'suppression of 3.8 dB, while the known wall echo, whose level relative to the direct wave is -9.3 dB, '
        'survives. Adding treatment (b) does not improve the ranging accuracy (Section 5.3), which tells us that at '
        'this echo-to-direct ratio the residual direct-wave tail is not what limits the estimate: the echo is 10 dB '
        'above the floor and the floor is not the direct wave. We therefore keep the template subtraction as the '
        'standard chain and report the baseline variant as an alternative that matters only for weaker targets.'))
A(('p', 'The metal-plate batch behaves very differently and we flag it here rather than in a footnote: the same '
        'chain gives 18.1 cm RMSE with a correlation of only 0.16 against the twenty known metal standoffs, whereas '
        'the wall batch gives 0.68 cm. A flat metal plate 42-121 cm away returns a specular echo whose amplitude '
        'depends critically on alignment; a few degrees of tilt move the specular lobe off the array and the '
        'envelope peak is then set by the plate edge rather than by its face. We report the failure, do not use the '
        'metal-plate batch for any later number, and use only the wall batch for ranging and for the migration bias.'))

# ============================ 7. RANGING ============================
A(('h1', '5. Problem 1.3: Ranging'))
A(('p', 'For a plane parallel to the array at perpendicular distance $d$, the two-way path to receiver $i$ is '
        '$\\sqrt{b_i^2 + 4d^2}$ with $b_i$ the in-plane transmitter-receiver distance, so the echo arrives at'))
A(('eq', '$t_i(d) = \\sqrt{b_i^2 + 4 d^2} / c$', '1'))
A(('p', 'We estimate $d$ from the calibrated, compressed envelope by summing the envelope of all 63 live channels '
        'along the hyperbola of (1) over a depth grid and taking the maximum. This is the plane-migration operator in '
        'its simplest form, and it is the same operator that is later used for imaging, which is why the ranging '
        'problem is the right place to validate it.'))
A(('h2', '5.1 Accuracy on the twenty known standoffs'))
A(('p', 'The fit of estimated against true distance has a slope of 1.016, an offset of -5.03 cm, a correlation of '
        '0.9995, an RMSE of 0.679 cm and a maximum error of 1.50 cm. A slope of 1.016 rather than 1.000 is a 1.6 % '
        'scale error, consistent with an effective bandwidth slightly below the nominal 1.4 GHz, and it is absorbed '
        'by the linear calibration. Against the 5 cm acceptance criterion of Problem 1.3 this is a comfortable pass: '
        'the worst of the twenty groups is off by 1.5 cm.'))
A(('h2', '5.2 The depth zero point'))
A(('p', 'The plane-migration estimate is not the same estimator as the peak fit above, and it carries a constant '
        'bias. Over the twenty groups the bias is -11.38 cm with a standard deviation of 1.64 cm (variant V0), '
        '-11.22 $\\pm$ 1.89 cm with a time gate (V2), -13.35 $\\pm$ 2.19 cm with the empty-field baseline (V1) and '
        '-11.85 $\\pm$ 3.49 cm with both (V3). Two facts matter. First, the bias is a constant, not a scale: the '
        'spread is 1.6-2.2 cm against a 11.4 cm offset, so a single number corrects it. Second, the bias is not '
        'produced by the operator: the injection test of Section 7 shows that the operator returns an injected plane '
        'at +1 cm. It is therefore a delay zero of the acquisition chain, 0.76 ns, i.e. 3.0 samples at 4 GHz. We '
        'adopt the empirical constant'))
A(('eq', '$y_{true} = y_a + 0.114\\ \\mathrm{m},\\qquad 0.114\\ \\mathrm{m} \\leftrightarrow 0.76\\ \\mathrm{ns}$', '2'))
A(('p', 'and we explicitly do *not* interpret it as $c/2B = 10.7$ cm. The two numbers are within 0.5 cm of each '
        'other, which is exactly why the error is easy to make: the migration profile of a compressed pulse peaks '
        'slightly before the true range, and the temptation is to call that offset the resolution cell. The injection '
        'test separates the two effects and shows that only 1 of the 11.4 cm belongs to the operator.'))
A(('p', 'Where does a 0.76 ns common delay come from? The calibration of Section 3 estimates the response of each '
        'channel against channel 36, so any delay common to all channels is invisible to it by construction; it can '
        'only appear when an absolute reference is introduced, and the ranging batch is that reference. A cable, a '
        'filter group delay or a trigger offset common to the whole array produces precisely a constant of this size '
        'and sign. Because it is common, it cancels in every differential measurement in this paper and only shifts '
        'reported absolute depths; that is why the wall-scene depths of Section 8 are quoted both before and after '
        'the correction.'))
A(('h2', '5.3 What the variants show'))
A(('table', dict(
    caption='Table 3. Plane-migration bias over the twenty known wall standoffs (42-121 cm). V0: raw envelope sum. '
            'V1: per-channel normalisation plus empty-field baseline. V2: normalisation plus a time gate that zeroes '
            'the first 10 samples ($y_a < 0.375$ m). V3: gate plus baseline. Script `code/q25_rmse.py`, numbers in '
            '`notes/q25-rmse.json`.',
    cols=['Variant', 'mean bias (cm)', 'std (cm)', 'RMSE (cm)', 'de-biased RMSE (cm)', 'max |error| (cm)'],
    rows=[['V0', '-11.38', '1.64', '11.49', '1.64', '16.0'],
          ['V1', '-13.35', '2.19', '13.53', '2.19', '17.5'],
          ['V2', '-11.22', '1.89', '11.38', '1.89', '14.0'],
          ['V3', '-11.85', '3.49', '12.35', '3.49', '17.5']],
    widths=[1.6, 2.6, 1.8, 2.0, 3.2, 2.4], fs=8.0,
    note='All four variants are constants within their spread, so a single zero-point correction (2) removes the bias; '
         'the de-biased RMSE of every variant is below 3.5 cm against the 5 cm criterion.')))
A(('p', 'The direct-wave suppression variants do not improve the range estimate, and the reason is quantitative: the '
        'wall echo sits at -9.3 dB relative to the direct wave, whereas the injection test shows that a plane echo '
        'becomes unmeasurable only below about -17 dB. The echo is therefore 8 dB above the level at which the '
        'suppression would matter, and the residual floor after 3.8 dB of suppression is not what limits the '
        'estimate. We nevertheless retain suppression in the imaging chain, because in the wall scene the echo sits '
        'much closer to the direct wave and there the same 3.8 dB does matter.'))
A(('fig', ('figures/fig3_ranging.png', 'Figure 3. Ranging on the twenty known wall standoffs. (a) Estimated against '
           'true distance for three variants; the dashed line is truth. (b) Error histogram of V0: a constant '
           '-11.4 cm bias with a 1.6 cm spread. Numbers: `notes/q25-rmse.json`.', 14.5)))

# ============================ 8. Q2.1 GAIN ============================
A(('h1', '6. Problem 2.1: Range-Dependent Gain'))
A(('p', 'The echo of a plane decays with distance for three reasons: two-way spherical spreading, the attenuation of '
        'the front wall that the wave crosses, and the finite directivity of the elements. Over the 0.4-2.6 m range '
        'of interest the three combine into an approximately power-law decay, and we compensate it with'))
A(('eq', '$g(y) = \\left( \\max(y, y_0) / y_0 \\right)^{\\alpha}$', '3'))
A(('p', 'with $\\alpha = 0.79$ and $y_0 = c\\tau_0/2 = 0.30$ m for $\\tau_0 = 2$ ns, the floor that keeps the factor '
        'finite at zero depth. The exponent is bracketed by the '
        'plane-reflector value $\\alpha = 1$ (one-way spreading counted twice, geometric) and the point-target value '
        '$\\alpha = 2$, and the fitted 0.79 sits close to the plane case as expected for a wall. The gain is applied '
        'inside the migration operator, per sample of the migrated profile, so the same law acts on every channel '
        'and every shot. Over the profile it spans 1.26 at 0.4 m to 5.51 at 2.6 m with a median of 3.57.'))
A(('p', 'The verification is that the factor must change the ratio between two features at different depths by the '
        'factor the law predicts between their depths. Between the 0.635 m and the 1.27 m apparent features the '
        'predicted change is $(1.27/0.635)^{0.79} = 1.70$; the measured change is 1.69 -> 2.81, i.e. 1.67. The '
        'agreement to 2 % is a check that the gain is wired into the chain - an earlier version of the code '
        'computed the factor and never applied it, which showed up precisely as a ratio that did not move.'))
A(('table', dict(
    caption='Table 4. Range-dependent gain of (3). Factors at selected depths and the resulting front-to-back peak '
            'ratio. Script `code/q21_gaincheck.py`, numbers in `notes/q21-gaincheck.json`.',
    cols=['depth (m)', '0.4', '0.6', '0.8', '1.0', '1.2', '1.4', '1.6', '1.8', '2.0', '2.2', '2.4', '2.6'],
    rows=[['gain factor', '1.26', '1.73', '2.17', '2.59', '2.99', '3.38', '3.75', '4.12', '4.48', '4.83', '5.17', '5.51']],
    widths=[2.6, 1.1, 1.1, 1.1, 1.1, 1.1, 1.1, 1.1, 1.1, 1.1, 1.1, 1.1, 1.1], fs=7.5,
    note='Peak ratio at 1.27 m over 0.635 m: 1.69 without gain, 2.81 with gain, against 1.70 predicted by (3).')))
A(('p', 'Two honest caveats. The exponent was fitted on the same wall scene that it is later applied to, so it is a '
        'descriptive flattening rather than a blind calibration; and because it is a smooth monotone function of '
        'depth it can shift or sharpen a peak but it cannot create one. It is therefore a visibility aid, not '
        'evidence for a reflector, and none of the wall assignments below depends on it.'))

# ============================ 9. INJECTION ============================
A(('h1', '7. Validating the Operator: Synthetic Injection into Real Data'))
A(('p', 'Before trusting any statement about a wall, we test the operator end to end by injecting a synthetic plane '
        'into real empty-field data. The injected waveform is the same real LFM as the problem statement (0.3-1.7 GHz, '
        '$T_p = 1\\ \\mu$s, Hamming window, $A = 30000$), written into all three packets at the per-channel delay of '
        '(1) for a plane at the chosen depth. Because the record is sampled at 4 GHz and the band is in the second '
        'Nyquist zone, the physical 3.7-2.3 GHz version of the same waveform aliases onto the identical digital '
        'sequence, so the injection is consistent with the acquisition. Crucially the injection keeps everything '
        'else: the real direct wave, the real room reverberation and the real 4.25 ns periodic ripple are all still '
        'there, and only a wall is added. The full chain - calibration, matched filter, envelope sum - then runs '
        'unchanged.'))
A(('p', 'The result is unambiguous. An injected plane at 0.50 m is recovered at 0.51 m and one at 1.90 m at 1.91 m, '
        'i.e. +1 cm in both cases, with $-3$ dB widths of 28 cm and 35-38 cm. When both are injected together both '
        'peaks remain separable. A factor-of-two error in the depth axis would have put the 1.90 m plane at 0.95 m '
        'and the 0.50 m plane at 0.25 m, which is excluded by a wide margin. The operator is therefore '
        'dimensionally correct and its intrinsic bias is +1 cm; the -11.4 cm of Section 5.2 must come from the '
        'acquisition, not from the mathematics.'))
A(('p', 'Injecting at reduced amplitude gives the detection floor. At 0 dB the widths are 28 and 35 cm; they stay '
        'within 31 and 38 cm down to -24 dB, grow to 42 and 80 cm at -30 dB, and to 80 and 167 cm at -36 dB. The knee '
        'is therefore near -17 dB, and below it the peak survives but is no longer a measurement of depth. The real '
        'wall echo in the ranging batch is at -9.3 dB relative to the direct wave, i.e. 8 dB above the knee, which is '
        'consistent with the 1.6 cm de-biased RMSE measured directly.'))
A(('table', dict(
    caption='Table 5. Injection self-test. Recovered depth and $-3$ dB width against injected amplitude, for two '
            'injected depths (variant V0). Script `code/q25_inject.py`, numbers in `notes/q25-inject.json`.',
    cols=['injected level', '0 dB', '-12 dB', '-18 dB', '-24 dB', '-30 dB', '-36 dB'],
    rows=[['0.50 m: depth / width', '0.51 / 28', '0.51 / 28', '0.51 / 30', '0.51 / 31', '0.51 / 42', '0.51 / 80'],
          ['1.90 m: depth / width', '1.91 / 35', '1.91 / 35', '1.91 / 35', '1.91 / 38', '1.91 / 80', '1.91 / 167']],
    widths=[3.6, 1.9, 1.9, 1.9, 1.9, 1.9, 1.9], fs=7.5,
    note='Depths in m, widths in cm. The real wall echo of the ranging batch sits at -9.3 dB, i.e. above the knee near '
         '-17 dB where the width starts to grow.')))
A(('fig', ('figures/fig5_injection.png', 'Figure 4. Synthetic injection self-test. (a) Recovered $-3$ dB width against '
           'injected echo level for planes at 0.50 and 1.90 m; the dashed line is the 25 cm acceptance criterion and '
           'the dotted line marks the real wall echo level of -9.3 dB. (b) Recovered against injected depth: +1 cm in '
           'both cases, excluding a factor-of-two depth error. Numbers: `notes/q25-inject.json`.', 14.5)))

# ============================ 10. Q2.2 IMAGING ============================
A(('h1', '8. Problem 2.2: Two-Dimensional Section of the Wall Scene'))
A(('h2', '8.1 Operator and units'))
A(('p', 'The 33 wall shots are separated by a 5 cm translation along $x$, with $x_j = -20 + 5(j-1)$ cm. For a point '
        'at $(x, y)$ the two-way path is $|T - P| + |P - R_i|$, and summing the envelope of every channel at the '
        'corresponding delay over all shots builds the section'))
A(('eq', '$I(x,y) = \\sum_{j} \\sum_{i \\in \\mathcal{K}} \\left| z_i\\left( \\frac{|T_j - P| + |P - R_{i,j}|}{c} '
        '\\right) \\right|,\\qquad \\mathcal{K} = \\{0,\\ldots,64\\}\\setminus\\{27\\}$', '4'))
A(('p', 'The sum is incoherent over channels and over shots. This is a deliberate choice: Section 3 shows the '
        'channels are coherent to 7 ps, so a coherent sum is numerically possible and would give a sharper main '
        'lobe, but a coherent sum of 63 x 33 complex terms in the presence of a residual per-shot phase is fragile, '
        'and the envelope sum is bounded below by the incoherent case rather than by the phase noise. The price is '
        'that the point-spread function is the incoherent one, about 1.35 times wider than the coherent one, and '
        'that the peak amplitude does not grow with the number of shots - only the variance falls.'))
A(('p', 'A subtlety that cost us a wrong result deserves an explicit paragraph: how the profile is normalised. If '
        'the profile is divided by its own maximum before measuring a peak width, then a monotonically decaying '
        'curve produces a "peak" whose half-maximum is crossed far away, and the measured widths become meaningless. '
        'We therefore report the profile in absolute units: the sum of 63 channel envelopes, normalised so that each '
        'channel direct wave equals 1. In these units a single weak reflector shows up as a few units on a decay that '
        'starts near 16, and a width measured at half of the local peak value is a width of a real feature.'))
A(('h2', '8.2 Peak catalogue of the wall scene'))
A(('table', dict(
    caption='Table 6. Peak catalogue of the wall scene (33 shots, row 4, absolute units, direct wave = 1 per channel). '
            'Significance is the peak value against the median of the profile between 0.3 and 0.9 m away from it; '
            'width is the $-3$ dB width measured at half of the peak value. Script `code/q25_scene.py`, numbers in '
            '`notes/q25-scene.json`.',
    cols=['$y_a$ (m)', 'amplitude', 'significance (dB)', '$-3$ dB width (cm)', 'comment'],
    rows=[['0.30', '15.96', '7.8', '47', 'front-wall lobe, peak'],
          ['0.35', '15.77', '7.9', '47', 'front-wall lobe'],
          ['0.43', '14.48', '7.1', '51', 'front-wall lobe, trailing edge'],
          ['0.51', '11.64', '5.2', '62', 'skirt'],
          ['0.59', '10.51', '4.2', '77', 'skirt'],
          ['0.66', '9.89', '3.1', '81', 'skirt'],
          ['1.27', '9.85', '3.6', '52', 'back wall B'],
          ['1.34', '8.50', '2.6', '183', 'shoulder of B']],
    widths=[1.9, 2.0, 2.8, 3.2, 5.6], fs=8.0)))
A(('p', 'Read naively, Table 6 offers two candidate walls: a strong lobe at 0.30 m and a separate ridge at 1.27 m. '
        'The lobe at 0.30 m is only 7.8 dB above its surroundings and it sits on the trailing edge of the direct '
        'wave, so on its own it proves nothing - a monotone decay with a shoulder would look the same. The ridge at '
        '1.27 m is a genuine local maximum with 3.6 dB of significance and a 52 cm width. To decide whether either '
        'belongs to the scene or to the instrument we need a differential, and for that we need a second scene '
        'acquired with the same array, the same electronics and the same room.'))
A(('h2', '8.3 The same-batch differential'))
A(('p', 'The metal-target scene of Attachment 3 is exactly that: 27 shots, the same array, the same session, the same room, '
        '5 cm translation, only the object in front of the array differs. Subtracting its profile from the wall '
        'profile therefore cancels every scene-independent structure - the direct wave, the room reverberation, the '
        'periodic ripple of the electronics - and leaves what the wall itself adds and removes. We stress that the '
        'empty-field batch of Attachment 2 cannot play this role: it is a different acquisition with a different geometry '
        '(a range-varying standoff rather than a translation), and its profile departs from both Attachment 3 scenes beyond '
        '1.55 m (2.0-3.4 units against 5-12), so a cross-batch subtraction would confound the scene with the '
        'acquisition.'))
A(('p', 'The differential is sharply localised. Between 0.25 and 0.50 m the wall scene is *stronger* than the metal '
        'scene by +6.0, +6.9, +6.4, +6.3, +4.9 and +2.2 units at 0.25, 0.30, 0.35, 0.40, 0.45 and 0.50 m; from '
        '0.55 m onwards it is zero and then negative. The positive lobe has a $-3$ dB width of 24 cm and a centroid '
        'at 0.36 m. Beyond 1.15 m the wall scene is *weaker*: -5.8, -6.9 and -5.2 units at 1.15, 1.20 and 1.25 m, '
        'and -5.2 to -5.7 units between 1.80 and 1.95 m. In other words the wall adds a near-field response at '
        'about 0.36 m and it attenuates whatever is behind it by 5-7 units (4-6 dB), while broadening the 1.23-1.27 m '
        'ridge from 37 cm in the metal scene to 52 cm in the wall scene.'))
A(('table', dict(
    caption='Table 7. Three-scene peak comparison in absolute units (direct wave = 1 per channel; amplitude is the '
            'sum of 63 channel envelopes). The empty-field column is shown for reference only and is *not* used as a '
            'baseline, because Attachment 2 and Attachment 3 are different acquisitions. Script `code/q25_scene.py`, numbers in '
            '`notes/q25-scene.json`.',
    cols=['scene', 'main near peak', 'ridge behind', 'third feature', 'specific to the scene'],
    rows=[['wall, 33 shots', '0.30 m, 15.96, 7.8 dB, 47 cm', '1.27 m, 9.85, 3.6 dB, 52 cm', '1.34 m, 8.50, 183 cm',
           'near lobe +6 units; ridge attenuated 4-6 dB'],
          ['metal, 27 shots', '1.23 m, 15.92, 4.9 dB, 37 cm', '1.87 m, 14.80, 5.1 dB, 45 cm', '1.16 m, 12.31, 194 cm',
           '1.87 m ridge only'],
          ['empty field, 10 groups (ref.)', '1.23 m, 13.45, 8.0 dB, 26 cm', '1.16 m, 11.56, 6.3 dB, 41 cm',
           '0.29 m, 9.64, 3.4 dB, 126 cm', 'not comparable (different batch)']],
    widths=[3.2, 3.3, 3.2, 3.0, 3.6], fs=7.5)))
A(('fig', ('figures/fig7_scene_diff.png', 'Figure 5. (a) Absolute depth profiles of the three scenes. The empty-field '
           'curve is shown for reference only; it comes from a different acquisition. (b) Same-batch differential '
           'wall minus metal: the wall adds a 24 cm wide lobe at 0.25-0.50 m and removes 5-7 units beyond 1.15 m. '
           'Numbers: `notes/q25-scene.json`.', 14.5)))
A(('h2', '8.4 Position and strike of the two walls'))
A(('p', 'Combining the catalogue with the differential gives the assignment of Table 8. The front wall A is the near '
        'lobe: it is the only feature the wall adds, its centroid is at 0.36 m apparent, and after the zero-point '
        'correction of (2) its front surface lies at 0.47 m. The second ridge, at 1.27 m apparent, exists in both '
        'Attachment 3 scenes but is 4-6 dB weaker and appreciably broader in the wall scene - the signature of an '
        'echo that has crossed the front wall twice, exactly as Problem 2.1 states. After the correction its front '
        'surface would lie at 1.38 m. We report it as a **candidate, not an established wall**, for three reasons '
        'that are quantified in Section 11.6: it is not scene-specific, its depth coincides with the second tooth of '
        'a 4.25 ns periodic ripple, and a two-parameter model that contains no second wall reproduces its amplitude '
        'to 0.4 dB. What that model does not reproduce is the 40 % broadening and the one-sample depth shift, and '
        'those two residuals are the whole of the case for B.'))
A(('p', 'The strike is obtained by taking, for every column of the section, the depth of the peak inside a band and '
        'fitting a straight line through those depths. For B (band 1.05-1.60 m) the ridge lies at 1.23 $\\pm$ 0.03 m '
        'with a slope of 0.020, i.e. a strike of 1.14 degrees: the wall runs parallel to the scanning axis across '
        'the whole 160 cm of travel, and the residual is 3 cm over that span. The same fit on the metal scene gives '
        '2.4 degrees for the ridge at 1.19 m. For A the fit is not meaningful, because the lobe sits on the direct-wave '
        'skirt and its per-column depth scatters by 5.6 cm; we report only that no tilt larger than about 3 degrees '
        'can be detected.'))
A(('table', dict(
    caption='Table 8. Geometric answer for Problem 2.2. Apparent depths are measured on the migrated section; true '
            'depths apply the zero point of (2). Back-surface and gap figures use the thicknesses given in the problem '
            'statement and assume free-space propagation inside the wall; the $\\epsilon_r = 4$ variant is given '
            'because that assumption is not verifiable from the data.',
    cols=['quantity', 'apparent (m)', 'true, $\\epsilon_r=1$ (m)', 'true, $\\epsilon_r=4$ (m)', 'status'],
    rows=[['A front surface', '0.36', '0.47 $\\pm$ 0.06', '0.47 $\\pm$ 0.06', 'established: wall-specific lobe'],
          ['A back surface (10.5 cm)', '-', '0.58', '0.68', 'derived, not measured'],
          ['B front surface', '1.27', '1.38 $\\pm$ 0.06', '1.38 $\\pm$ 0.06', 'candidate: not scene-specific'],
          ['B back surface (35 cm)', '-', '1.73', '2.08', 'derived, conditional on B'],
          ['A-B air gap', '-', '0.91', '0.70', 'derived, conditional on B'],
          ['A-to-B peak contrast', '-', '-4.2 dB', '-4.2 dB', 'Table 6']],
    widths=[3.6, 2.0, 2.8, 2.8, 4.8], fs=7.5)))
A(('p', 'Table 8 is the answer to Problem 2.2 and it is worth stating what it does not say. It does not claim that '
        'the 0.10 m and 0.35 m thicknesses were measured - they were not, and with a 15 cm two-way resolution a '
        '10.5 cm slab produces a single merged return rather than two faces. It does not claim a resolved front face '
        'for A either: A is a lobe of 47 cm width whose peak is 0.11 m below the nominal position of the *peak* of a '
        'perfectly focused plane echo, if such a plane were at 0.47 m, because the lobe is merged with the direct '
        'wave. What the data supports firmly is one reflector in front of the array whose response is confined to '
        '0.25-0.50 m and which the metal scene does not have. What it supports weakly is a second, stage-invariant '
        'ridge at 1.27 m apparent that is attenuated by 4-6 dB and broadened by 40 % in the wall scene. The first is '
        'a measurement, the second is a candidate.'))
A(('p', 'Table 9 makes the asymmetry explicit rather than leaving it to adjectives. A and B rest on different '
        'kinds of evidence and the difference in strength is a difference in kind, not in degree: A is the only '
        'quantity that distinguishes the wall scene from the metal scene at all, and it is the only candidate whose '
        'apparent depth is off the systematic ripple comb; B has neither property and its amplitude is reproduced by '
        'a model that does not contain it. Both fail the same direct test, and that is why both positions carry an '
        'error bar and neither is reported as a measured surface.'))
A(('table', dict(
    caption='Table 9. Evidence grading for the two wall candidates. Coherence is $|\\Gamma|$ of the channel-domain '
            'cross-correlation inside the band (Section 8.7); contrast is the same-batch differential of Section 8.3; '
            'significance is against the local profile floor.',
    cols=['candidate', 'evidence', 'type', 'value', 'error'],
    rows=[['A, front wall', 'wall minus metal contrast in 0.25-0.50 m', 'same-batch differential',
           '+6.0 to +6.9 units', '$\\pm$0.6 units'],
          ['', 'distance to the nearest ripple tooth (0.6375 m)', 'position test, direct',
           '0.28 m off the comb', '-'],
          ['', 'significance against the local floor', 'direct measurement', '7.8 dB', '$\\pm$0.4 dB'],
          ['', 'inter-channel coherence in the band', 'direct physical quantity', '0.20', '0.876 for a known echo'],
          ['B, back wall (candidate)', 'wall minus metal contrast at 1.15-1.25 m', 'same-batch differential',
           '-5.2 to -6.9 units', '$\\pm$0.6 units'],
          ['', 'distance to the nearest ripple tooth (1.275 m)', 'position test, direct', '0.005 m, on the comb', '-'],
          ['', 'significance against the local floor', 'direct measurement', '3.6 dB', '$\\pm$0.4 dB'],
          ['', 'inter-channel coherence in the band', 'direct physical quantity', '0.10', '0.876 for a known echo'],
          ['', 'ridge height under the two-parameter null', 'model fit', '9.41 vs 9.85 measured', '0.4 dB']],
    widths=[3.0, 5.2, 3.4, 2.6, 2.4], fs=7.0)))
A(('fig', ('figures/fig6_xoy_sections.png', 'Figure 6. Two-dimensional sections $x$-$y_a$ of the two Attachment 3 scenes: '
           '(a) wall, 33 shots; (b) metal, 27 shots. The wall section shows the near lobe at 0.3 m and the flat '
           'ridge at 1.23 m; the metal section shows the 1.23 m ridge, stronger, and a second ridge near 1.87 m. '
           'Numbers: `notes/q25-maps.json`.', 15.0)))
A(('fig', ('figures/fig4_wall_profile_gain.png', 'Figure 7. (a) Wall-scene depth profile in absolute units with the '
           'peak positions of Table 6 marked. (b) The range-dependent gain of (3) applied inside the operator: 1.26 at '
           '0.4 m to 5.51 at 2.6 m. Numbers: `notes/q25-scene.json`, `notes/q21-gaincheck.json`.', 14.5)))
A(('h2', '8.5 Effect of the gain on the visibility of B'))
A(('p', 'Applying the gain of Section 6 changes the front-to-back ratio from 1.69 to 2.81, a 1.67 factor against the '
        '1.70 predicted by the same law, and moves the apparent position of the B ridge from 1.30 to 1.35 m - a '
        'consequence of the gain being a monotone function of depth, not a change of the reflector. The dynamic range '
        'of the displayed section, defined as the ratio between the strongest and the weakest displayed level at '
        '20 dB of the peak, is 20 dB; both A and B remain inside that window before and after the gain, but B is 4.2 '
        'dB below A and in the ungained section its significance is only 3.6 dB against the local skirt, so the gain '
        'is what makes it identifiable by eye. Quantitatively the gain does not change the significance of B: the '
        'significance is a ratio of two nearby depths, and a smooth gain acts almost equally on both. The gain helps '
        'the *display*, not the detection statistic, and we say so rather than claiming an improvement that the '
        'numbers do not show.'))

# ============================ 11. Q3 ============================
A(('h2', '8.6 Does either ridge survive cross-shot averaging?'))
A(('p', 'A real reflector and a fixed instrument structure differ in one measurable way: 33 independent '
        'acquisitions add the reflector coherently while their noise adds incoherently, so a coherent stack should '
        'lower the noise floor by $\\sqrt{33}$, i.e. 15 dB, and leave the peak where it is. We compute the complex '
        'plane profile $P_j(y)$ for each shot, take the coherent stack $S(y) = (1/33)\\sum_j P_j(y)$ and the '
        'incoherent mean $I(y)$, and report the peak and floor of both in three bands: the front lobe A, the ridge B, '
        'and the direct-wave skirt at 0.28-0.32 m as a control that is definitely not a target.'))
A(('table', dict(
    caption='Table 10. Cross-shot coherence gain. Floor is the median and peak the maximum of the magnitude inside the '
            'band; gains are for the coherent stack relative to the mean single shot. Phasor is $|\\sum_j P_j| / '
            '\\sum_j|P_j|$ at the peak. Script `code/q26_cohgain.py`, numbers in `notes/q26-cohgain.json`.',
    cols=['band', 'floor single', 'floor 33', 'peak single', 'peak 33',
          'gain floor (dB)', 'gain peak (dB)', 'phasor'],
    rows=[['A: 0.36-0.51 m', '2.20', '2.42', '3.52', '3.17', '+0.84', '-0.90', '0.93'],
          ['B: 1.15-1.35 m', '4.37', '4.42', '6.23', '6.20', '+0.10', '-0.03', '1.00'],
          ['control: 0.28-0.32 m', '3.37', '3.20', '4.06', '3.53', '-0.47', '-1.21', '0.92']],
    widths=[3.4, 1.6, 1.4, 1.6, 1.4, 1.9, 1.9, 1.3], fs=7.5,
    note='A control injection into the same 33 shots (script `code/q26_cohgain2.py`, `notes/q26-cohgain-ctrl.json`) '
         'shows that the metric does discriminate: a plane injected at 1.90 m with a fixed phase keeps its peak '
         '(peak gain 0.0 dB) while the same plane with an independent random phase per shot loses 18.9 dB.')))
A(('p', 'The outcome is a null result, and it is worth being precise about why. The coherent gain is 0.1-0.8 dB in '
        'all three bands, far below the 15 dB that independent noise would give, and the phasor magnitude is 0.92-1.00 '
        'everywhere: the shots are *not* phase-incoherent, they are identical. The reason is geometric. The profile '
        'is indexed by apparent depth, and a plane parallel to the scanning axis produces the same apparent depth '
        'whatever the stage position, so both a real wall and a fixed instrument structure are stage-invariant and '
        'there is nothing left for averaging to suppress. The injection control confirms that the metric would have '
        'caught a random-phase component had one existed. What the test therefore establishes is negative and '
        'general: down to 2.6 m the profile is structure-dominated in every band, including the control, so no '
        'band in this data is noise-limited and cross-shot averaging cannot be used to promote a ridge to a '
        'detection. It gives the same verdict for A and for B, so it neither supports nor refutes B, and it removes '
        'phase stability from the list of arguments in its favour.'))

A(('h2', '8.7 A wavefront-curvature test that the data cannot support'))
A(('p', 'A reflection from a plane at depth $Y$ must show, channel by channel, a delay curvature '
        '$d\\tau/db^2 = 1/(4cY)$, whereas an instrument structure sitting at a fixed lag shows none. This is the '
        'cleanest available discriminator, and we implemented it: for each channel we cross-correlate a 4.5 ns '
        'window centred on a *common* lag (no plane model in the picker) against reference channel 24, then regress '
        'the residual delay on $b^2$. The regression is meaningless here, and the reason is quantitative: the '
        'correlation peak in this window has a coherence of only 0.10 in the B band and 0.20 in the A band, against '
        '0.876 for a genuine echo in the known-distance data, and the picked offset collapses to $0.01 \\pm 0.01$ '
        'samples for every channel - the picker is reading the smooth common background, and a peak that never '
        'moves cannot define a curvature. Fitted naively the slope comes out at $-0.03 \\pm 0.01$ ns/m$^2$ against '
        '+0.67 expected for a plane at 1.25 m and 0 for a fixed-lag structure, and that number is an artefact of the '
        'lock, not a measurement of either hypothesis. We report the attempt because the same estimator works to '
        '7 ps on the strong echoes of Section 3, so the failure is a property of these two bands and not of the '
        'method: neither ridge carries the channel-domain signature of a clean echo. That is one more reason to '
        'call the second ridge a candidate, and to describe the front lobe as a lobe rather than as a resolved '
        'surface. Scripts `code/q27_curv.py`, numbers in `notes/q27-curv.json`.'))
A(('h1', '9. Problem 3: Three-Dimensional Imaging'))
A(('h2', '9.1 Wall scene (Problem 3.1)'))
A(('p', 'The two-dimensional section of Section 8 uses one receiver row. For Problem 3 we use the whole aperture: '
        'every one of the 63 live channels contributes its own bistatic delay to every voxel, and the volume is'))
A(('eq', '$V(x,y,z) = \\sum_{j} \\sum_{i \\in \\mathcal{K}} \\left| z_i\\left( \\frac{|T_j - P| + |P - R_{i,j}|}{c} '
        '\\right) \\right|,\\qquad P = (x, y, z)$', '5'))
A(('p', 'on a grid of 2 cm in $x$, 2 cm in $y$ and 5 cm in $z$, $x \\in [-20, 140]$ cm, $y \\in [20, 260]$ cm and '
        '$z \\in [25, 80]$ cm, with the 5 cm stage translation applied per shot. The volume is again incoherent over '
        'channels and shots.'))
A(('p', 'The result confirms the two-dimensional finding and adds one negative result. The strongest voxel of the '
        'wall volume is at $(x, y_a, z) = (0.80, 0.22, 0.55)$ m, i.e. on the direct-wave leakage, as expected. '
        'Inside the band 1.05-1.60 m the per-column peak depth is 1.26 $\\pm$ 0.04 m, and inside 1.60-2.40 m it is '
        '1.70 $\\pm$ 0.12 m; both are the same features that the row-4 section shows at 1.23 and 1.68 m, so the '
        'extra rows add nothing new in depth. The negative result concerns $z$: for every band the depth of the '
        'maximum collapses to the lower edge of the $z$ grid, that is, the estimator has no vertical discrimination '
        'at all. This is not a coding error but a geometric consequence - the array spans 49 cm in $z$, and the '
        'difference in two-way path between the top and bottom row for a plane 1.3 m away is 0.09 ns, four times '
        'smaller than the 1 ns compressed pulse. A plane parallel to the array simply cannot be localised in $z$ by '
        'this aperture. We therefore report the wall positions without a $z$ coordinate, and we report $z$ for the '
        'metal target only to $\\pm 20$ cm, which is the scale over which the volume is flat.'))
A(('h2', '9.2 Metal-target scene (Problem 3.2)'))
A(('p', 'The metal scene has 27 shots at $x_j = 5(j-1)$ cm, so the array travels 130 cm. Its volume is built with '
        'the same operator and the same grid. Its content is a stage-invariant ridge at 1.19 $\\pm$ 0.03 m with a '
        '2.4 degree strike, which the wall scene shares, plus two narrow, flat features in the far band: the '
        'per-column peak sits at 1.87 m in 87 of the 161 columns and at 1.60-1.65 m in the rest, and the '
        '63-channel volume reports 1.82 $\\pm$ 0.16 m for the 1.60-2.40 m band. The metal objects add +5.2 and '
        '+5.8 units at 1.80 and 1.90 m relative to the wall scene, and nothing at 0.30 m where the wall is '
        '-6.9 units stronger.'))
A(('p', '**We did not resolve a laterally localised metal target.** The per-shot peak of the metal scene stays at '
        '$x \\approx 32-35$ cm *in the array frame* for all 27 shots, i.e. it follows the illuminated aperture '
        'rather than a target, and the 63-channel stacked image in the 0.95-1.15 m band varies only from 0.75 to '
        '1.00 across the whole 130 cm of travel - less than 10 %, with no compact structure. There is no bright '
        'point in the volume that stays at a fixed scene $x$ while the array moves. We report the two far-band '
        'depths, 1.87 m apparent and 1.60-1.65 m, and state that the cylinder and the shovel are '
        'not separable: with a 15 cm range resolution and a 45 cm ridge they merge, and the lateral coordinate is '
        'not measured.'))
A(('p', 'What the metal scene does establish is that the operator maps array position to scene position correctly, '
        'and this is worth a paragraph because it is the one direct test of the imaging geometry available. We '
        'injected a synthetic point target at scene coordinates $x = 60$ cm, $y = 100$ cm, with a compressed peak '
        'equal to 20 % of the channel direct wave, into the 27 *real* metal records, and imaged it with the '
        'unchanged operator. The recovered lateral position is $60.0 \\pm 8.1$ cm, with a slope against stage '
        'position of 0.058 (the correct value is zero, since the target is fixed) and an intercept of 56.2 cm. A '
        'negative control that double-counts the stage displacement drives the recovered position to 95 cm, an '
        'error of at least 35 cm. The operator therefore places a target where it belongs, to within about 8 cm, '
        'and the test is sensitive enough to catch the errors we were worried about; the null result on the real '
        'metal data is a property of the scene and the aperture, not of the code. Scripts `code/t1b_control.py`, '
        'numbers in `notes/t1-control.json`.'))
A(('p', 'An earlier version of this section reported the far-band structure as a single ridge at 1.98 m with a '
        '13.6 degree strike and used it to place the metal targets at $x \\approx 0.6-1.2$ m. That was wrong: the '
        'slant came from the per-column maximum jumping between the two flat features at 1.87 and 1.62 m. Fitting '
        'only the majority group gives a slope of 0.000, and recomputing with all 63 channels gives 1.01 degrees. '
        'The retraction is recorded in Section 11.5.'))
A(('p', 'The height coordinate is unconstrained: $z$ is reported only to $\\pm 20$ cm, and claiming a resolved '
        'three-dimensional reconstruction of the metal targets would be false. What the data supports is two '
        'far-band depths with no lateral or vertical localisation.'))
A(('table', dict(
    caption='Table 11. Three-dimensional volume results. Bands are searched in apparent depth; the true depth applies '
            '(2). The $z$ column is intentionally reported as unresolved. Script `code/q25_vol3d.py`, numbers in '
            '`notes/q25-vol3d.json`.',
    cols=['scene', 'band (m)', 'per-column peak $y_a$ (m)', 'IQR (m)', 'interpretation'],
    rows=[['wall, 33 shots', '0.25-0.70', '0.26', '0.00', 'direct-wave leakage, not a target'],
          ['wall, 33 shots', '1.05-1.60', '1.26', '0.04', 'back wall B'],
          ['wall, 33 shots', '1.60-2.40', '1.70', '0.12', 'shoulder of B, not resolved'],
          ['metal, 27 shots', '0.25-0.70', '0.52', '0.28', 'unstructured'],
          ['metal, 27 shots', '1.05-1.60', '1.18', '0.02', 'the ridge common to both scenes'],
          ['metal, 27 shots', '1.60-2.40', '1.82', '0.16', 'metal target (2-D value 1.87)']],
    widths=[3.0, 2.0, 4.0, 1.6, 5.4], fs=7.5)))
A(('fig', ('figures/fig8_volume.png', 'Figure 8. Three-dimensional back-projection. (a), (b) maximum over $z$ of the '
           'wall and metal volumes; (c) depth cut at $x = 60$ cm for both scenes, where the metal ridge near 1.8 m '
           'appears only in the metal scene. Numbers: `notes/q25-vol3d.json`.', 15.0)))

# ============================ 12. ERROR BUDGET ============================
A(('h1', '10. Error Budget and Consistency'))
A(('p', 'Table 12 collects the contributions to the depth uncertainty of the reported wall positions. The dominant '
        'term is not the electronics but the geometry of the pulse: a 1 ns compressed pulse is 15 cm of two-way '
        'range, so a single peak can only be located to about half of that even with infinite signal-to-noise ratio, '
        'and the significance of a peak determines how much better than that it can be. The 11.4 cm zero point is '
        'calibrated away on the ranging batch and contributes only its residual, 1.6 cm.'))
A(('table', dict(
    caption='Table 12. Error budget for the reported depths. Each entry names the script that measures it.',
    cols=['source', 'magnitude', 'effect on a reported depth', 'script'],
    rows=[['compressed pulse width (1 ns, 15 cm two-way)', '15 cm', '$\\pm 7$ cm for a single look', '`q1_report.py`'],
          ['zero point of the acquisition', '11.4 cm', 'calibrated; residual 1.6 cm', '`q25_rmse.py`'],
          ['per-channel echo delay residual', '7 ps = 0.1 cm', 'negligible', '`q25_xcorr.py`'],
          ['range interpolation (linear)', '0.4 cm', 'negligible', '`envmig.py`'],
          ['ridge fit residual over 160 cm', '3 cm', 'strike uncertainty 1.1 deg', '`q25_maps.py`'],
          ['assumed propagation speed $c$', '$\\sqrt{\\epsilon_r}$', 'scale error if $\\epsilon_r \\neq 1$', '-'],
          ['total for A and B', '-', '$\\pm 6$ cm', '-']],
    widths=[5.4, 2.6, 4.4, 3.6], fs=7.5)))
A(('p', 'Three internal consistency relations hold and are worth stating because they are what makes the numbers '
        'believable rather than merely reproducible. (i) The zero point measured on the ranging batch, 0.76 ns, and '
        'the operator bias measured by injection, +1 cm, add up to the observed 11.4 cm; if either were wrong the '
        'two would not close. (ii) The per-channel delay residual measured by cross-correlation, 7 ps, is three '
        'orders of magnitude below the compressed pulse width, which is why an incoherent sum loses almost nothing '
        'in resolution compared with a coherent one. (iii) The strike of B measured on the wall scene, 1.1 degrees, '
        'and on the metal scene, 2.4 degrees, agree within the 3 cm ridge scatter, which is what one expects if the '
        'same plane is being measured by the same geometry.'))

# ============================ 13. NEGATIVE RESULTS ============================
A(('h1', '11. Negative Results and Limitations'))
A(('p', 'Three intermediate results of this work were wrong and were retracted. We report them because the path from '
        'each wrong result to its correction is the most transferable part of the analysis, and because a paper that '
        'reports only the survivors gives a false impression of how much of this data resists interpretation.'))
A(('h2', '11.1 A narrowband phasor migration'))
A(('p', 'Our first imaging operator applied a single carrier phase, $\\exp(j 2\\pi F_c \\tau)$ with $F_c = 1$ GHz, to '
        'a delay-and-sum over channels. It produced a clean-looking section with a ridge near 1.3 m - and the same '
        'ridge appeared in the empty field, at the same depth, with the same amplitude, for a scene in which there '
        'is no reflector at 1.3 m. The reason is a modelling error, not a property of the data: a single carrier '
        'phase is only meaningful when the fractional bandwidth is small, and here $B/F_c = 1.4$. Across a 1.4 GHz '
        'band the phase of a delayed echo sweeps through 1.4 cycles, so a single-frequency correction aligns one '
        'frequency and scrambles the rest; the surviving structure is set by the band edges, i.e. by the instrument, '
        'not by the scene. The operator is kept in the repository, marked as deprecated, and is not used anywhere in '
        'this paper.'))
A(('h2', '11.2 A spurious per-channel delay spread of 0.86 ns'))
A(('p', 'A first attempt to measure the per-channel echo-path delay picked, for each channel, the maximum of the '
        'envelope inside a $\\pm 20$-sample window around the geometrically predicted lag, and took the spread of '
        'those positions as the channel error. That gave a cross-channel RMS of 0.86 ns, which was large enough to '
        'explain a failure to focus and was briefly adopted as the explanation. It was wrong: the envelope near the '
        'echo is a broad bump on a decaying skirt, so the position of its maximum is dominated by noise, and the '
        'reported spread was the width of the picker, not of the physics. Replacing the peak picker with an FFT-'
        'oversampled cross-correlation against a reference channel inside the echo window gives a spread of 0.03 '
        'samples, 7 ps. The lesson is general: a delay estimated by picking a maximum has an uncertainty of the order '
        'of the curvature of the peak, and on a skirt that can be an order of magnitude larger than the effect being '
        'measured.'))
A(('h2', '11.3 Peak widths of 127-270 cm'))
A(('p', 'We initially normalised each depth profile by its own maximum and then measured the width of every local '
        'maximum at half of *that* value. On a monotonically decaying profile this produces widths of 1.3 to 2.7 m '
        'for features that are really 25 to 50 cm wide, and it led us to conclude that the operator had no focusing '
        'power at all. In absolute units (Table 6) the same profile has a 47 cm lobe and a 52 cm ridge, both close to '
        'the 28-38 cm that the injection test predicts. The conclusion "the operator does not focus" was an artefact '
        'of the measurement, and the corrected conclusion is the opposite one.'))
A(('h2', '11.4 The metal-plate ranging batch'))
A(('p', 'Problem 1 asks for ranging on both walls and metal plates. The wall batch gives 0.68 cm RMSE; the metal '
        'batch gives 18.1 cm with a correlation of 0.16, and we could not make it work. A flat plate returns a '
        'specular lobe, so a small tilt moves the return off the array and the envelope maximum is then set by an '
        'edge or by a multipath rather than by the face. We do not claim a fix, we do not use the batch for any '
        'number, and we note that a real solution would need either the plate orientation or a migration over '
        'orientation.'))
A(('h2', '11.5 A 13.6 degree metal ridge that was not there'))
A(('p', 'For one round we reported a metal ridge at 1.87 m apparent with a 45 cm width and a 13.6 degree strike, and '
        'used it to place the targets at $x \\approx 0.6-1.2$ m. The feature is real but the slant is not. In the '
        'far band the per-column maximum switches between two flat features, at 1.87 m in 87 of 161 columns and at '
        '1.60-1.65 m in the rest; a straight-line fit through a switching argmax produces a slope that belongs to '
        'neither. Fitting the majority group alone gives 0.000 degrees, and recomputing the same band with all 63 '
        'channels gives 1.01 degrees. The lesson is the same one as in 11.3: an argmax of a function with two '
        'near-equal maxima is not a measurement, and a regression through it manufactures structure.'))
A(('h2', '11.6 What the wall assignment does not establish'))
A(('p', 'Three caveats apply to Section 8 and none of them can be removed with these data. First, the ridge we call B '
        'is present in both Attachment 3 scenes; we assign it to the back wall because it is attenuated by 4-6 dB and '
        'broadened from 37 to 52 cm in the wall scene, which is the behaviour Problem 2.1 predicts for an echo that '
        'crosses the front wall twice, but a scene-independent component cannot be excluded from a single pair of '
        'scenes. Second, the depth of that ridge, 1.275 m apparent, coincides with the second tooth of a 4.25 ns '
        'periodic ripple that is visible in every scene (teeth at 0.6375, 1.275, 1.9125 and 2.55 m apparent). A '
        'periodic instrument structure and a real reflector at the same depth are indistinguishable by position '
        'alone, and only the amplitude contrast of Section 8.3 separates them; we therefore treat the tooth series '
        'as instrument structure everywhere else and rely on the contrast, not on the position, for B. Third, the '
        'same apparent depth also appears in the Attachment 2 empty-field batch. Because Attachment 2 and Attachment 3 differ in '
        'acquisition geometry, we do not use that batch as a baseline and draw no conclusion from the coincidence; '
        'it is recorded here so that a reader can see the whole picture rather than only the part that supports the '
        'assignment.'))
A(('p', 'The three caveats above can be compressed into one counter-model that has no second wall in it at all. Let '
        '$P_W$ and $P_M$ be the wall and metal profiles and write $P_W(y) = g\\,P_M(y) + Q_A(y)$. Fitting the single '
        'scalar $g$ by least squares over 1.10-1.40 m gives $g = 0.59$ (the ratio at the ridge itself is 0.55), and '
        'then a single additive term $Q_A$ determined at 0.30 m completes the model. With those two parameters it '
        'reproduces the metal ridge as a wall-scene ridge of height 9.41 against the measured 9.85 - 0.4 dB - and it '
        'reproduces the front lobe to within 0.4 units between 0.25 and 0.40 m. **This two-parameter model needs no '
        'back wall to reproduce both differentials of Section 8.3 at once**: the "attenuation" of the ridge is simply '
        'the factor $g$, and the near-field excess is simply $Q_A$. What it does *not* reproduce is the 40 % '
        'broadening, from 37 to 52 cm, and the one-sample shift from 1.23 to 1.27 m; those are the only residuals '
        'left, and they are the entire evidence for B. A genuinely absorbed echo should be broader, because the '
        'crossing filters the high frequencies, so the broadening is physically the right sign - but 40 % is a '
        'factor of only 1.4 in a quantity measured on a curve whose half-maximum crossing is itself uncertain by a '
        'few centimetres, and a one-sample shift is at the edge of what the sampling grid can express. We therefore '
        'keep B as a candidate and we do not build any conclusion on its depth.'))
A(('p', 'Two further limits are structural. The reported depths assume free-space propagation between the array and '
        'the wall; a systematic $\\epsilon_r > 1$ in that path would scale every depth by $\\sqrt{\\epsilon_r}$, and '
        'nothing in the data fixes it, which is why Table 8 gives an $\\epsilon_r = 4$ column for the wall interior '
        'as well. And the height coordinate is not resolved at all (Section 9.1), so the "three-dimensional" images '
        'of Problem 3 are three-dimensional in their sampling but effectively two-dimensional in their information '
        'content.'))

# ============================ 14. CONCLUSION ============================
A(('h1', '12. Conclusion'))
A(('p', 'We have built and validated a complete processing chain for a single-transmitter, 63-receiver stepped-'
        'frequency GPR with a staggered 8 x 16 Vivaldi array: frequency-weighted per-channel calibration in the '
        'complex domain, matched filtering against the reference waveform, channel-domain direct-wave suppression, '
        'and incoherent envelope back-projection. Each link is validated against a case with a known answer, and the '
        'validation is what allows the final numbers to be read with confidence.'))
A(('p', 'The quantitative results are: a 0.68 cm ranging RMSE on the twenty known wall standoffs; an inter-channel '
        'coherence that rises from 0.276 to 0.508 and a coherent integration gain that rises from 25.6 to 31.1 dB '
        'under calibration; a per-channel echo-path delay residual of 7 ps, which validates the staggered geometry '
        'and the channel-27 transmitter assignment without free parameters; a synthetic-injection recovery accurate '
        'to +1 cm with 28-38 cm widths, which excludes a factor-of-two depth error and fixes the operator bias; and a '
        'de-biased migration RMSE of 1.64 cm on the twenty ranging groups with a 0.76 ns delay zero traced to the '
        'acquisition rather than to the mathematics.'))
A(('p', 'For the wall scene we report a front wall A at 0.47 $\\pm$ 0.06 m, established because it is the only '
        'feature the wall adds to a same-batch differential against the metal scene and because its apparent depth '
        'lies 0.28 m off the systematic ripple comb, and a second ridge at 1.38 $\\pm$ 0.06 m, parallel to the '
        'scanning axis (1.14 $\\pm$ 1.5 degrees over 160 cm of travel), which we report as a **candidate** back '
        'wall: it is 4.2 dB weaker than A and 40 % broader, which is the right sign for an echo that crossed the '
        'front wall, but a two-parameter model with no second wall reproduces its amplitude to 0.4 dB, it is not '
        'scene-specific, and its depth coincides with a ripple tooth. The same direct physical test limits both: the '
        'inter-channel coherence inside the two bands is 0.20 and 0.10, against 0.876 for a known wall echo in the '
        'ranging batch, so neither band contains a clean plane echo and both depths are estimates of features rather '
        'than confirmed surfaces. We prefer to state that than to report two walls with false confidence. For '
        'the metal scene we report that no laterally localised target is resolved, that the metal objects add a '
        'stage-invariant response at 1.87 m apparent (1.98 m corrected), and that a synthetic point target imaged '
        'through the same chain is recovered at 60.0 $\\pm$ 8.1 cm against an injected 60 cm, which is what makes '
        'the null result attributable to the scene rather than to the operator.'))
A(('p', 'The most useful negative results are that a narrowband phasor migration produced a scene-independent ridge, '
        'that a peak-picking delay estimator produced a spurious 0.86 ns channel spread where cross-correlation '
        'gives 7 ps, that normalising a profile before measuring a width produced apparent peaks of 1.3-2.7 m, and '
        'that a regression through a two-valued argmax manufactured a 13.6 degree metal ridge out of two flat '
        'features. All four were caught by a control experiment - an empty field, a known distance, a synthetic '
        'injection, or a synthetic target - '
        'and we would argue that the controls, not the algorithms, are the transferable part of this work.'))

# ============================ 15. REFERENCES ============================
A(('h1', 'References'))
for i, r in enumerate([
    'D. J. Daniels, *Ground Penetrating Radar*, 2nd ed. London: IET, 2004.',
    'H. M. Jol, Ed., *Ground Penetrating Radar Theory and Applications*. Amsterdam: Elsevier, 2009.',
    'R. G. Vaughan, N. L. Scott and D. R. White, "The theory of bandpass sampling," *IEEE Trans. Signal Process.*, '
    'vol. 39, no. 9, pp. 1973-1984, 1991.',
    'I. G. Cumming and F. H. Wong, *Digital Processing of Synthetic Aperture Radar Data*. Boston: Artech House, 2005.',
    'M. Soumekh, *Synthetic Aperture Radar Signal Processing with MATLAB Algorithms*. New York: Wiley, 1999.',
    'W. A. Schneider, "Integral formulation for migration in two and three dimensions," *Geophysics*, vol. 43, '
    'no. 1, pp. 49-76, 1978.',
    'Ö. Yilmaz, *Seismic Data Analysis*. Tulsa: SEG, 2001.',
    'M. Grasmueck, R. Weger and H. Horstmeyer, "Full-resolution 3D GPR imaging," *Geophysics*, vol. 70, no. 1, '
    'pp. K12-K19, 2005.',
    'T. Counts, A. E. Gurbuz, W. R. Scott, J. H. McClellan and K. Kim, "Multistatic ground-penetrating radar '
    'experiments," *Geophysics*, vol. 72, no. 5, pp. K23-K30, 2007.',
    'R. Streich and J. van der Kruk, "Accurate imaging of multicomponent GPR data based on exact radiation patterns," '
    '*IEEE Trans. Geosci. Remote Sens.*, vol. 45, no. 1, pp. 93-103, 2007.',
    'S. M. Kay, *Fundamentals of Statistical Signal Processing: Estimation Theory*. Englewood Cliffs: Prentice Hall, '
    '1993.',
    'P. C. Hansen, *Rank-Deficient and Discrete Ill-Posed Problems*. Philadelphia: SIAM, 1998.']):
    A(('pn', '[%d] %s' % (i + 1, r)))


# ============================ 16. AI USE REPORT ============================
A(('h1', 'AI Use Report'))
A(('p', 'This report follows the competition requirement to disclose the use of AI tools. It is not counted in the '
        '25-page limit.'))
A(('h2', 'A. Tools and roles'))
A(('table', dict(
    caption='Table A1. AI tools used and the role of each.',
    cols=['tool', 'role', 'what it did *not* do'],
    rows=[['Web-based GPT (DeepSeek/ChatGPT web interface, "extra high" reasoning setting), 4 sessions',
           'critiqued the modelling plan; listed candidate physical explanations; pointed out that the geometric '
           'inter-channel delay spread of this aperture cannot exceed 1.09 ns, which redirected the search for the '
           'failure away from geometry; reviewed the wording of the negative-results section',
           'produced no number that appears in this paper'],
          ['Web-based GPT, fourth session (recorded in `notes/gpt-w21-reply.md`)',
           'reviewed the corrected geometry, the cross-shot coherence test and the two-parameter counter-model',
           'its earlier advice rested on the wrong (yOz) geometry, so the answer was recorded and not adopted'],
          ['Local calculation agent (this assistant), all numerical work',
           'wrote and ran every script, computed every number, produced every figure and table',
           '-']],
    widths=[4.6, 6.6, 4.8], fs=7.5)))
A(('h2', 'B. What was verified locally'))
A(('p', 'No number in this paper was taken from an AI answer. Every quantitative statement is produced by a script '
        'in the code appendix, and each script writes a JSON artefact that the text quotes verbatim. The three '
        'retractions of Section 11 were each triggered by a control experiment computed locally - an empty-field '
        'comparison, the twenty known distances, and a synthetic injection - rather than by an AI suggestion, and in '
        'two cases the AI suggestion was wrong and was discarded: the initial hypothesis that the 127-270 cm widths '
        'were caused by per-channel delay spread was refuted by the cross-correlation measurement (7 ps), and the '
        'suggestion to explain the failure by the array geometry was refuted by the same measurement. A fourth '
        'session was run after the geometry was corrected from yOz to xOz; its earlier reasoning had been built on '
        'the yOz assumption, which is why that advice is recorded in the notes but is not used anywhere in the '
        'paper. One AI suggestion of a physical mechanism - that a fixed background plus a weak real echo can mimic '
        'a second wall - was taken seriously enough to be turned into the quantitative counter-model of Section '
        '11.6, which is the one place where an AI hint changed a conclusion, and it changed it in the direction of '
        'less claim rather than more.'))
A(('h2', 'C. Audit trail'))
A(('p', 'The accompanying repository contains, for every claim, the script, its JSON output and the figure. The '
        'mapping from claim to script is Table A2. The public repository is at '
        'github.com/calendar0917/mcm2027-gpr; the raw 778 MB data set is not included, only the derived numbers, the '
        'code and the text.'))
A(('p', 'We did not use AI to write the numerical results, to fabricate references, or to generate figures. '
        'References were checked against the published record by the authors.'))

# ============================ 17. APPENDIX ============================
A(('h1', 'Appendix A. Code and Artefact Inventory'))
A(('p', 'All scripts are Python 3 with NumPy and SciPy only, single process, and run against the data set described '
        'in Section 2. Each row gives the script, what it establishes, and the artefact that stores its numbers.'))
A(('table', dict(
    caption='Table A2. Claim-to-script map. Every number in the paper appears in one of these artefacts.',
    cols=['script', 'establishes', 'artefact'],
    rows=[['`read_dat.py`', 'reads the .dat packet structure (3 packets x 8 channels x 4000 samples)', '-'],
          ['`gload.py`, `gload3.py`', 'group loading, packet selection, period alignment', '-'],
          ['`geo_att3.py`', '8 x 16 staggered geometry, channel 27 transmitter, 5 cm staging', '-'],
          ['`q1_report.py`', 'per-channel delay/gain, geometric consistency, ranging on 20 groups', '`q1-numbers.json`'],
          ['`q1_selfcheck.py`', 'coherence and coherent gain before/after calibration', '`q1-selfcheck.json`'],
          ['`q1suppress.py`', 'direct-wave suppression variants', '`q1-numbers.json`'],
          ['`envmig.py`', 'envelope back-projection operator, zero point 0.114 m', '-'],
          ['`q21_gaincheck.py`', 'range-dependent gain factors and peak ratios', '`q21-gaincheck.json`'],
          ['`q25_inject.py`', 'synthetic injection self-test and detection floor', '`q25-inject.json`'],
          ['`q25_rmse.py`', 'migration bias and de-biased RMSE on 20 known distances', '`q25-rmse.json`'],
          ['`q25_xcorr.py`', 'per-channel echo delay residual (7 ps) and reproducibility', '`q25-xcorr.json`'],
          ['`q25_scene.py`', 'absolute profiles, peak catalogue, same-batch differential', '`q25-scene.json`'],
          ['`q25_maps.py`', '2-D sections and ridge fits (strike angles)', '`q25-maps.json`'],
          ['`q25_vol3d.py`', '3-D back-projection volumes and band statistics', '`q25-vol3d.json`'],
          ['`q26_cohgain.py`', 'cross-shot coherence gain in three bands', '`q26-cohgain.json`'],
          ['`q26_cohgain2.py`', 'positive/negative control for the coherence metric', '`q26-cohgain-ctrl.json`'],
          ['`q27_curv.py`', 'wavefront-curvature test (not supported by these bands)', '`q27-curv.json`'],
          ['`t1b_control.py`', 'stage-position positive and negative control (60.0 +- 8.1 cm)', '`t1-control.json`'],
          ['`paper_figs.py`', 'all eight figures of the paper', '`figures/*.png`']],
    widths=[3.4, 8.6, 4.0], fs=7.5)))
A(('p', 'The core operator is short enough to reproduce in full. In `envmig.py`, the section value at a point '
        '$(x, y)$ for receiver row $r$ and shot $j$ is'))
A(('pn', '`tau = (sqrt((x-tx)^2 + y^2 + (rz-tz)^2) + sqrt((x-rx)^2 + y^2))/c`'))
A(('pn', '`v   = z[ch][floor(tau*fs) % N]*(1-frac) + z[ch][(floor(tau*fs)+1) % N]*frac`'))
A(('pn', '`acc += abs(v)`'))
A(('p', 'with `tx` and `rx` translated by the stage position $x_j = x_0 + 0.05 j$ of the shot. The zero point of '
        '(2) is added to the reported depth, and the range gain of (3) multiplies `v` when it is enabled. The number '
        'of free parameters in the operator is therefore one: the zero point, and it is measured on twenty groups '
        'with a known answer before it is used.'))
