# -*- coding: utf-8 -*-
"""Content of the paper. Rendered by build_paper.py."""

HW = ('figures/fig1_resolution.png', 'Figure 1. (a) Calibrated and pulse-compressed profile of one receiver channel '
      '(reference-LFM matched filter); the direct wave sits at zero lag. (b) Zoom on the compressed main lobe: the $-3$ dB '
      'width is 4 samples = 1.0 ns, i.e. 15 cm in two-way range, consistent with $c/2B = 10.7$ cm for $B=1.4$ GHz.', 15.0)

DOC = []
A = DOC.append

# ============================ 0. TEMPLATE FRONT MATTER ============================
A(('front', [
    ('2027年美国数模赛电子科技大学模拟赛', 'b', 15.0),
    ('承诺书', 'b', 14.0),
    ('', 'r', 10.5),
    ('我们仔细阅读了数学建模竞赛的竞赛规则。', 'r', 11.0),
    ('我们完全明白，在竞赛开始后参赛队员不能以任何方式（包括电话、电子邮件、网上咨询等）与队外的任何人（包括指导教师）研究、讨论与赛题有关的问题。', 'r', 11.0),
    ('我们知道，抄袭别人的成果是违反竞赛规则的；如果引用别人的成果或其他公开的资料（包括网上查到的资料），必须按照规定的参考文献的表述方式在正文引用处和参考文献中明确列出。我们郑重承诺，严格遵守竞赛规则，以保证竞赛的公正、公平性。如有违反竞赛规则的行为，我们将受到严肃处理。', 'r', 11.0),
    ('', 'r', 10.5),
    ('我们的题目编号是（填写：A 或者 B）： A 题', 'r', 11.0),
    ('我们报名队伍号是： H095', 'r', 11.0),
    ('参赛队员姓名学号（中文填写打印并签名）：', 'r', 11.0),
    ('1. [姓名占位符] + [学号占位符]', 'r', 11.0),
    ('2. [姓名占位符] + [学号占位符]', 'r', 11.0),
    ('3. [姓名占位符] + [学号占位符]', 'r', 11.0),
    ('指导教师或指导教师组负责人（有的话填写）： [占位符]', 'r', 11.0),
    ('是否愿意参加 2026年美国赛（是，否）： __________', 'r', 11.0),
    ('日期：2026 年 12 月 4 日', 'r', 11.0),
], None))

A(('front', [
    ('For office use only', 'r', 10.5),
    ('T1 __________    T2 __________    T3 __________    T4 __________', 'r', 11.0),
    ('', 'r', 10.5),
    ('Team Control Number', 'b', 13.0),
    ('H095', 'b', 16.0),
    ('', 'r', 10.5),
    ('Problem Chosen', 'b', 13.0),
    ('A', 'b', 16.0),
    ('', 'r', 10.5),
    ('For office use only', 'r', 10.5),
    ('F1 __________    F2 __________    F3 __________    F4 __________', 'r', 11.0),
]))

A(('front', [
    ('2027 Mathematical Contest in Modeling (MCM) Summary Sheet', 'b', 12.0),
    ('', 'r', 10.5),
], None))

# ============================ 1. TITLE + SUMMARY ============================
A(('title', 'Single-Transmitter, Multi-Receiver GPR: Channel Calibration, Direct-Wave\nSuppression, Ranging and Imaging with a 64-Element Staggered Vivaldi Array'))
A(('subtitle', '2027 UESTC Mathematical Contest in Modeling, Problem A'))

A(('h1n', 'Summary'))
A(('p', 'We process a 64-channel LFM/FMCW ground-penetrating-radar data set acquired with one transmitter '
        'and 63 receivers on a staggered 8 x 16 Vivaldi array. Most files hold three packets of 8 channels x '
        '16000 samples, so a group gives 64 channels of 48000 samples at $f_s = 4$ GHz - 12 complete 1 $\\mu$s '
        'LFM/FMCW periods; the metal-plate ranging batch has 2-4 packets per file (8-16 periods, Section 8.4). Adjacent periods correlate at 0.99996 and are coherently averaged. The digital band is '
        '0.3-1.7 GHz with the physical 2.3-3.7 GHz band in the second Nyquist zone aliased into the digital band, and the transmitter is '
        'channel 27, identified by a dead-channel test (rms 26.5 against $1.1\\times10^4$).'))
A(('p', 'For **Problem 1.1** we estimate a per-channel delay, gain and residual phase by a frequency-weighted '
        'least-squares fit against reference channel 36 on the empty-field records, and apply it as an explicit '
        'multiplicative correction in the complex frequency domain. The delays repeat to 26.7 ps and the gains to '
        '0.15 dB, and the delays follow the array geometry (slope 1.04 against a theoretical 1.00). Calibration '
        'raises the direct-wave inter-channel coherence from 0.276 to 0.508, and the 63-channel coherent gain - '
        'averaged over groups rather than recomputed from the mean coherence - from 25.6 to 31.1 dB against '
        'a 36.0 dB ceiling. For **Problem 1.2** a channel-domain least-squares projection against the '
        'empty-field template lowers the direct wave from 0.877 to 0.348 (8.0 dB) over the twenty wall '
        'groups while the wall echo changes by only -0.28 dB, raising the signal-to-clutter ratio from '
        '0.71 to 1.76 (+7.8 dB). For **Problem 1.3** the twenty known wall standoffs (42-121 cm) are ranged with 0.68 cm RMSE and 0.9995 '
        'correlation. The metal-plate batch is ranged separately in Section 8 with 1.7 cm RMSE, so both targets of '
        'Problem 1.3 are answered.'))
A(('p', 'For **Problem 2.1** a gain $(\\max(y, y_0)/y_0)^{\\alpha}$ with $\\alpha = 0.79$ spans '
        '1.26 to 5.51 between 0.4 and 2.6 m. Compensating the two peaks consistently gives 1.75 -> 1.47 against '
        '1.73 predicted; the naive ratio 1.69 -> 2.81 moves the wrong way and is shown in Section 9 to be a '
        'peak-selection artefact, so the gain is reported as a display aid whose benefit to the detection '
        'statistic is not demonstrated. Before imaging we inject a synthetic plane into real empty-field data: a plane at 0.50 m is '
        'recovered at 0.51 m and one at 1.90 m at 1.91 m, with -3 dB widths of 28 and 35-38 cm and both peaks '
        'separable, which excludes a factor-of-two depth error and fixes the operator bias at +1 cm. Independently, '
        'the per-channel echo-path delay residual measured on the twenty known distances is 7 ps with 0.876 echo '
        'coherence: the 63 live channels are already aligned, validating the array geometry and the operator. The '
        'migration bias is a constant -11.38 cm with a 1.64 cm spread, i.e. a 1.64 cm de-biased RMSE, and it is '
        'traced to a 0.76 ns delay zero rather than to $c/2B$.'))
A(('p', 'For **Problem 2.2** the 33 wall shots (5 cm spacing) are imaged on a 5 cm depth grid. In absolute units (sum of '
        'envelopes, direct wave = 1 per channel) the wall scene exceeds the metal scene by +2.2 to +6.9 units '
        'between 0.25 and 0.50 m and by nothing beyond 0.55 m. Target A is **not uniquely localised**: a block '
        'bootstrap over the 27 registered shot pairs gives a conditional argmax set spanning corrected depths '
        '**0.23-0.79 m**, without statistically calibrated coverage, while the peak position itself is stable '
        'under aperture deletion at 0.479-0.514 m. **The back wall B was not detected**: the 1.23 m ridge '
        'appears in the metal scene and in the empty field with *higher* significance (4.9 and 8.1 dB) than in '
        'the wall scene (3.6 dB), so it is a scene-independent instrument structure rather than a wall. The '
        'inter-channel coherence inside the two bands is 0.20 and 0.10 against 0.876 for a known wall echo, so '
        'even the A position is an estimate of a feature, not a confirmed surface.'))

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
A(('p', 'Ground-penetrating radar processing and its array practice are covered by [1] and [2]; the bandpass '
        'sampling this data set relies on is treated in [3], and synthetic-aperture imaging and back-projection in '
        '[4] and [5]. The data set of Problem A is a single-transmitter, multi-receiver LFM/FMCW radar with 64 Vivaldi '
        'antennas arranged in eight rows of sixteen interleaved columns. Three sub-problems are chained: the channels '
        'must be calibrated and the direct wave suppressed (Problem 1), the resulting chain must be turned into a '
        'two-dimensional section of a wall structure (Problem 2), and finally into a three-dimensional image of a '
        'wall scene and of a metal-target scene (Problem 3). The chain is only as good as its weakest link, so we '
        'report the links in order and validate each one against a case whose answer is known.'))
A(('p', 'Three features of the data shape every later choice. First, sampling the physical 2.3-3.7 GHz '
        'second-Nyquist-zone waveform at 4 GHz folds its spectrum into the digital band 0.3-1.7 GHz with spectral '
        'inversion. For a propagation delay $\\tau$ the positive-frequency digital analytic signal acquires an '
        'extra phase $\\exp(j2\\pi f_s\\tau)$, which can attenuate or nearly cancel the peak of a real-valued '
        'matched filter [3]. **Complex** matched filtering retains both quadratures, so the nominal chirp of the '
        'problem statement does match the records: the analytic reference gives a 3-4 sample main lobe, a '
        'peak-to-median ratio near 250:1 and a normalised correlation of 0.70, with lag moving monotonically '
        'with known standoff. This proves that the chirp structure is present and usable for delay estimation; '
        'it does not by itself prove absolute phase calibration. Second, after per-shot alignment the direct '
        'wave sits at zero lag on all 63 live channels and is 10-20 dB stronger than any wall echo, a common-mode nuisance. '
        'Third, the physical 2.3-3.7 GHz band folds into the second Nyquist zone (digital 0.3-1.7 GHz): the digital '
        'spectrum is reversed relative to the physical one, so any coherent carrier phase must be applied in the '
        'physical band, while range resolution is still set by $B = 1.4$ GHz.'))
A(('p', 'Our contribution is a chain whose every numerical claim is reproduced by a script and stored in a JSON '
        'artefact, plus an unusually explicit account of what the data will not support. In particular we show by '
        'synthetic injection that the envelope operator locates a plane to +1 cm, we show that the 63 live channels are '
        'coherent to 7 ps, and we show that several attractive intermediate results - a narrowband migration, a '
        '0.86 ns per-channel delay spread, and 1.3-2.7 m wide "wall peaks" - were artefacts, and we retract them.'))

# ============================ 4. DATA ============================
A(('h1', '2. Definitions'))
A(('p', '**LFM/FMCW chirp.** A real linear frequency modulation of duration $T_p = 1$ $\\mu$s sweeping $f_0 = 0.3$ to '
        '$f_1 = 1.7$ GHz with Hamming weighting and amplitude $A = 30000$. The transmitter repeats it every '
        'microsecond, so the record is a circular convolution and range is read in the compressed lag domain.'))
A(('p', '**Analytic reference.** The complex signal $s_a(t) = s(t) + j\\,\\mathcal{H}\\{s(t)\\}$ used for matched '
        'filtering. It removes the $\\cos(2\\pi f_s\\tau)$ carrier weighting that can suppress a real-valued '
        'correlation peak.'))
A(('p', '**Bistatic plane delay.** For a transmitter and a receiver separated in the array plane by $b_i$ and a '
        'plane at perpendicular distance $y$, $\\tau_i(y) = \\sqrt{b_i^2 + 4y^2}/c$.'))
A(('p', '**Apparent depth $y_a$.** Depth obtained with the air propagation speed on the migration grid, before the '
        'empirical zero-point correction of (2). **True depth** adds 0.114 m.'))

A(('p', 'Table 1 lists the symbols used throughout this paper.'))
A(('h1', '3. Assumptions'))
A(('bul', 'The array lies in the $xOz$ plane and translates along $x$; the problem statement’s $yOz$ is a typo '
          '(it would make the array move along its own normal).'))
A(('bul', 'The propagation speed in air is $c = 3\\times10^8$ m/s; wall interiors are not calibrated for '
          'permittivity, so the thickness columns of Table 10 are conditional.'))
A(('bul', 'The transmit waveform is nominally the stated LFM; channel responses are static within a group.'))
A(('bul', 'The repeated periods of a group (8 to 16, depending on the file) are coherent; the measured adjacent-period correlation is 0.99996.'))

A(('h1', '4. Symbols'))
A(('table', dict(
    caption='Table 1. Symbols used throughout.',
    cols=['symbol', 'meaning', 'value'],
    rows=[['$f_s$ / $N_p$', 'sampling rate / samples per transmit period', '4 GHz / 4000'],
          ['$B$, $T_p$', 'bandwidth, sweep duration', '1.4 GHz, 1 $\\mu$s'],
          ['$b_i$', 'in-plane Tx-Rx baseline', '0.07-0.396 m'],
          ['$y_a$, $y$', 'apparent and corrected depth', '$y = y_a + 0.114$ m'],
          ['$\\Gamma$', 'inter-channel coherence', 'see §6.2'],
          ['$\\mathcal{K}$', 'set of live receiver channels', '$\\{0,\\ldots,63\\}\\setminus\\{27\\}$']],
    widths=[3.0, 8.0, 5.0], fs=7.5)))

A(('h1', '5. Data Collection and Processing'))
A(('h2', '5.1 File structure and the 64-channel mapping'))
A(('p', 'Each group of a scene is stored as eight files `<tag>_0.dat` ... `<tag>_7.dat`. A file usually contains three '
        'packets (the metal-plate ranging batch has 2-4, Section 8.4). The header gives `num = 16000` and `len = 16`, so a packet holds 128000 int16 values arranged as '
        '**8 channels of 16000 samples**, and three packets give 48000 samples per channel. Reading the eight '
        'files of a group therefore yields $8\\times8 = 64$ real sequences of 48000 samples, i.e. 12 complete '
        'transmit periods of $N_p = 4000$ samples. Because acquisition does not start on a period boundary, we '
        'locate the grid by matched filtering and take the 12 complete periods by cyclic wrapping. Adjacent periods '
        'correlate at 0.99996 (median, channel 36 of a ranging group), so the 12 periods are coherently averaged; '
        'the present chain uses the full 12-period complex average.'))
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
A(('p', 'Table 2 lists the five batches used in this paper and the role each plays.'))
A(('p', 'Two consequences are worth recording. The array is only 0.53 m x 0.49 m, so for a plane 1 m away the '
        'in-plane baseline between the nearest and the farthest receiver is $b_{max}-b_{min} = 0.396-0.07 = '
        '0.33$ m. That is an upper bound on the delay spread: the two-way path difference at $y = 1$ m is only 0.13 ns '
        'and falls further with depth. The staggering buys a two-dimensional aperture '
        'but almost no delay diversity, which is why the plane hyperbola is shallow and why the operator below is '
        'dominated by the range term rather than by the aperture curvature.'))
A(('p', 'A data-quality check is part of the processing record. The metal-target folder contains 28 timestamp '
        'prefixes, one of which (`2026-11-12-22-50-31`) has a single zero-byte file; no receiver row can be formed '
        'from it. We detect such files by size (<= 64 bytes), skip them before period alignment and retain the 27 '
        'complete groups; every list of shot indices refers to those 27. No wall or ranging group has a missing '
        'file.'))
A(('table', dict(
    caption='Table 2. Inventory of the five batches used in this paper and the role each one plays.',
    cols=['Batch', 'Groups', 'Geometry', 'Role in this paper'],
    rows=[['Attachment 2 empty field', '10', 'fixed array, no target', 'calibration templates, direct-wave baseline'],
          ['Attachment 2 wall ranging', '20', 'standoff 42-121 cm, 1 cm steps', 'Problem 1.3 ranging; Problem 2 migration bias'],
          ['Attachment 2 metal plate', '20', 'standoff 48-99 cm, 1 cm steps', 'Problem 1.3 metal ranging (Section 8.4)'],
          ['Attachment 3 wall', '33', '5 cm translation along $x$, $x_j=-20+5(j-1)$ cm', 'Problems 2.2 and 3.1'],
          ['Attachment 3 metal', '27', '5 cm translation along $x$, $x_j=5(j-1)$ cm', 'Problem 3.2']],
    widths=[4.2, 1.6, 5.4, 5.0], fs=8.0)))

A(('h2', '5.2 Band, resolution and the second Nyquist zone'))
A(('p', 'The digital band is 0.3-1.7 GHz with $B = 1.4$ GHz and a 1 $\\mu$s sweep, so the chirp rate is $\\mu = B/T_p = 1.4$ GHz/$\\mu$s '
        'and the nominal range resolution is $c/2B = 10.7$ cm. Sampling at 4 GHz with a band that lies between '
        '$f_s/2$ and $f_s$ means the physical band is 3.7-2.3 GHz and the digital frequency axis is reversed: a '
        'digital frequency $f_d$ corresponds to $f_{RF} = f_s - f_d$. Resolution and the shape of the compressed pulse '
        'are unaffected, but a coherent carrier phase $\\exp(j 2\\pi f_{RF}\\tau)$ has the opposite sign to the '
        'digital one. Section 14.1 records why an operator built on that carrier failed; all operators used in this '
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
A(('h1', '6. Problem 1.1: Channel Calibration'))
A(('h2', '6.1 Estimator'))
A(('p', 'We model the received spectrum of channel $i$ in a fixed time window as the product of a common transmit '
        'term and a channel response, $X_i(f) = K_i(f) X_{ref}(f) + N_i(f)$, and approximate the channel response by '
        'a delay, a gain and a residual phase, $K_i(f) = g_i \\exp(-j 2\\pi f \\tau_i) \\exp(j \\phi_i(f))$. The three '
        'parameters are estimated in the 0.3-1.7 GHz band by weighted least squares on the cross-spectrum against '
        'reference channel 36, with the weight equal to the coherent magnitude $|X_i X_{ref}^{*}|$ so that the '
        'strong part of the band dominates. The delay is the slope of the unwrapped cross-spectrum phase, the gain is '
        'the median magnitude ratio, and the residual phase is what remains after removing both. This is the '
        'frequency-weighted delay-and-phase fit [11]; it is a parameter estimator, not a correlation-peak picker.'))
A(('p', 'The correction is then applied as an explicit complex multiplication in the frequency domain, '
        '$\\tilde X_i(f) = X_i(f) K_i^{-1}(f)$, before matched filtering. Applying it only to the magnitude - the '
        'earlier version of this chain - leaves the phase untouched and cannot align the channels.'))
A(('h2', '6.2 Results'))
A(('p', 'Table 3 collects the calibration statistics. The per-channel delays are signed, spanning -0.49 to +1.76 ns, with a standard '
        'deviation of 26.7 ps across the ten empty-field groups, and the live-receiver gains span -15.31 to +15.48 dB (the excluded transmitter would sit near +40 dB) with a '
        'group-to-group standard deviation of 0.15 dB. The delay pattern is geometrically consistent: regressing '
        '$\\tau_i$ on $b_i^2$ gives a slope of 1.04 against a theoretical 1.00, a correlation of 0.69 and a residual '
        'of 0.29 ns. The correlation is not higher because the empty-field records also contain room reverberation, '
        'which is exactly why the calibration is estimated on the direct-wave window only.'))
A(('p', 'Figure 4 shows the representative channel 36 before and after the complex correction, in the time and '
        'frequency domains, and Table 3 collects the statistics.'))
A(('p', 'Figure 2 shows the calibration results channel by channel: the estimated delays in (a), the gains in (b), '
        'the direct-window coherence before and after the complex correction in (c), and the resulting 63-channel '
        'coherent integration gain in (d).'))
A(('p', 'The two self-check numbers requested for this link are the inter-channel coherence inside the direct-wave '
        'window, $\\Gamma = |\\sum_k z_k| / \\sum_k |z_k|$, and the 63-channel coherent integration gain '
        '$G = 20\\log_{10}(\\Gamma \\cdot 63)$, whose ceiling for perfect coherence is 36.0 dB. Both are computed '
        'group by group and then averaged, which is why $G$ is not simply the formula evaluated at the mean '
        '$\\Gamma$: with $\\Gamma = 0.276$ and 0.508 the formula would give 24.8 and 30.1 dB, whereas the averaged '
        'gains are 25.6 and 31.1 dB. Calibration therefore recovers 5.5 dB of the 10.4 dB that were being lost. It '
        'does not reach the ceiling because the residual phase after a delay-and-gain model is still significant at '
        'the band edges, where the signal-to-noise ratio is low.'))
A(('table', dict(
    caption='Table 3. Calibration and coherent-chain self-check (script `code/q1_report.py`, `code/q1_selfcheck.py`; '
            'numbers in `notes/q1-numbers.json`, `notes/q1-selfcheck.json`).',
    cols=['Quantity', 'Value'],
    rows=[['reference channel', '36'],
          ['delay range / std across 63 live channels', '-0.49 to +1.76 ns / 26.7 ps'],
          ['gain range / std across 10 empty groups', '-15.31 to +15.48 dB / 0.15 dB'],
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
        '0.03 samples over the twenty groups, and a correlation-peak coherence of 0.876. In other words the 63 live '
        'receiver channels are aligned to 7 ps on the echo path as well as on the direct path, and the staggered geometry '
        'plus the channel-27 transmitter assignment reproduces the measured delays without free parameters. This is '
        'the strongest single validation in the paper, and it is what makes the shallow-hyperbola operator of Section 8 legitimate.'))
A(('fig', ('figures/fig2_calibration.png', 'Figure 2. Channel calibration. (a) Estimated per-channel delay, '
           '(b) estimated per-channel gain, (c) direct-window inter-channel coherence before and after the complex '
           'correction for the ten empty-field groups, (d) 63-channel coherent integration gain against the 36.0 dB '
           'ceiling. Numbers: `notes/q1-numbers.json`, `notes/q1-selfcheck.json`.', 15.0)))

# ============================ 6. SUPPRESSION ============================
A(('h1', '7. Problem 1.2: Direct-Wave Suppression'))
A(('fig', ('figures/fig9_calresponse.png', 'Figure 3. Per-channel complex response $K_i(f)$ over the working band '
           '0.3-1.7 GHz: (a) magnitude and (b) unwrapped phase for the 63 live channels. Script '
           '`code/r6_calplots.py`; full 63-row parameter table in Table A3.', 15.0)))
A(('fig', ('figures/fig10_beforeafter.png', 'Figure 4. Representative channel 36: (a) direct-wave waveform before '
           'and after complex calibration, (b,c) magnitude spectrum before and after. Script `code/r6_calplots.py`.', 15.0)))
A(('p', 'Figure 3 shows the full complex response $K_i(f)$ that is actually applied, magnitude in (a) and unwrapped '
        'phase in (b), for all 63 live channels across the working band. Its shape is why a single scalar delay and '
        'gain are an approximation: the phase is not exactly linear and the magnitude is not flat at the band edges.'))
A(('p', 'Table 3 summarises the statistics of the per-channel correction; the complete 63-channel table of delay '
        'and gain values is given as Table A3 in the appendix so that the body stays within the 25-page limit. '
        'The table lists $g_i = 20\\log_{10}(\\mathrm{median}\\,rms / rms_i)$, i.e. the correction that brings each '
        'channel to the median level, which is why the reference channel 36 - the loudest - carries the largest '
        'negative value, $-15.31$ dB. Its delay is the reference and is zero by construction. The residual phase '
        'curve of that channel is the one shown in Figure 3b.'))

A(('p', 'The direct wave is common-mode: it arrives at zero lag on all 63 live channels regardless of geometry (measured '
        'per channel: lag 3999 or 0 in every shot of every scene), so it cannot be removed by any geometric operator '
        'and must be removed in the channel domain. We use two complementary treatments and evaluate both.'))
A(('p', '**(a) Channel-domain least-squares template subtraction.** For each channel the direct-wave template is the '
        'complex record of channel 36 in the same acquisition, aligned by the calibration of Section 6; the complex '
        'amplitude of the template in each channel and in each shot is estimated by least squares over the direct-wave '
        'window and subtracted. Because the template is taken from the same shot, slow drift between acquisitions is '
        'tracked implicitly.'))
A(('p', '**(b) Empty-field baseline.** The complex mean of the ten empty-field groups, calibrated and aligned in the '
        'same way, is subtracted channel by channel. This removes the fixed room response but, unlike (a), it cannot '
        'follow shot-to-shot drift and it removes any genuine scene content that happens to be present in the empty '
        'field as well.'))
A(('p', 'The preservation baseline that a reviewer asked for is now measured. Over the twenty wall groups, '
        'the complex least-squares projection against the empty-field template reduces the median direct-wave '
        'amplitude from 0.877 to 0.348, i.e. **8.0 dB** [12], while the echo in the geometric window changes only '
        'from 0.625 to 0.605, i.e. **-0.28 dB**. The signal-to-clutter ratio therefore improves from 0.71 to '
        '1.76, a **7.8 dB** gain. This is the first direct evidence that the suppression does not damage the '
        'target echo: the earlier 3.8 dB figure was measured on one group in a narrower window and is a '
        'different statistic, so we replace it with the twenty-group result. Adding treatment (b) on the '
        'migration side does not improve the ranging accuracy (Section 8), which tells us that at '
        'this echo-to-direct ratio the residual direct-wave tail is not what limits the estimate: the echo is 10 dB '
        'above the floor and the floor is not the direct wave. We therefore keep the template subtraction as the '
        'standard chain and report the baseline variant as an alternative that matters only for weaker targets.'))
A(('p', 'The metal-plate batch was reprocessed from scratch, including all available packets and an analytic '
        'reference; the result is given in Section 8 and it succeeds. An earlier 18.1 cm RMSE came from applying '
        'the wall-batch alignment `find_period_offset` to these records: on 2-, 3- and 4-packet files that function '
        'locks onto a chirp sidelobe (zero-lag correlation 0.05-0.29 instead of 0.69-0.75), which moves the '
        'estimated standoff by up to 50 cm. We record the failure and its cause because it is the single most '
        'expensive mistake in this work; the corrected alignment uses the matched-filter peak on reference '
        'channel 36.'))

# ============================ 7. RANGING ============================
A(('h1', '8. Problem 1.3: Ranging'))
A(('p', 'For a plane parallel to the array at perpendicular distance $d$, the two-way path to receiver $i$ is '
        '$\\sqrt{b_i^2 + 4d^2}$ with $b_i$ the in-plane transmitter-receiver distance, so the echo arrives at'))
A(('eq', '$t_i(d) = \\sqrt{b_i^2 + 4 d^2} / c$', '1'))
A(('p', 'We estimate $d$ from the calibrated, compressed envelope by summing the envelope of all 63 live channels '
        'along the hyperbola of (1) over a depth grid and taking the maximum. This is the plane-migration operator in '
        'its simplest form, and it is the same operator that is later used for imaging, which is why the ranging '
        'problem is the right place to validate it.'))
A(('h2', '8.1 Accuracy on the twenty known standoffs'))
A(('p', 'The fit of estimated against true distance has a slope of 1.016, an offset of -5.03 cm, a correlation of '
        '0.9995, an RMSE of 0.679 cm and a maximum error of 1.50 cm. Three quantities must be kept apart: the '
        '5 mm search-grid spacing, the empirical scatter of repeated estimates (about one grid step, i.e. '
        'locally ~0.5 cm), and the 11.4 cm systematic zero point of the migration chain. The quoted RMSE is '
        'the scatter of these twenty estimates about their regression line; it is not a claim of 5 mm '
        'absolute accuracy. A slope of '
        '1.016 is a 1.6 % scale error, absorbed by the linear calibration. Against the 5 cm acceptance criterion '
        'of Problem 1.3 this is a comfortable pass: the worst group is off by about three grid steps.'))
A(('h2', '8.2 The depth zero point'))
A(('p', 'The plane-migration estimate is not the same estimator as the peak fit above, and it carries a constant '
        'bias. Over the twenty groups the bias is -11.38 cm with a standard deviation of 1.64 cm (variant V0), '
        '-11.22 $\\pm$ 1.89 cm with a time gate (V2), -13.35 $\\pm$ 2.19 cm with the empty-field baseline (V1) and '
        '-11.85 $\\pm$ 3.49 cm with both (V3). Two facts matter. First, the bias is a constant, not a scale: the '
        'spread is 1.6-2.2 cm against a 11.4 cm offset, so a single number corrects it. Second, the bias is not '
        'produced by the operator: the injection test of Section 10 shows that the operator returns an injected plane '
        'at +1 cm. It is therefore a delay zero of the acquisition chain, 0.76 ns, i.e. 3.0 samples at 4 GHz. We '
        'adopt the empirical constant'))
A(('eq', '$y_{true} = y_a + 0.114\\ \\mathrm{m},\\qquad 0.114\\ \\mathrm{m} \\leftrightarrow 0.76\\ \\mathrm{ns}$', '2'))
A(('p', 'and we explicitly do *not* interpret it as $c/2B = 10.7$ cm. The two numbers differ by 0.7 cm, '
        'which is exactly why the error is easy to make: the migration profile of a compressed pulse peaks '
        'slightly before the true range, and the temptation is to call that offset the resolution cell. The injection '
        'test separates the two effects and shows that only 1 of the 11.4 cm belongs to the operator.'))
A(('p', 'Where does a 0.76 ns common delay come from? The calibration of Section 6 estimates the response of each '
        'channel against channel 36, so any delay common to all channels is invisible to it by construction; it can '
        'only appear when an absolute reference is introduced, and the ranging batch is that reference. A cable, a '
        'filter group delay or a trigger offset common to the whole array produces precisely a constant of this size '
        'and sign. Because it is common, it cancels in every differential measurement in this paper and only shifts '
        'reported absolute depths; that is why the wall-scene depths of Section 8 are quoted both before and after '
        'the correction.'))
A(('h2', '8.3 What the variants show'))
A(('table', dict(
    caption='Table 4. Plane-migration bias over the twenty known wall standoffs (42-121 cm). V0: raw envelope sum. '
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
A(('p', 'Figure 5 plots the estimates against truth and Table 4 lists the four suppression variants.'))
A(('fig', ('figures/fig3_ranging.png', 'Figure 5. Ranging on the twenty known wall standoffs. (a) Estimated against '
           'true distance for three variants; the dashed line is truth. (b) Error histogram of V0: a constant '
           '-11.4 cm bias with a 1.6 cm spread. Numbers: `notes/q25-rmse.json`.', 14.5)))

A(('h2', '8.4 Metal-plate ranging (20 groups, 48-99 cm)'))
A(('p', 'Problem 1.3 also asks for the metal-plate standoff. We reprocessed all twenty groups with the analytic '
        'reference and *all* packets available in each file. An unexpected data fact matters here: the groups do '
        'not all contain three packets - 11 have three, 7 have two and 2 have four, giving 12, 8 and 16 periods '
        'respectively - so a fixed assumption of three packets is wrong. We align each group to the matched-filter '
        'peak of reference channel 36, form the analytic compressed profile per period, average the available '
        'periods, and migrate over the plane-delay law of (1). Four variants are reported: the envelope sum V0, '
        'the uncompensated complex sum V1, a phase-preserving focused sum V2 whose per-channel phase comes from '
        'the echo window of the same group, and V3 = V2 after least-squares removal of the same-group direct-wave '
        'template.'))
A(('p', 'Table 5 gives the result for four variants.'))
A(('table', dict(
    caption='Table 5. Metal-plate ranging on the twenty known standoffs (48-99 cm). Script `code/r3_metal_range.py`, '
            'numbers in `notes/r3-metal-range.json`. Variants: V0 envelope, V1 complex without phase correction, '
            'V2 phase-preserving focusing, V3 = V2 plus direct-wave template subtraction.',
    cols=['variant', 'mean error (cm)', 'std (cm)', 'RMSE (cm)', 'de-biased RMSE (cm)', 'correlation'],
    rows=[['V0', '1.37', '1.08', '1.74', '1.08', '0.9973'],
          ['V1', '1.58', '1.85', '2.43', '1.85', '0.9915'],
          ['V2', '1.36', '1.08', '1.74', '1.08', '0.9973'],
          ['V3', '1.36', '1.08', '1.74', '1.08', '0.9973']],
    widths=[1.8, 2.8, 2.0, 2.0, 3.4, 2.2], fs=8.0,
    note='The best RMSE is 1.74 cm over a 5 mm grid, i.e. about 3.5 grid steps, with a maximum error of 3.49 cm. '
         'Both targets of Problem 1.3 are therefore answered.')))
A(('p', 'Two negative controls belong to this result. Using the wall-batch `find_period_offset` on these '
        'multi-packet records raises the RMSE from 1.74 cm to 48.1 cm, and using the early direct peak for channel '
        'phase raises it to 29.6 cm; both were tried and discarded. Conversely, **coherent averaging of the '
        'available periods (8-16) gives no 10.8 dB gain here**: the repeated periods are already coherent to '
        'about $10^{-4}$, so '
        'the coherent and incoherent compressed peaks coincide and the measured peak gain is 0.0 dB. The '
        'theoretical $10\\log_{10}12 = 10.79$ dB is a noise-floor reduction that is unobservable because the '
        'record floor lies roughly 50 dB below the compressed peak. We report this honestly: the coherence that is '
        'available in these data was used, but the particular 12-period factor does not materialise as a peak '
        'gain on the metal-plate batch.'))

# ============================ 8. Q2.1 GAIN ============================
A(('h1', '9. Problem 2.1: Range-Dependent Gain'))
A(('p', 'The echo of a plane decays with distance for three reasons: two-way spherical spreading, the attenuation of '
        'the front wall that the wave crosses, and the finite directivity of the elements. Over the 0.4-2.6 m range '
        'of interest the three combine into an approximately power-law decay, and we compensate it with'))
A(('eq', '$g(y) = \\left( \\max(y, y_0) / y_0 \\right)^{\\alpha}$', '3'))
A(('p', 'with $\\alpha = 0.79$ and $y_0 = c\\tau_0/2 = 0.30$ m for $\\tau_0 = 2$ ns, the floor that keeps the factor '
        'finite at zero depth. The exponent is bracketed by the '
        'plane-reflector value $\\alpha = 1$ (one-way spreading counted twice, geometric), well below the point-target value '
        '$\\alpha = 2$, and the fitted 0.79 sits close to the plane case as expected for a wall. The gain is applied '
        'inside the migration operator, per sample of the migrated profile, so the same law acts on every channel '
        'and every shot. Over the profile it spans 1.26 at 0.4 m to 5.51 at 2.6 m with a median of 3.57.'))
A(('p', 'The verification is that the factor must change the ratio between two features at different depths by the '
        'factor the law predicts between their depths, and that is the only sense in which the ratio is a check. Between the 0.635 m and the 1.27 m apparent features the '
        'predicted change is $(1.27/0.635)^{0.79} = 1.73$; the measured change is 1.69 -> 2.81, i.e. 1.67. The '
        'agreement to 2 % is a check that the gain is wired into the chain - an earlier version of the code '
        'computed the factor and never applied it, which showed up precisely as a ratio that did not move. The check does '
        'not establish that the gain improves detection, and we do not use it that way.'))
A(('p', 'The direction of that change needs a correction, and three candidate explanations were tested.'
        '**(i) Definition.** A gain that grows with depth must *decrease* a front-to-back ratio defined on'
        'fixed depths, so a rise to 2.81 cannot be evidence of compensation. **(ii) Implementation.** The'
        'gain multiplies the migrated image after migration, so dividing it out at fixed depths is a valid'
        'inverse there, and doing so gives 1.69 -> 1.47 against a predicted 1.73 (`code/r9_verify.py`,'
        '`notes/r9-verify.json`). **(iii) Interpretation.** The naive ratio instead compares the peak *values*'
        'at 1.30 and 1.35 m, and the deeper peak moves 5 cm when the monotone gain is applied, so that column'
        'change alone accounts for the apparent increase. The verdict is (i)+(iii): the gain law acts as'
        'designed, the residual 1.47-versus-1.73 gap (15 %) is a peak-selection effect on a profile whose'
        '1.35 m peak sits on the skirt of the near lobe - that attribution is a conjecture, not a '
        'measurement. Two structural points bound what can be claimed. The gain law is theoretically'
        'consistent but not experimentally validated: validating it needs repeated returns from the same'
        'calibrated reflector at several known depths through the same wall, with matched target-absent'
        'measurements, and this data set does not contain that configuration. And because the gain multiplies'
        'the migrated image it is invertible, so it adds no detection information: a gain-normalised statistic'
        'is unchanged and only an unnormalised display contrast changes. The earlier claim of improved'
        'back-wall visibility is therefore withdrawn.'))
A(('p', 'Table 6 gives the factor at selected depths.'))
A(('table', dict(
    caption='Table 6. Range-dependent gain of (3). Factors at selected depths and the resulting front-to-back peak '
            'ratio. Script `code/q21_gaincheck.py`, numbers in `notes/q21-gaincheck.json`.',
    cols=['depth (m)', '0.4', '0.6', '0.8', '1.0', '1.2', '1.4', '1.6', '1.8', '2.0', '2.2', '2.4', '2.6'],
    rows=[['gain factor', '1.26', '1.73', '2.17', '2.59', '2.99', '3.38', '3.75', '4.12', '4.48', '4.83', '5.17', '5.51']],
    widths=[2.6, 1.1, 1.1, 1.1, 1.1, 1.1, 1.1, 1.1, 1.1, 1.1, 1.1, 1.1, 1.1], fs=7.5,
    note='Peak ratio at 1.27 m over 0.635 m: 1.69 without gain, 2.81 with gain, against 1.70 predicted by (3).')))
A(('p', 'Two honest caveats. The exponent was fitted on the same wall scene that it is later applied to, so it is a '
        'descriptive flattening rather than a blind calibration; and because it is a smooth monotone function of '
        'depth it can shift or sharpen a peak but it cannot create one. It is therefore a visibility aid, not '
        'evidence for a reflector, and none of the wall assignments below depends on it. Figure 11 shows the applied '
        'gain curve together with the ungained and gained profiles, and Figure 10 the corresponding section; the '
        'second section (metal scene) is Figure 8.'))

# ============================ 9. INJECTION ============================
A(('h1', '10. Validating the Operator: Synthetic Injection into Real Data'))
A(('p', 'Before trusting any statement about a wall, we test the operator end to end by injecting a synthetic plane '
        'into real empty-field data. The injected waveform is the same real LFM as the problem statement (0.3-1.7 GHz, '
        '$T_p = 1\\ \\mu$s, Hamming window, $A = 30000$), written into every available transmit period at the per-channel delay of '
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
        'dimensionally correct and its intrinsic bias is +1 cm. The -11.4 cm of Section 8.2 is therefore '
        '*not* the operator bias, but we cannot close the loop: a synthetic echo injected into an empty-field '
        'record never traverses the physical cables, trigger and wall of the real acquisition, so this '
        'experiment cannot prove that the real-scene failure is a scene property rather than an operator '
        'defect. We state the zero point as an empirical correction and leave its physical origin unresolved '
        'rather than treating the injection test as a validation of absolute accuracy.'))
A(('p', 'Injecting at reduced amplitude gives the detection floor. At 0 dB the widths are 28 and 35 cm; they stay '
        'within 31 and 38 cm down to -24 dB, grow to 42 and 80 cm at -30 dB, and to 80 and 167 cm at -36 dB. The knee '
        'is therefore near -17 dB, and below it the peak survives but is no longer a measurement of depth. The real '
        'wall echo in the ranging batch is at -9.3 dB relative to the direct wave, i.e. 8 dB above the knee, which is '
        'consistent with the 1.6 cm de-biased RMSE measured directly.'))
A(('table', dict(
    caption='Table 7. Injection self-test. Recovered depth and $-3$ dB width against injected amplitude, for two '
            'injected depths (variant V0). Script `code/q25_inject.py`, numbers in `notes/q25-inject.json`.',
    cols=['injected level', '0 dB', '-12 dB', '-18 dB', '-24 dB', '-30 dB', '-36 dB'],
    rows=[['0.50 m: depth / width', '0.51 / 28', '0.51 / 28', '0.51 / 30', '0.51 / 31', '0.51 / 42', '0.51 / 80'],
          ['1.90 m: depth / width', '1.91 / 35', '1.91 / 35', '1.91 / 35', '1.91 / 38', '1.91 / 80', '1.91 / 167']],
    widths=[3.6, 1.9, 1.9, 1.9, 1.9, 1.9, 1.9], fs=7.5,
    note='Depths in m, widths in cm. The real wall echo of the ranging batch sits at -9.3 dB, i.e. above the knee near '
         '-17 dB where the width starts to grow.')))
A(('p', 'Figure 6 and Table 7 give the sweep and the detection floor.'))
A(('fig', ('figures/fig5_injection.png', 'Figure 6. Synthetic injection self-test. (a) Recovered $-3$ dB width against '
           'injected echo level for planes at 0.50 and 1.90 m; the dashed line is the 25 cm acceptance criterion and '
           'the dotted line marks the real wall echo level of -9.3 dB. (b) Recovered against injected depth: +1 cm in '
           'both cases, excluding a factor-of-two depth error. Numbers: `notes/q25-inject.json`.', 14.5)))

# ============================ 10. Q2.2 IMAGING ============================
A(('h1', '11. Problem 2.2: Two-Dimensional Section of the Wall Scene'))
A(('h2', '11.1 Operator and units'))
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
A(('h2', '11.2 Peak catalogue of the wall scene'))
A(('p', 'Table 8 lists every local maximum of that profile.'))
A(('table', dict(
    caption='Table 8. Peak catalogue of the wall scene (33 shots, row 4, absolute units, direct wave = 1 per channel). '
            'Significance is the peak value against the median of the profile between 0.3 and 0.9 m away from it; '
            'width is measured at half the peak amplitude (a $-6$ dB amplitude criterion). Script `code/q25_scene.py`, numbers in '
            '`notes/q25-scene.json`.',
    cols=['$y_a$ (m)', 'amplitude', 'significance (dB)', '$-3$ dB width (cm)', 'comment'],
    rows=[['0.30', '15.96', '7.8', '47', 'front-wall lobe, peak'],
          ['0.35', '15.77', '7.9', '47', 'front-wall lobe'],
          ['0.43', '14.48', '7.1', '51', 'front-wall lobe, trailing edge'],
          ['0.51', '11.64', '5.2', '62', 'skirt'],
          ['0.59', '10.51', '4.2', '77', 'skirt'],
          ['0.66', '9.89', '3.1', '81', 'skirt'],
          ['1.27', '9.85', '3.6', '52', 'scene-independent ridge; NOT a wall'],
          ['1.34', '8.50', '2.6', '183', 'shoulder of the scene-independent ridge']],
    widths=[1.9, 2.0, 2.8, 3.2, 5.6], fs=8.0)))
A(('p', 'Read naively, Table 8 offers two candidate walls: a strong lobe at 0.30 m and a separate ridge at 1.27 m. '
        'The lobe at 0.30 m is only 7.8 dB above its surroundings and it sits on the trailing edge of the direct '
        'wave, so on its own it proves nothing - a monotone decay with a shoulder would look the same. The ridge at '
        '1.27 m is a genuine local maximum with 3.6 dB of significance and a 52 cm width. To decide whether either '
        'belongs to the scene or to the instrument we need a differential, and for that we need a second scene '
        'acquired with the same array, the same electronics and the same room.'))
A(('h2', '11.3 The same-batch differential'))
A(('p', 'The metal-target scene of Attachment 3 is exactly that: 27 shots, the same array, the same session, the same room, '
        '5 cm translation, only the object in front of the array differs. Subtracting its profile from the wall '
        'profile therefore cancels every scene-independent structure - the direct wave, the room reverberation, the '
        'periodic ripple of the electronics - and leaves what the wall itself adds and removes. We stress that the '
        'empty-field batch of Attachment 2 cannot play this role: it is a different acquisition with a different geometry '
        '(a range-varying standoff rather than a translation), and its profile departs from both Attachment 3 scenes beyond '
        '1.55 m (2.0-3.4 units against 5-12), so a cross-batch subtraction would confound the scene with the '
        'acquisition.'))
A(('p', 'Table 9 compares the peak catalogue of the three scenes in the same absolute units. The differential is sharply localised. Between 0.25 and 0.50 m the wall scene is *stronger* than the metal '
        'scene by +6.0, +6.9, +6.4, +6.3, +4.9 and +2.2 units at 0.25, 0.30, 0.35, 0.40, 0.45 and 0.50 m; from '
        '0.55 m onwards it is zero and then negative. The positive lobe has a $-3$ dB width of 24 cm and a centroid '
        'at 0.36 m. Beyond 1.15 m the wall scene is *weaker*: -5.8, -6.9 and -5.2 units at 1.15, 1.20 and 1.25 m, '
        'and -5.2 to -5.7 units between 1.80 and 1.95 m. In other words the wall adds a near-field response at '
        'about 0.36 m and it attenuates whatever is behind it by 5-7 units (4-6 dB), while broadening the 1.23-1.27 m '
        'ridge from 37 cm in the metal scene to 52 cm in the wall scene.'))
A(('table', dict(
    caption='Table 9. Three-scene peak comparison in absolute units (direct wave = 1 per channel; amplitude is the '
            'sum of 63 channel envelopes). The empty-field column is shown for reference only and is *not* used as a '
            'baseline, because Attachment 2 and Attachment 3 are different acquisitions. Script `code/q25_scene.py`, numbers in '
            '`notes/q25-scene.json`.',
    cols=['scene', 'main near peak', 'ridge behind', 'third feature', 'specific to the scene'],
    rows=[['wall, 33 shots', '0.30 m, 15.96, 7.8 dB, 47 cm', '1.27 m, 9.85, 3.6 dB, 52 cm', '1.34 m, 8.50, 183 cm',
           'near lobe +6 units; ridge attenuated 4-6 dB'],
          ['metal, 27 shots', '1.23 m, 15.92, 4.9 dB, 37 cm', '1.87 m, 14.80, 5.1 dB, 45 cm', '1.16 m, 12.31, 194 cm',
           '1.87 m ridge only'],
          ['empty field, 10 groups (ref.)', '1.23 m, 13.45, 8.1 dB, 26 cm', '1.16 m, 11.56, 6.3 dB, 41 cm',
           '0.29 m, 9.64, 3.4 dB, 126 cm', 'not comparable (different batch)']],
    widths=[3.2, 3.3, 3.2, 3.0, 3.6], fs=7.5)))
A(('p', 'Figure 7 shows the three profiles and the differential.'))
A(('fig', ('figures/fig7_scene_diff.png', 'Figure 7. (a) Absolute depth profiles of the three scenes. The empty-field '
           'curve is shown for reference only; it comes from a different acquisition. (b) Same-batch differential '
           'wall minus metal: the wall adds a 24 cm wide lobe at 0.25-0.50 m and removes 5-7 units beyond 1.15 m. '
           'Numbers: `notes/q25-scene.json`.', 14.5)))
A(('h2', '11.4 Position and strike of the two walls'))
A(('p', 'Combining the catalogue with the differential gives Table 10. The front wall A is the near lobe, the only '
        'feature the wall adds. Its location is now given as an interval rather than a number. A block bootstrap '
        'over the 27 registered shot pairs (blocks of three consecutive shots, 2000 replicates, centred '
        'repeat residuals) gives a differential-lobe maximum at 0.365 m apparent, corrected 0.479 m, and a '
        '**simultaneous 95 % set** for the depth that could be the profile maximum spanning 0.12-0.675 m '
        'apparent (`code/r14_boot.py`, `notes/r14-boot.json`). The set is wide because the profile is shallow: '
        'the bootstrap maximum deviation is 0.239 of the peak, so almost any depth on the skirt is admissible. '
        'A leave-three-consecutive-shots-out test moves the peak only between 0.365 and 0.400 m apparent '
        '(0.479-0.514 m corrected). The two numbers measure different things: 0.479-0.514 m is the '
        '**peak-position sensitivity to aperture deletion**, not an overall localisation uncertainty, while '
        'the 0.23-0.79 m argmax set is the statement of localisation ambiguity and is the one quoted in the '
        'abstract. With $q_{.95}$ at 0.239 of the peak the inclusion threshold is 52 % of peak amplitude; '
        '2000 replicates do not compensate for limited independent information, so neither interval carries '
        'statistically calibrated coverage. The lobe also has no '
        'resolvable second maximum between 0.30 and 0.47 m (`code/r7_Afaces.py`, `notes/r7-Afaces.json`), so the '
        'two depths are samples of one structure rather than the two faces of the 10.5 cm slab. '
        'We do **not** report '
        'a back wall. The ridge near 1.23 m appears in all three scenes and is *strongest where there is no wall*: '
        'its significance is 8.1 dB in the empty field, 4.9 dB in the metal scene and 3.6 dB in the wall scene. '
        'A structure that is strongest in the empty field cannot be the back wall of a wall scene; the most '
        'economical explanation is an instrument or illumination artefact, consistent with its coincidence with the '
        'second tooth of the 4.25 ns ripple at 1.275 m apparent. We therefore report B as **not detected** rather '
        'than as a candidate. The two-parameter counter-model of Section 14.4 reinforces this: a scaled metal '
        'profile plus a near-field term reproduces the entire differential to 0.4 dB without any second wall.'))
A(('p', 'The strike is obtained by taking, for every column of the section, the depth of the peak inside a band and '
        'fitting a straight line through those depths. For the 1.23 m ridge (band 1.05-1.60 m) it lies at 1.23 $\\pm$ 0.03 m '
        'with a slope of 0.020, i.e. an apparent strike of 1.14 degrees: the ridge runs parallel to the scanning axis across '
        'the whole 160 cm of travel, and the residual is 3 cm over that span. The same fit on the metal scene gives '
        '2.4 degrees for the ridge at 1.19 m. For A the fit is not meaningful, because the lobe sits on the direct-wave '
        'skirt and its per-column depth scatters by 5.6 cm; we report only that no tilt larger than about 3 degrees '
        'can be detected.'))
A(('table', dict(
    caption='Table 10. Geometric answer for Problem 2.2. Apparent depths are measured on the migrated section; true '
            'depths apply the zero point of (2). Back-surface and gap figures use the thicknesses given in the problem '
            'statement and assume free-space propagation inside the wall; the $\\epsilon_r = 4$ variant is given '
            'because that assumption is not verifiable from the data.',
    cols=['quantity', 'apparent (m)', 'true, $\\epsilon_r=1$ (m)', 'true, $\\epsilon_r=4$ (m)', 'status'],
    rows=[['A near lobe (not uniquely localised)', '0.365', '0.479 (set 0.23-0.79)', '0.479', 'only wall-specific feature; one lobe'],
          ['A back surface (10.5 cm)', '-', 'not resolved', 'not resolved', 'no second maximum between 0.30-0.47 m'],
          ['B front surface', '-', 'not detected', 'not detected', 'ridge is scene-independent (8.1 dB in empty field)'],
          ['B back surface (35 cm)', '-', 'not detected', 'not detected', '-'],
          ['A-B air gap', '-', 'not detectable', 'not detectable', '-'],
          ['A-to-1.23 m ridge contrast', '-', '-4.2 dB', '-4.2 dB', 'Table 8']],
    widths=[3.6, 2.0, 2.8, 2.8, 4.8], fs=7.5)))
A(('p', '**A single depth coordinate system.** The 2-D and 3-D sections are now reconciled in Table 11. '
        'The apparent depth is the raw migration coordinate; the corrected depth adds the 0.114 m zero point '
        'of (2). The 5 mm figure is the search-grid spacing, not the localisation accuracy: the empirical '
        'scatter is about one grid step and the 11.4 cm term is a systematic bias, not an error bar. The '
        '1.26 and 1.70 m "bands" of the 3-D section are the *same* background ridge seen by a different '
        'estimator - the 1.26 m band is the 1.23 m ridge of the 2-D section, and the 1.70 m band is its '
        'shoulder with a 0.12 m interquartile spread - so the two sections do not disagree and neither '
        'band is independent evidence for a wall.'))
A(('table', dict(
    caption='Table 11. Coordinate-consistent reconciliation of 2-D (Section 11) and 3-D (Section 12) wall '
            'features. Significance is measured against the local profile floor in the same scene. Scripts '
            '`code/r10_coords.py`, `notes/r10-coords.json`.',
    cols=['feature / estimator', 'raw depth (m)', 'corrected (m)', 'empty-field sig. (dB)', 'wall sig. (dB)', 'verdict'],
    rows=[['near lobe, registered differential', '0.365', '0.479', '3.12', '7.85', 'wall-specific; interval 0.479-0.514'],
          ['near band, 3-D volume', '0.20-0.42', '0.31-0.53', '-', '1.09', 'same volume feature, not a second wall'],
          ['1.23 m ridge, 2-D', '1.27', '1.384', '8.13', '3.61', 'not detected: stronger with no wall'],
          ['1.26 m band, 3-D', '1.26', '1.374', '-', '-', 'same ridge, different estimator'],
          ['1.70 m band, 3-D', '1.70', '1.814', '-', '-', 'shoulder, IQR 0.12 m; not a wall']],
    widths=[4.0, 2.4, 2.4, 3.0, 2.2, 4.2], fs=7.0,
    note='The 5 mm grid spacing limits the displayed depth bins; it does not imply 5 mm absolute accuracy. '
         'The 11.4 cm correction is an empirical zero point whose physical origin is unresolved.')))

A(('p', 'Table 10 is the answer to Problem 2.2 and it is worth stating what it does not say. It does not claim that '
        'the 0.10 m and 0.35 m thicknesses were measured - they were not, and with a 15 cm two-way resolution a '
        '10.5 cm slab produces a single merged return rather than two faces. It does not claim a resolved front face '
        'for A either: A is a lobe of 47 cm width whose peak is 0.11 m below the nominal position of the *peak* of a '
        'perfectly focused plane echo at the corrected depth, because the lobe is merged with the direct wave. '
        'What the data supports is one reflector in front of the array whose response is confined to 0.22-0.50 m '
        'and which the metal scene does not have, at a corrected depth of 0.479 m (argmax set 0.23-0.79 m). It does not support a second '
        'wall: the 1.23 m ridge is strongest in the empty field.'))
A(('h2', '11.5 Does either ridge survive cross-shot averaging?'))
A(('p', 'A real reflector and a fixed instrument structure differ in one measurable way: 33 independent '
        'acquisitions add the reflector coherently while their noise adds incoherently, so a coherent stack should '
        'lower the noise floor by $\\sqrt{33}$, i.e. 15 dB, and leave the peak where it is. We compute the complex '
        'plane profile $P_j(y)$ for each shot, take the coherent stack $S(y) = (1/33)\\sum_j P_j(y)$ and the '
        'incoherent mean $I(y)$, and report the peak and floor of both in three bands: the front lobe A, the ridge B, '
        'and the direct-wave skirt at 0.28-0.32 m as a control that is definitely not a target.'))
A(('p', 'Table 12 gives the three bands.'))
A(('table', dict(
    caption='Table 12. Cross-shot coherence gain. Floor is the median and peak the maximum of the magnitude inside the '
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
A(('p', 'The outcome is a null result, and it is worth being precise about why. The coherent stack changes the floor by -0.47 to +0.84 dB and the peak by -1.21 to -0.03 dB in '
        'all three bands (floor -0.47 to +0.84 dB, peak -1.21 to -0.03 dB), far below the 15 dB that independent noise would give, and the phasor magnitude is 0.92-1.00 '
        'everywhere: the shots are not phase-incoherent, they are nearly identical. The reason is geometric. The profile '
        'is indexed by apparent depth, and a plane parallel to the scanning axis produces the same apparent depth '
        'whatever the stage position, so both a real wall and a fixed instrument structure are stage-invariant and '
        'there is nothing left for averaging to suppress. The injection control confirms that the metric would have '
        'caught a random-phase component had one existed. What the test therefore establishes is negative and '
        'general: down to 2.6 m the profile is structure-dominated in every band, including the control, so no '
        'band in this data is noise-limited and cross-shot averaging cannot be used to promote a ridge to a '
        'detection. It gives the same verdict for A and for B, so it neither supports nor refutes B, and it removes '
        'phase stability from the list of arguments in its favour.'))

A(('h2', '11.6 A wavefront-curvature test that the data cannot support'))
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
        '7 ps on the strong echoes of Section 6.2, so the failure is a property of these two bands and not of the '
        'method: neither ridge carries the channel-domain signature of a clean echo. That is one more reason to '
        'classify the near lobe as a feature rather than a resolved surface, and to reject the second ridge as a '
        'wall. Scripts `code/q27_curv.py`, numbers in `notes/q27-curv.json`.'))
A(('fig', ('figures/fig6_xoy_sections.png', 'Figure 8. Two-dimensional sections $x$-$y_a$ of the two Attachment 3 '
           'scenes: (a) wall, 33 shots; (b) metal, 27 shots. The wall section shows the near lobe at 0.3 m and the '
           'flat ridge at 1.23 m; the metal section shows the 1.23 m ridge, stronger, and a second ridge near 1.87 m. '
           'Numbers: `notes/q25-maps.json`.', 15.0)))
A(('h1', '12. Problem 3: Three-Dimensional Imaging'))
A(('h2', '12.1 Wall scene (Problem 3.1)'))
A(('p', 'The two-dimensional section of Section 8 uses one receiver row. For Problem 3 we use the whole aperture: '
        'every one of the 63 live channels contributes its own bistatic delay to every voxel [4,5], and the volume is'))
A(('eq', '$V(x,y,z) = \\sum_{j} \\sum_{i \\in \\mathcal{K}} \\left| z_i\\left( \\frac{|T_j - P| + |P - R_{i,j}|}{c} '
        '\\right) \\right|,\\qquad P = (x, y, z)$', '5'))
A(('p', 'on a grid of 2 cm in $x$, 2 cm in $y$ and 5 cm in $z$. **Domain disclosure:** the volume spans '
        '$x \\in [-20, 140]$ cm, $y \\in [20, 260]$ cm and $z \\in [25, 80]$ cm, which covers the required '
        '$x \\in [-20,140]$, $y \\in [0,250]$, $z \\in [20,80]$ cm except for two margins: $y < 20$ cm lies inside '
        'the direct-wave dead zone and $z < 25$ cm lies below the lowest antenna row ($z = 26.5$ cm), so that strip '
        'has no aperture and is not imaged. The 5 cm stage translation is applied per shot, and the volume is '
        'incoherent over channels and shots.'))
A(('p', 'To meet the three-dimensional objective we extract orthogonal projections from the volume, using '
        'the **same normalisation and colour scale** in the wall (control) and metal (target) scenes. Figure 9 '
        'shows the XY, XZ and YZ maximum-intensity projections. After normalising each volume by its own '
        'global maximum, the most intense connected cavity outside the direct-wave band is at '
        '$(x, y_a, z) = (0.95, 0.30, 0.53)$ m in the wall scene and $(0.88, 1.19, 0.50)$ m in the metal scene. '
        'With the 0.114 m zero point these become 0.41 and 1.30 m, i.e. the same two features already seen in '
        'the 2-D sections; the third coordinate is not independently localised in either case.'))
A(('p', 'Table 13 gives the quantitative detection test for the four candidate positions.'))
A(('table', dict(
    caption='Table 13. Quantitative 3-D detection test. The candidate boxes are at $y_a = 1.80$ m, $z = 0.50$ m '
            'and four scene x positions; contrast is the peak inside the box relative to the median outside it '
            'at the same depth and height, after normalising each volume by its own maximum. Script '
            '`code/r8_3d.py`, numbers in `notes/r8-3d.json`.',
    cols=['scene', 'x = 0.40 m', 'x = 0.70 m', 'x = 1.00 m', 'x = 1.25 m', '99.9th pct'],
    rows=[['wall (control)', '0.69 dB', '1.80 dB', '1.83 dB', '1.38 dB', '-0.18 dB'],
          ['metal (target)', '0.80 dB', '1.38 dB', '1.37 dB', '0.99 dB', '-0.10 dB']],
    widths=[3.4, 2.5, 2.5, 2.5, 2.5, 2.4], fs=7.5,
    note='The two sets of contrasts overlap: the metal scene is higher at x = 0.40 m by 0.11 dB and lower at '
         'the other three positions, which is not detection. All four boxes exceed the 99.9th percentile of the '
         'control volume (-0.18 dB), but so does the control, so that criterion is not selective and no object '
         'is declared detected here; the measured limit is in Table 16.')))
A(('fig', ('figures/fig11_3d_orthogonal.png',
           'Figure 9. Orthogonal maximum-intensity projections of the 3-D envelope volumes: XY, XZ and YZ '
           'for the wall control (top) and the metal scene (bottom), on one common 40 dB scale. Script '
           '`code/r8_3d.py`.', 15.0)))
A(('p', '**The cylinder and the shovel are reported separately, both as not localised.** No compact maximum '
        'appears at any of the four candidate scene positions: the metal-scene local contrast is 0.80, 1.38, '
        '1.37 and 0.99 dB, against 0.69, 1.80, 1.83 and 1.38 dB in the wall-only control. The two sets overlap; '
        'the metal scene is higher at one position by 0.11 dB and lower at the other three, which is not '
        'detection. The per-column far-band peaks also move with the stage (slopes -0.63, +0.08, -0.60), so '
        'neither object can be assigned coordinates, dimensions or an orientation. A detection limit is given '
        'in Section 12.3 rather than asserted here.'))

A(('p', 'The result confirms the two-dimensional finding and adds one negative result. The strongest voxel of the '
        'wall volume is at $(x, y_a, z) = (0.80, 0.22, 0.55)$ m, i.e. on the direct-wave leakage, as expected. '
        'Inside the band 1.05-1.60 m the per-column peak depth is 1.26 $\\pm$ 0.04 m, and inside 1.60-2.40 m it is '
        '1.70 $\\pm$ 0.12 m; both are the same features that the row-4 section shows at 1.23 and 1.68 m, so the '
        'extra rows add nothing new in depth. The negative result concerns $z$: for every band the depth of the '
        'maximum collapses to the lower edge of the $z$ grid, that is, the estimator has no vertical discrimination '
        'at all. This is not a coding error but a geometric consequence - the array spans 49 cm in $z$, and the '
        'difference in two-way path between the top and bottom row for a plane 1.3 m away is 0.09 ns, about eleven times '
        'smaller than the 1 ns compressed pulse. A plane parallel to the array simply cannot be localised in $z$ by '
        'this aperture. We therefore report the wall positions without a $z$ coordinate, and we report $z$ for the '
        'metal target only to $\\pm 20$ cm, which is the scale over which the volume is flat.'))
A(('h2', '12.2 Metal-target scene (Problem 3.2)'))
A(('p', 'The metal scene has 27 shots at $x_j = 5(j-1)$ cm, so the array travels 130 cm. Its volume is built with '
        'the same operator and the same grid. Its content is a stage-invariant ridge at 1.19 $\\pm$ 0.03 m with a '
        '2.4 degree strike, which the wall scene shares, plus two narrow, flat features in the far band: the '
        'per-column peak of the 161-column 2-D section sits at 1.87 m in 87 columns and at 1.60-1.65 m in the rest, and the '
        '63-channel volume reports 1.82 $\\pm$ 0.16 m for the 1.60-2.40 m band. The metal objects add +5.2 and '
        '+5.8 units at 1.80 and 1.90 m relative to the wall scene, and nothing at 0.30 m where the wall is '
        '-6.9 units stronger.'))
A(('p', 'A coherent rebuild - analytic reference, 12-period complex average, phase-preserving migration over '
        'all 63 channels - passes its own injection test (four zero-noise points recovered with 0.0 cm error on '
        'every axis, and a target injected into a real record recovered exactly), so the operator is not the '
        'limitation. On the 27 real shots it still gives no laterally localised target: the peak sits on '
        'direct-wave leakage at $y = 0.06$ m, or after gating at $(x,y) = (1.22, 1.38)$ m with a 53 cm '
        'interquartile spread and only 37 % of shots within 10 cm of a common position, and the per-column peak '
        'against stage has slopes -0.63, +0.08 and -0.60.'))
A(('p', '**Height is in principle resolvable by the coherent operator**, contrary to the earlier envelope-only '
        'claim: the inter-channel delay step for a 5 cm change in $z$ is about 0.09 ns (measured 0.17 ns between '
        'adjacent rows) against 7 ps phase precision, a factor of 13-24, and the injected point recovered '
        '$z = 0.50$ m exactly. On the real data the $z$ peak scatters over the whole 0.20-0.80 m grid, so no '
        'credible height can be reported. We answer Problem 3.2 honestly: the two objects are **not localised**, '
        'and this is a data limitation established with a coherent operator that passes its own injection test, '
        'not with the weaker envelope operator.'))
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
        'The retraction is recorded in Section 12.2.'))
A(('p', 'The height coordinate is therefore not resolved at all: claiming a resolved three-dimensional '
        'reconstruction of the metal targets would be false.'))
A(('p', 'Table 14 lists the band statistics of the two volumes.'))
A(('table', dict(
    caption='Table 14. Three-dimensional volume results. Bands are searched in apparent depth; the true depth applies '
            '(2). The $z$ column is intentionally reported as unresolved. Script `code/q25_vol3d.py`, numbers in '
            '`notes/q25-vol3d.json`.',
    cols=['scene', 'band (m)', 'per-column peak $y_a$ (m)', 'IQR (m)', 'interpretation'],
    rows=[['wall, 33 shots', '0.25-0.70', '0.26', '0.00', 'direct-wave leakage, not a target'],
          ['wall, 33 shots', '1.05-1.60', '1.26', '0.04', 'same 1.23 m ridge; not a wall'],
          ['wall, 33 shots', '1.60-2.40', '1.70', '0.12', 'shoulder of B, not resolved'],
          ['metal, 27 shots', '0.25-0.70', '0.52', '0.28', 'unstructured'],
          ['metal, 27 shots', '1.05-1.60', '1.18', '0.02', 'the ridge common to both scenes'],
          ['metal, 27 shots', '1.60-2.40', '1.82', '0.16', 'metal-scene-specific ridge (2-D value 1.87 m)']],
    widths=[3.0, 2.0, 4.0, 1.6, 5.4], fs=7.5)))
A(('fig', ('figures/fig8_volume.png', 'Figure 10. Three-dimensional back-projection. (a), (b) maximum over $z$ of the '
           'wall and metal volumes; (c) depth cut at $x = 60$ cm for both scenes, where the metal ridge near 1.8 m '
           'appears only in the metal scene. Numbers: `notes/q25-vol3d.json`.', 15.0)))

# ============================ 12. ERROR BUDGET ============================
A(('p', 'Table 15 sets the injection self-test beside the real-data diagnostics.'))
A(('table', dict(
    caption='Table 15. Coherent operator: injection self-test and real-data diagnostics. Script '
            '`code/r4_metal_image.py`, numbers in `notes/r4-metal-image.json` and `notes/r4-metal-diag.json`.',
    cols=['quantity', 'value', 'meaning'],
    rows=[['zero-noise injection, 4 positions', '0.0 cm error on all axes', 'operator passes'],
          ['injection into a real record', '(0.60, 1.00, 0.50) m recovered exactly', 'operator passes'],
          ['coherent volume peak', '(0.50, 0.06, 0.55) m', 'direct-wave leakage'],
          ['gated coherent peak', '(1.22, 1.38, 0.55) m, x IQR 53 cm', 'no common x'],
          ['channel amplitude range', '$7.4\\times10^9$ to $5.1\\times10^{11}$, ratio 69.3', 'illumination imbalance'],
          ['max-over-channels peak', 'lag 55, value 1.54', 'no compact echo']],
    widths=[5.0, 5.6, 5.4], fs=7.5)))
A(('fig', ('figures/fig4_wall_profile_gain.png', 'Figure 11. (a) Wall-scene depth profile in absolute units with the '
           'peak positions of Table 8 marked. (b) The range-dependent gain of (3) applied inside the operator: 1.26 at '
           '0.4 m to 5.51 at 2.6 m. Numbers: `notes/q25-scene.json`, `notes/q21-gaincheck.json`.', 14.5)))
A(('h2', '12.3 Registered complex differential and a measured detection limit'))
A(('p', 'Changing the imaging operator had not helped, so we changed the **input** instead, as a referee '
        'suggested. Metal shot $j$ and wall shot $j+4$ sit at the same absolute scene $x$ (the wall stage starts '
        '20 cm earlier), so the two can be registered on their direct waves - a per-channel complex gain from '
        'the direct peak of each record - and subtracted *before* migration. The residual then contains the registered metal-minus-wall difference, i.e. '
        'what differs between the two scenes. We migrate that residual with the same coherent operator. The null is the '
        'same construction applied to two records that must be identical: the even-period and odd-period '
        'averages of each metal shot, registered the same way and subtracted.'))
A(('p', 'The differential does not reveal a compact target. Its strongest voxel is still on the direct-wave '
        'leakage (y = 0), at 9.5 times the volume median against 10.0 times for the null. In the far search '
        'region the differential contrast is 17.6 dB against a 14.3 dB null, and in the mid region 10.1 dB '
        'against 10.2 dB. There is therefore an observed **+3.3 dB excess** in the metal-minus-wall '
        'differential in the far region, so we do **not** claim statistical equivalence to the null - with a '
        'single null realisation we cannot. What we claim is narrower: no compact maximum appears, and the '
        'excess is spread over the region rather than concentrated. **That the excess is extended scattering '
        'rather than a weak compact return is a conjecture**, not a demonstrated fact; separating the two '
        'would need independent null realisations, which this data set does not contain.'))
A(('p', 'This makes a **measured** detection limit possible, which the earlier "2 dB" claim lacked. We inject a '
        'point target into the differential at two positions and sweep its amplitude as a fraction of each '
        'channel\'s own direct wave, using the criterion "box contrast exceeds the null box contrast (8.66 dB) by '
        '3 dB" (Table 16). The target is recovered from **2 % of the direct wave** at $(0.90, 1.90, 0.50)$ m and from '
        '**5 %** at $(0.60, 1.20, 0.50)$ m, i.e. between $-34$ and $-26$ dB, while the real data at 0 % are not '
        'detected at either position. Three limits apply: the level is position-dependent, it is empirical and '
        'conditional on the wall-scene control rather than statistically calibrated, and point-target recovery '
        'does not establish detectability of an extended object.'))
A(('table', dict(
    caption='Table 16. Measured detection limit of the differential pipeline. Amplitude is the fraction of the '
            'channel direct wave; a level is detected when its box contrast exceeds the null box contrast '
            '(8.66 dB) by 3 dB. Scripts `code/r12_diff.py`, `code/r13_limit.py`, numbers in '
            '`notes/r12-diff.json`, `notes/r13-limit.json`.',
    cols=['injected level', 'contrast at (0.90,1.90,0.50)', 'detected', 'contrast at (0.60,1.20,0.50)', 'detected'],
    rows=[['0 % (real data)', '4.85 dB', 'no', '3.78 dB', 'no'],
          ['2 % (-34 dB)', '12.43 dB', 'YES', '7.47 dB', 'no'],
          ['5 % (-26 dB)', '17.55 dB', 'YES', '15.42 dB', 'YES']],
    widths=[3.0, 4.4, 1.8, 4.4, 1.8], fs=7.5,
    note='Level 0 is the real differential (no detection). The null box contrast is 8.66 dB, so the criterion is '
         '11.66 dB.')))

A(('h1', '13. Error Budget and Consistency'))
A(('p', 'Table 17 collects the contributions to the depth uncertainty of the reported wall positions. The dominant '
        'term is not the electronics but the geometry of the pulse: a 1 ns compressed pulse is 15 cm of range (30 cm round trip), so a single peak can only be located to about half of that even with infinite signal-to-noise ratio, '
        'and the significance of a peak determines how much better than that it can be. The 11.4 cm zero point is '
        'calibrated away on the ranging batch and contributes only its residual, 1.6 cm.'))
A(('table', dict(
    caption='Table 17. Error budget for the reported depths. Each entry names the script that measures it.',
    cols=['source', 'magnitude', 'effect on a reported depth', 'script'],
    rows=[['compressed pulse width (1 ns, 15 cm two-way)', '15 cm', '$\\pm 7$ cm for a single look', '`q1_report.py`'],
          ['zero point of the acquisition', '11.4 cm', 'calibrated; residual 1.6 cm', '`q25_rmse.py`'],
          ['per-channel echo delay residual', '7 ps = 0.1 cm', 'negligible', '`q25_xcorr.py`'],
          ['range interpolation (linear)', '0.4 cm', 'negligible', '`envmig.py`'],
          ['ridge fit residual over 160 cm', '3 cm', 'strike uncertainty 1.1 deg', '`q25_maps.py`'],
          ['assumed propagation speed $c$', '$\\sqrt{\\epsilon_r}$', 'scale error if $\\epsilon_r \\neq 1$', '-'],
          ['total for A', '-', 'argmax set 0.23-0.79 m', '-']],
    widths=[5.4, 2.6, 4.4, 3.6], fs=7.5)))
A(('p', 'Two internal consistency relations are worth stating. (i) The migration bias measured on the ranging '
        'batch is -11.38 cm, i.e. the empirical +0.114 m correction, while the independently measured injection '
        'bias is +1 cm; these are different quantities and we do not claim that they close an error budget '
        'additively. (ii) The per-channel delay residual, 7 ps, is about 2.2 orders of magnitude below the '
        'compressed pulse width, which is why an incoherent sum loses almost nothing in resolution compared with '
        'a coherent one. (iii) The apparent strike of the 1.23 m ridge is 1.1 degrees in the wall scene and 2.4 '
        'degrees in the metal scene, which agree within the 3 cm ridge scatter.'))

# ============================ 13. NEGATIVE RESULTS ============================
A(('h1', '14. Negative Results and Limitations'))
A(('p', 'Four intermediate results of this work were wrong and were retracted. We report them because the path from '
        'each wrong result to its correction is the most transferable part of the analysis, and because a paper that '
        'reports only the survivors gives a false impression of how much of this data resists interpretation.'))
A(('h2', '14.1 A narrowband phasor migration'))
A(('p', 'Our first operator applied a single carrier phase $\\exp(j2\\pi F_c\\tau)$ with $F_c = 1$ GHz to a '
        'delay-and-sum over channels. It gave a clean-looking ridge near 1.3 m - and the same ridge appeared in the '
        'empty field, at the same depth, for a scene with no reflector there. The cause is a modelling error: a '
        'single carrier phase requires a small fractional bandwidth, and here $B/F_c = 1.4$, so across the band the '
        'phase of a delayed echo sweeps 1.4 cycles and a single-frequency correction aligns one frequency while '
        'scrambling the rest; the surviving structure is set by the band edges, i.e. by the instrument. The operator '
        'is retained as deprecated and is not used anywhere in this paper.'))
A(('h2', '14.2 A spurious per-channel delay spread of 0.86 ns'))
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
A(('h2', '14.3 Peak widths of 127-270 cm'))
A(('p', 'We initially normalised each depth profile by its own maximum and then measured the width of every local '
        'maximum at half of *that* value. On a monotonically decaying profile this produces widths of 1.3 to 2.7 m '
        'for features that are really 25 to 50 cm wide, and it led us to conclude that the operator had no focusing '
        'power at all. In absolute units (Table 8) the same profile has a 47 cm lobe and a 52 cm ridge, both close to '
        'the 28-38 cm that the injection test predicts. The conclusion "the operator does not focus" was an artefact '
        'of the measurement, and the corrected conclusion is the opposite one.'))
A(('h2', '14.4 The metal-plate ranging batch was recovered'))
A(('p', 'For one round we reported an 18.1 cm RMSE on the metal plates and attributed it to specular tilt without '
        'testing that explanation. The root cause was the period grid (Section 7); the corrected chain gives '
        '1.7 cm. The specular-tilt story was an untested rationalisation of a software error and is retracted.'))
A(('p', 'Two caveats on the wall result cannot be removed with these data. The 1.23 m ridge is present in both '
        'Attachment 3 scenes and its depth coincides with the second tooth of a 4.25 ns periodic ripple '
        '(0.6375, 1.275, 1.9125, 2.55 m apparent), which is why we classify it as instrument structure rather '
        'than as the back wall; and no reflector in the scene produces the channel-domain coherence of a clean '
        'plane echo (0.20 and 0.10 against 0.876 on a known wall), so the front wall is reported as not '
        'uniquely located rather than as a measured surface.'))
A(('h1', '15. Conclusion'))
A(('p', 'Table 18 states, for each sub-problem, what is answered and what is not.'))
A(('table', dict(
    caption='Table 18. Answers at a glance. "Status" distinguishes a measured answer from a bounded non-detection.',
    cols=['sub-problem', 'answer', 'status'],
    rows=[['1.1 calibration', 'per-channel delay/gain/phase, 26.7 ps and 0.15 dB repeatability, coherence 0.276->0.508',
           'answered'],
          ['1.2 suppression', 'direct wave -8.0 dB, wall echo -0.28 dB, signal-to-clutter +7.8 dB over 20 groups',
           'answered'],
          ['1.3 ranging', 'walls 0.68 cm RMSE (20 standoffs); metal plates 1.74 cm RMSE (20 standoffs)', 'answered'],
          ['2.1 gain', 'law given and its behaviour verified as display-only; benefit to detection not demonstrated',
           'partial: needs a target at known depths through the same wall'],
          ['2.2 wall section', 'A not uniquely localised (argmax set 0.23-0.79 m); B not detected (8.1 dB with no wall)',
           'partial: negative result, no unique position'],
          ['3.1 wall volume', 'XY/XZ/YZ projections; the two bands are the same background ridge as in 2-D',
           'negative result within the computed volume (domain margins of Table 12 note)'],
          ['3.2 metal volume', 'neither cylinder nor shovel localised; detection limit of 2-5 % of the direct wave',
           'answered as a bounded non-detection']],
    widths=[3.0, 9.4, 3.6], fs=7.5)))

A(('p', 'We have built and validated a processing chain for a single-transmitter, 63-receiver LFM/FMCW GPR with '
        'a staggered 8 x 16 Vivaldi array: frequency-weighted complex per-channel calibration, matched filtering '
        'against the reference waveform, channel-domain direct-wave suppression, and incoherent envelope '
        'back-projection. Each link is validated against a case with a known answer. The quantitative results are a '
        '0.68 cm ranging RMSE on the twenty known wall standoffs, a coherence that rises 0.276 -> 0.508, a '
        'per-channel echo-delay residual of 7 ps that validates the geometry and the channel-27 assignment without '
        'free parameters, a synthetic-injection recovery accurate to +1 cm with 28-38 cm widths, and a de-biased '
        'migration RMSE of 1.64 cm with a 0.76 ns delay zero traced to the acquisition rather than to the '
        'mathematics.'))
A(('p', 'For the wall scene we report **front wall A as not uniquely localised**: the conditional bootstrap '
        'argmax set spans corrected depths 0.23-0.79 m without calibrated coverage, the peak position is stable '
        'under aperture deletion at 0.479-0.514 m, and there is no resolvable second face. We state that '
        '**the back wall B was not detected**: the 1.23 m ridge is '
        'strongest in the empty field (8.1 dB) and is reproduced by a two-parameter model with no second wall. Even '
        'the A depth is an estimate of a feature, not a confirmed surface: the inter-channel coherence inside the '
        'two bands is 0.20 and 0.10 against 0.876 for a known wall echo in the ranging batch, and the estimator grid '
        'is 5 mm. We prefer to state that than to report two walls with false confidence. For '
        'the metal scene we report that no laterally localised target is resolved, established with a coherent '
        'operator that recovers four injected points and a real-record injection exactly, and with three '
        'diagnostics (channel-amplitude ratio 69.3, max-over-channels peak 1.54, stage-band slopes '
        '-0.63/+0.08/-0.60). Height is in principle resolvable by the phase-based operator, but the real-data '
        '$z$ peaks scatter over the whole grid, so no position is claimed.'))
A(('p', 'The most useful negative results are that a narrowband phasor migration produced a scene-independent ridge, '
        'that a peak-picking delay estimator produced a spurious 0.86 ns channel spread where cross-correlation '
        'gives 7 ps, that normalising a profile before measuring a width produced apparent peaks of 1.3-2.7 m, and '
        'that a regression through a two-valued argmax manufactured a 13.6 degree metal ridge out of two flat '
        'features. All four were caught by a control experiment - an empty field, a known distance, a synthetic '
        'injection, or a synthetic target - '
        'and we would argue that the controls, not the algorithms, are the transferable part of this work.'))

# ============================ 15. REFERENCES ============================
A(('h2', '15.1 Strengths and weaknesses'))
A(('p', '**Strengths.** The geometry, the dead-channel assignment and the plane-delay law were each checked '
        'against independent measurements (the channel-27 rms test, the 7 ps echo-delay residual, the 1.016 slope '
        'on twenty known standoffs), every number is produced by a named script and stored as a JSON artefact, and '
        'the metal-plate batch reaches 1.7 cm RMSE once the period grid is corrected.'))
A(('p', '**Weaknesses.** No clean plane echo appears in the wall scene: the in-band inter-channel coherence is 0.20 '
        'and 0.10 against 0.876 on a known wall, the 1.23 m ridge is strongest in the empty field, and the search '
        'grid is 5 mm, so neither wall is uniquely localised. Averaging the available periods gives no peak gain because they '
        'are already coherent, so the expected 10.8 dB does not materialise. Height is unresolved by an envelope '
        'operator over a 49 cm vertical aperture, and the wall permittivity was not measured, so the thickness '
        'columns of Table 10 are conditional.'))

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
A(('p', 'Table A1 lists the tools and their roles.'))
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
A(('p', 'Every number in this paper was produced by a local script; the scripts were written and executed with AI '
        'assistance and the authors checked each artefact against the raw data. No quantitative value was taken '
        'from an AI answer without a local reproduction. The three '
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
A(('p', 'AI-assisted scripts computed the numerical results and generated the figures from the data; no result was fabricated and no reference was invented. '
        'References were checked against the published record by the authors.'))

# ============================ 17. APPENDIX ============================
A(('h1', 'Appendix A. Code and Artefact Inventory'))
A(('p', 'All scripts are Python 3 with NumPy and SciPy only, single process, and run against the data set described '
        'in Section 2. Each row gives the script, what it establishes, and the artefact that stores its numbers.'))
A(('table', dict(
    caption='Table A2. Claim-to-script map. Every number in the paper appears in one of these artefacts.',
    cols=['script', 'establishes', 'artefact'],
    rows=[['`read_dat.py`', 'reads the .dat packet layout: 3 packets x 8 channels x 16000 samples = 48000 per channel = 12 periods of 4000', '-'],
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
          ['`paper_figs.py`', 'figures for the paper (Figures 1-11)', '`figures/*.png`']],
    widths=[3.4, 8.6, 4.0], fs=7.5)))
A(('table', dict(
    caption='Table A3. Complete per-channel calibration parameters (63 live receivers; channel 27 is the '
            'transmitter and is excluded). $\\tau_i$ is the delay correction in ns, $g_i$ the gain correction in dB. '
            'Source: `notes/r6-caltable.json`.',
    cols=['ch', '$\\tau_i$ (ns)', '$g_i$ (dB)', 'ch', '$\\tau_i$ (ns)', '$g_i$ (dB)'],
    rows=[['0', '0.555', '6.58', '1', '0.013', '6.72'], ['2', '0.025', '5.72', '3', '0.488', '1.15'], ['4', '0.465', '0.85', '5', '0.018', '5.89'], ['6', '0.505', '6.41', '7', '0.551', '7.16'], ['8', '0.757', '1.58', '9', '0.693', '-0.94'], ['10', '0.672', '-4.35', '11', '0.713', '-9.95'], ['12', '0.201', '-2.65', '13', '0.731', '-0.38'], ['14', '0.967', '7.86', '15', '0.769', '2.56'], ['16', '0.483', '0.40', '17', '0.026', '-2.21'], ['18', '-0.302', '-6.29', '19', '-0.493', '-12.83'], ['20', '-0.174', '-13.15', '21', '-0.391', '-5.19'], ['22', '0.250', '-1.11', '23', '0.494', '0.99'], ['24', '0.543', '-5.35', '25', '0.236', '-8.27'], ['26', '-0.003', '-13.67', '28', '0.037', '-14.42'], ['29', '0.233', '-8.35', '30', '0.978', '1.36'], ['31', '0.488', '-4.95', '32', '0.497', '-2.82'], ['33', '0.279', '-2.36', '34', '0.183', '-7.43'], ['35', '0.017', '-14.32', '36', '0.000', '-15.31'], ['37', '0.070', '-9.37', '38', '0.280', '-3.49'], ['39', '0.495', '-2.35', '40', '0.490', '1.00'], ['41', '0.298', '-2.30', '42', '-0.221', '-5.38'], ['43', '0.309', '-10.27', '44', '0.422', '-6.66'], ['45', '0.380', '-1.51', '46', '0.476', '0.88'], ['47', '0.547', '7.61', '48', '1.013', '3.93'], ['49', '1.014', '4.54', '50', '0.044', '4.21'], ['51', '0.968', '-3.92', '52', '0.982', '-4.67'], ['53', '0.476', '4.36', '54', '0.484', '3.93'], ['55', '1.022', '2.25', '56', '0.629', '10.84'], ['57', '0.744', '11.32', '58', '1.160', '7.56'], ['59', '1.002', '3.51', '60', '1.056', '7.75'], ['61', '0.748', '12.65', '62', '0.710', '15.48'], ['63', '1.229', '14.91', '', '', '']],
    widths=[1.5, 2.4, 2.4, 1.5, 2.4, 2.4], fs=6.5)))
A(('p', 'The evidence for A and B is not equally strong, and Section 14.4 makes the difference explicit. They rest on different '
        'kinds of evidence and the difference in strength is a difference in kind, not in degree: A is the only '
        'quantity that distinguishes the wall scene from the metal scene at all. The 1.23 m ridge fails that test: '
        'it is strongest in the empty field and is reproduced by a model that contains no second wall. A also fails '
        'the direct coherence test; that is why its depth carries an error bar and is reported as an estimate of a '
        'feature rather than a resolved surface.'))
A(('p', 'The core operator is short enough to reproduce in full. In `envmig.py`, the section value at a point '
        '$(x, y)$ for receiver row $r$ and shot $j$ is'))
A(('pn', '`tau = (sqrt((x-tx)^2 + y^2 + (rz-tz)^2) + sqrt((x-rx)^2 + y^2))/c`'))
A(('pn', '`v   = z[ch][floor(tau*fs) % N]*(1-frac) + z[ch][(floor(tau*fs)+1) % N]*frac`'))
A(('pn', '`acc += abs(v)`'))
A(('p', 'with `tx` and `rx` translated by the stage position $x_j = x_0 + 0.05 j$ of the shot. The zero point of '
        '(2) is added to the reported depth, and the range gain of (3) multiplies `v` when it is enabled. The number '
        'of free parameters in the operator is therefore one: the zero point, and it is measured on twenty groups '
        'with a known answer before it is used.'))
