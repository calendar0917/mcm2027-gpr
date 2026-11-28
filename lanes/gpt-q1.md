You are helping with a Chinese graduate-level mathematical-contest paper (电子科技大学 2027 数模模拟赛 A 题), written in English. Read the public repo first:

https://github.com/calendar0917/mcm2027-gpr

Files to read (all public, small):
- notes/data-profile.md  <- the verified data facts and the Q1 numbers (read this first)
- notes/data-card.md     <- acquisition parameters and file layout
- notes/q1-numbers.json  <- raw numbers behind the tables
- notes/A题-正文.txt      <- full problem statement in Chinese (Problems 1,2,3)
- code/gload.py, code/q1suppress.py, code/ranging.py, code/imaging.py <- the processing actually used
- figures/fig1_lfm.png, fig2_calibration.png, fig3_ranging.png

Setting: single-transmit / 64-receive Vivaldi array (8 rows x 16 columns, staggered), stepped-free
real LFM 0.3-1.7 GHz, fs = 4 GHz, 4000 samples per 1 us period, 3 periods kept. 附件2 = ranging
data (10 empty-field groups, 20 wall groups at known distances 42-121 cm, 20 metal-plate groups at
known distances 48-99 cm). 附件3 = imaging data (33 wall positions, 27 metal-target positions, the
array translated along x in 5 cm steps).

What we have established (do not re-derive, treat as given):
1. Pulse compression with the reference LFM works: normalised matched-filter peak 0.29-0.90
   (median 0.70), period-to-period correlation 0.998. (An earlier claim that the data contain no
   chirp was a reader bug, now fixed.)
2. Calibration: per-channel delay (repeatability 27 ps rms) and gain (31 dB spread) from the
   empty-field groups; the measured delays are mostly hardware, not geometry (residual against the
   geometric Tx-Rx delay is 0.29 ns = 4.4 cm of path).
3. Direct-wave suppression: empty-field baseline, records normalised by their own complex direct
   peak, plus a per-channel complex least-squares scale alpha_i = <z_b,z_i>/<z_b,z_b>; 4.7 dB
   energy suppression in t < 0.6 ns, and the leftover is incoherent across channels (averages down
   by ~8x over 63 channels).
4. Ranging (Q1.3): delay-and-sum of the 63 residual profiles along the plane law
   tau_i(y) = sqrt(dx_i^2 + dz_i^2 + 4 y^2)/c, peak in y. On the 20 wall groups: slope 1.016,
   offset -5.0 cm, corr 0.9995, RMSE 0.68 cm, max error 1.5 cm. A control test (residual energy at
   the true 2d/c vs a window 2-6 ns later) gives 5.3-7.5x for every wall group.
5. The 20 metal-plate groups DO NOT work with the same estimator: every group peaks at the room rear
   wall (108-116 cm) instead of the plate. The plate echo is 4-12 dB below the direct wave (walls
   are 0 +- 2 dB). Coherent 2D backprojection focuses walls at their true depth (contrast 5.1) but
   plates at 1.04-1.18 m (contrast 2-3). Tried and failed: median-over-groups second-stage
   background removal, coherence-factor (|sum v| / sum |v|) depth estimator, nearest-channel subsets.

Questions - answer each concretely, with equations and algorithm steps, no generic advice:

Q-A. Paper architecture for a 25-page limit: give a section-by-section plan (with approximate page
budget) for Abstract + Contents + body + references, covering Problems 1-3. Which tables/figures
belong where, and what goes to the appendix.

Q-B. The metal-plate failure. What processing should we try next that has a real chance (be
specific: e.g. spatial smoothing / subspace clutter removal, sparse recovery, phase-coherence
weighted backprojection, time-frequency masking, antenna-pair selection by specular geometry)?
And, if it still fails, how do we write it up so that it reads as an honest, quantified limitation
rather than a hole in the work? What exactly should we report for those 20 groups in the answer to
Q1.3?

Q-C. Q2.1 (far-echo enhancement): the rear wall sits behind the front wall and its echo is 5-10 dB
weaker. Propose a specific distance/time-dependent gain (form with the parameters to estimate, how
to calibrate it from the empty-field record), and the quantitative metric by which we claim the
rear wall became identifiable.

Q-D. Q2.2 (2D section): one row of the array, image x in [-20,140] cm, y in [0,250] cm. Which row
should we choose and why? Give the exact imaging formula (delay-and-sum / migration) with the
coordinate conventions, the grid and interpolation choices, the apodization/weighting, and 3-4
quantitative image-quality metrics we can report (with how to compute them on this data).

Q-E. Q3 (3D): 附件3 gives 33 wall shots and 27 metal-target shots, array translated 5 cm per shot.
Should the 3D image be formed per shot and then combined incoherently, or should the 33/27 shots be
combined coherently into one synthetic aperture (equivalent to a 2.8 m/1.3 m long aperture)? What
breaks coherent combination here (positioning error, phase drift, near-field curvature), and what
would you do to check it on the data we have? Give the resulting algorithm for Q3.1 and Q3.2 and the
volume bounds to report (x, y, z ranges).

Be quantitative and compact. Prefer explicit formulas over prose.
