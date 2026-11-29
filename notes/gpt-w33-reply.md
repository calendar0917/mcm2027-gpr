1. Cover — SELF-CONTRADICTION. “是否愿意参加 2026年美国赛” contradicts “2027 Mathematical Contest in Modeling (MCM)” and the signing date of December 4, 2026.
Correction: “是否愿意参加 2027年美国赛”.

2. Summary, §5.1, Table A2 — SELF-CONTRADICTION. “Each file holds three packets” contradicts §8.4: “11 have three, 7 have two and 2 have four”.
Correction: “Most files contain three packets, giving 12 periods; the metal-plate ranging batch contains two to four packets per file.”

3. Summary, §1 — FACTUAL ERROR. “the physical 2.3-3.7 GHz band folded into the second Nyquist zone”. The physical band occupies the second Nyquist zone before sampling.
Correction: “the physical 2.3–3.7 GHz band in the second Nyquist zone is aliased into the digital 0.3–1.7 GHz band.”

4. Summary, §§1, 6.2, 7 — FACTUAL ERROR. “the 64 channels are coherent to 7 ps”; “all 64 channels”; “the 64 channels are aligned to 7 ps”. These contradict §5.1: “channel 27 ... is dead in the data” and “the 63 live channels are used everywhere below”.
Correction: Replace “64 channels” with “63 live receiver channels” wherever measured echo coherence or direct-wave alignment is described.

5. Summary, §6.2, Table 3 — SELF-CONTRADICTION. “25.6 to 31.1 dB” contradicts the stated formula 
20
log
⁡
10
(
Γ
⋅
63
)
20log
10
	​

(Γ⋅63) and coherence values “0.276 to 0.508”, which give 24.8 and 30.1 dB. Averaging groupwise logarithmic gains cannot explain higher values if the quoted coherences are arithmetic means of the same groups.
Correction: “24.8 to 30.1 dB, calculated from the reported mean coherences.” If the original gains are retained, verify their aggregation convention and corresponding coherence values.

6. Summary, §15, Table 18 — SELF-CONTRADICTION. “0.68 cm RMSE” is presented as ranging accuracy, whereas §8.1 explicitly states: “the scatter of these twenty estimates about their regression line”.
Correction: “0.68 cm regression-residual RMSE.”

7. Summary, §9 — SELF-CONTRADICTION. “1.75 -> 1.47” contradicts §9: “1.69 -> 1.47”.
Correction: Use the same starting value in both sections, verified against r9-verify.json; the supplied text does not establish which value is correct.

8. Summary, §§12.1–12.2 — SELF-CONTRADICTION. “The height coordinate is unresolved to ± 20 cm” contradicts §12.2: “the z peak scatters over the whole 0.20-0.80 m grid, so no credible height can be reported.”
Correction: “The height coordinate is unresolved over the searched height domain.”

9. §4, Table 1 — FACTUAL ERROR. “K | set of live receiver channels | {0,…,63}” includes transmitter channel 27.
Correction: 
𝐾
=
{
0
,
…
,
63
}
∖
{
27
}
K={0,…,63}∖{27}.

10. §4, Table 1 — TYPO / MECHANICAL. “Γ | inter-channel coherence | see §11.6”. The explicit definition of Γ appears in §6.2.
Correction: “see §6.2”.

11. §5.1 — SELF-CONTRADICTION. “for a plane 1 m away the difference in two-way path ... is ... 0.33 m” contradicts “only 0.13 ns at y = 1 m”. The 0.33 m value is an upper bound, not the path difference at 1 m.
Correction: “The path-difference upper bound is 0.326 m (1.09 ns); at y = 1 m, the actual difference is approximately 0.038 m (0.13 ns).”

12. §5.1, Table 2 — TYPO / MECHANICAL. “Inventory of the three batches” contradicts the five batches listed in the table.
Correction: “Inventory of the five batches used in this paper.”

13. §5.1, Table 2 — FACTUAL ERROR. “standoff 42-121 cm, 1 cm steps” and “standoff 48-99 cm, 1 cm steps”. Consecutive 1 cm steps would give 80 and 52 standoffs, respectively, rather than 20 each.
Correction: “20 standoffs spanning 42–121 cm” and “20 standoffs spanning 48–99 cm”.

14. §5.2 — TYPO / MECHANICAL. “K = B/T_p = 1.4 MHz/µs”. Both the unit magnitude and symbol are incorrect: 
𝐵
=
1.4
B=1.4 GHz, and 
𝐾
K already denotes the receiver set.
Correction: “The chirp rate is 
𝜇
=
𝐵
/
𝑇
𝑝
=
1.4
 
G
H
z
/
𝜇
s
μ=B/T
p
	​

=1.4 GHz/μs.”

15. §5.2 — TYPO / MECHANICAL. “Section 11.1 records why an operator built on that carrier failed”. The failed narrowband operator is discussed in §14.1.
Correction: “Section 14.1 records why an operator built on that carrier failed.”

16. §5.2, Figure 1, §§11.4, 13, Table 17 — TYPO / MECHANICAL. “15 cm of two-way range” for a 1 ns delay. The total propagation path is 30 cm; the corresponding one-way range interval is 15 cm, consistent with the convention 
𝑦
=
𝑐
𝜏
/
2
y=cτ/2.
Correction: “15 cm of range, corresponding to a 30 cm round-trip propagation path.”

17. §6.1, §7, Table A3 — SELF-CONTRADICTION. “
𝐾
𝑖
(
𝑓
)
=
𝑔
𝑖
K
i
	​

(f)=g
i
	​

” uses 
𝑔
𝑖
g
i
	​

 as part of the channel response, whereas §7 defines 
𝑔
𝑖
=
20
log
⁡
10
(
m
e
d
i
a
n
 
r
m
s
/
r
m
s
𝑖
)
g
i
	​

=20log
10
	​

(median rms/rms
i
	​

), a correction gain in decibels. These have opposite correction directions and different units.
Correction: Use 
𝑎
𝑖
a
i
	​

 for the linear channel-response gain and 
𝑔
𝑖
,
c
o
r
r
,
d
B
g
i,corr,dB
	​

 for the logarithmic correction gain.

18. §6.1 — TYPO / MECHANICAL. “
𝑋
𝑖
(
𝑓
)
=
𝑋
𝑖
(
𝑓
)
𝐾
𝑖
−
1
(
𝑓
)
X
i
	​

(f)=X
i
	​

(f)K
i
−1
	​

(f)” uses the same symbol for the original and corrected spectra.
Correction: 
𝑋
𝑖
c
o
r
r
(
𝑓
)
=
𝑋
𝑖
(
𝑓
)
𝐾
𝑖
−
1
(
𝑓
)
X
i
corr
	​

(f)=X
i
	​

(f)K
i
−1
	​

(f).

19. §6.2, Table 3 — SELF-CONTRADICTION. “The per-channel delays span 0 to 1.76 ns” contradicts the signed delays in Table A3, which include −0.493 ns and extend to +1.229 ns.
Correction: “The signed delay corrections of the 63 live receivers span −0.493 to +1.229 ns.” If 0–1.76 ns uses a different reference or channel population, identify that convention explicitly.

20. §6.2, Table 3 — SELF-CONTRADICTION. “delay range / std across 64 channels” contradicts “a standard deviation of 26.7 ps across the ten empty-field groups”.
Correction: “Per-channel delay range / group-to-group delay standard deviation across ten empty-field groups.”

21. §6.2, Table 3 — SELF-CONTRADICTION. “gains span -15.3 to +40.5 dB” includes the dead transmitter, whereas Table A3 gives live-receiver corrections from −15.31 to +15.48 dB.
Correction: “Live-receiver gains span −15.31 to +15.48 dB; the excluded transmitter produces a +40.5 dB outlier.”

22. §6.2 — TYPO / MECHANICAL. “the shallow-hyperbola operator of Section 6”. Section 6 describes calibration; the plane-migration operator is introduced in §8.
Correction: “the shallow-hyperbola operator of Section 8”.

23. §7 — TYPO / MECHANICAL. “aligned by the calibration of Section 3”. Section 3 contains assumptions.
Correction: “aligned by the calibration of Section 6”.

24. §7 — SELF-CONTRADICTION. Treatment (a) specifies “the complex record of channel 36 in the same acquisition”, but the reported suppression result uses “the empty-field template”.
Correction: “The twenty-group preservation test uses least-squares projection against the empty-field template, distinct from the same-acquisition channel-36 template.”

25. §§7, 8.4, 14.4 — SELF-CONTRADICTION. Sections 7 and 14.4 report “18.1 cm RMSE” from the incorrect period alignment, whereas §8.4 reports that the same find_period_offset failure produces “48.1 cm”.
Correction: Verify the failed-run RMSE against the stored output and use the corresponding value consistently, or explicitly distinguish the two runs.

26. §8.1 — SELF-CONTRADICTION. “a maximum error of 1.50 cm” and “the worst group is off by about three grid steps” are presented alongside an uncorrected regression slope of 1.016 and intercept of −5.03 cm. The stated 0.679 cm RMSE is explicitly a regression-residual statistic.
Correction: “The maximum regression-residual error is 1.50 cm; the residual RMSE after linear calibration is 0.679 cm.”

27. §8.2 — SELF-CONTRADICTION. “the spread is 1.6-2.2 cm” excludes V3, whose standard deviation is 3.49 cm in the preceding sentence and Table 4.
Correction: “The spread is 1.64–3.49 cm across the four variants.”

28. §8.2 — TYPO / MECHANICAL. “the injection test of Section 7”. The synthetic injection test is in §10.
Correction: “the injection test of Section 10”.

29. §8.2 — FACTUAL ERROR. “The two numbers are within 0.5 cm of each other”. The quoted values are 11.4 cm and 10.7 cm.
Correction: “The two numbers differ by 0.7 cm.”

30. §8.2 — TYPO / MECHANICAL. “The calibration of Section 3”.
Correction: “The calibration of Section 6”.

31. §8.2 — TYPO / MECHANICAL. “the wall-scene depths of Section 8”. Wall-scene imaging is reported in §§11–12.
Correction: “the wall-scene depths of Sections 11 and 12”.

32. §8.3 — SELF-CONTRADICTION. “after 3.8 dB of suppression” and “the same 3.8 dB” reuse the value that §7 explicitly replaces: “the earlier 3.8 dB figure ... is a different statistic, so we replace it with the twenty-group result.”
Correction: “The median direct-wave reduction over the twenty ranging groups is 8.0 dB.” Retain 3.8 dB only when explicitly identifying the earlier single-group statistic.

33. §9 — SELF-CONTRADICTION. “The exponent is bracketed by the plane-reflector value α = 1 ... and the point-target value α = 2” contradicts the fitted value α = 0.79.
Correction: “The fitted exponent α = 0.79 lies below, but close to, the plane-reflector value α = 1.”

34. §9, Table 6 — FACTUAL ERROR. “(1.27/0.635)^0.79 = 1.70”. The stated gain law gives 
2
0.79
≈
1.73
2
0.79
≈1.73.
Correction: “(1.27/0.635)^0.79 = 1.73”.

35. §9, Table 6 — SELF-CONTRADICTION. “The agreement to 2 % is a check that the gain is wired into the chain” contradicts the subsequent correction: “a rise to 2.81 cannot be evidence of compensation.” Table 6 also describes the ratio as back-to-front, while the discussion describes it as front-to-back.
Correction: “The predicted fixed-depth multiplicative change is 1.73 for the back-to-front ratio, or 0.578 for the front-to-back ratio. The peak-selected change from 1.69 to 2.81 does not validate the fixed-depth compensation.”

36. §9 — TYPO / MECHANICAL. “Figure 10 the corresponding section”. Figure 10 shows three-dimensional back-projection; Figure 8 shows the two-dimensional sections.
Correction: “Figure 8(a) shows the corresponding wall section, and Figure 8(b) shows the metal section.”

37. §10 — TYPO / MECHANICAL. “The -11.4 cm of Section 5.2”. The migration bias is reported in §8.2.
Correction: “The −11.4 cm bias of Section 8.2”.

38. §11.1 — FACTUAL ERROR. “K = {0,…,64}\{27}” includes nonexistent channel 64 and therefore contains 64 rather than 63 receivers.
Correction: 
𝐾
=
{
0
,
…
,
63
}
∖
{
27
}
K={0,…,63}∖{27}.

39. §11.1 — TYPO / MECHANICAL. “Section 3 shows the channels are coherent to 7 ps”. This measurement appears in §6.2.
Correction: “Section 6.2”.

40. §11.1, Tables 8–9, §12.1 — SELF-CONTRADICTION. “the sum of 63 channel envelopes” contradicts Table 8's “row 4” and §12.1's “The two-dimensional section ... uses one receiver row.” Row 4 contains only seven live receivers.
Correction: For row-4 processing, use “the sum of seven live receiver-channel envelopes”. If the profile actually uses all 63 receivers, correct the row-4 description instead. Verify against the corresponding script.

41. §11.1 — SELF-CONTRADICTION. “the peak amplitude does not grow with the number of shots” contradicts the preceding unnormalised summation over shots.
Correction: “The unnormalised peak amplitude scales with shot count; the per-shot mean amplitude does not.”

42. §11.1, Table 8 — TYPO / MECHANICAL. “the -3 dB width measured at half of the peak value”. The profile contains envelope amplitudes, so half amplitude corresponds to −6.02 dB, not −3 dB.
Correction: “The −3 dB width is measured at 0.708 of the peak amplitude.” If the scripts actually use half amplitude, relabel the reported widths as half-amplitude widths instead.

43. §11.3 — FACTUAL ERROR. “a different geometry (a range-varying standoff rather than a translation)” describes the empty-field batch, contradicting Table 2: “fixed array, no target”.
Correction: “a different acquisition geometry (a fixed array without a target rather than a translated array)”.

44. §11.3, Table 9 — SELF-CONTRADICTION. “1.23 m, 13.45, 8.0 dB, 26 cm” contradicts Table 11's empty-field significance of 8.13 dB and the repeatedly quoted 8.1 dB.
Correction: “1.23 m, 13.45, 8.1 dB, 26 cm”.

45. §11.4 — SELF-CONTRADICTION. “a simultaneous 95 % set” contradicts “neither interval carries statistically calibrated coverage”.
Correction: “a conditional bootstrap argmax set at the nominal 95% level, without statistically calibrated coverage.”

46. §11.4, AI Use Report B — TYPO / MECHANICAL. “counter-model of Section 14.4” and “counter-model of Section 11.6”. Section 14.4 concerns metal-plate ranging; §11.6 concerns wavefront curvature. Neither contains the referenced counter-model.
Correction: “the two-parameter counter-model consisting of a scaled metal profile and a near-field term”. Remove the incorrect section references; no correct section number is identifiable in the supplied text.

47. §11.4, §13 — SELF-CONTRADICTION. “For B ... a strike of 1.14 degrees: the wall runs parallel to the scanning axis” and “The strike of B measured on the wall scene” contradict “The back wall B was not detected.”
Correction: “The scene-independent ridge has an apparent strike of 1.14°. The strike of back wall B cannot be determined.”

48. §11.4, Tables 8 and 14 — SELF-CONTRADICTION. “shoulder of B” contradicts the conclusion that the ridge is not attributable to wall B.
Correction: “Shoulder of the scene-independent ridge.”

49. §11.4, Table 11 — SELF-CONTRADICTION. “wall-specific; interval 0.479-0.514” contradicts the explicit distinction that this interval is “peak-position sensitivity to aperture deletion, not an overall localisation uncertainty”.
Correction: “Wall-specific feature; aperture-deletion peak range 0.479–0.514 m; conditional argmax set 0.23–0.79 m.”

50. §11.4, Table 10, §15, Table 18 — FACTUAL ERROR. “Table 10 is the answer to Problem 2.2” omits parts of the specified deliverable: both wall strikes and the comparison of back-wall identifiability with and without gain.
Correction: “Partial answer to Problem 2.2: A has a conditional depth set of 0.23–0.79 m and unresolved strike; B has undetermined position and strike. Improvement in B identifiability with gain has not been demonstrated, and no quantitative gain-on/off identifiability comparison is reported.”

51. §11.5 — SELF-CONTRADICTION. “The coherent gain is 0.1-0.8 dB in all three bands” contradicts Table 12, which reports floor changes of +0.84, +0.10 and −0.47 dB, and peak changes of −0.90, −0.03 and −1.21 dB.
Correction: “The coherent-stack floor changes range from −0.47 to +0.84 dB, and peak changes range from −1.21 to −0.03 dB.”

52. §11.5 — FACTUAL ERROR. “the shots ... are identical” contradicts Table 12's phasor magnitudes of 0.92–1.00 and nonzero peak changes.
Correction: “The shots exhibit high phase consistency but are not identical.”

53. §11.6 — TYPO / MECHANICAL. “the strong echoes of Section 3”. The 7 ps echo-delay measurement is reported in §6.2.
Correction: “the strong echoes of Section 6.2”.

54. §12.1 — TYPO / MECHANICAL. “The two-dimensional section of Section 8”. Section 8 covers ranging.
Correction: “The two-dimensional section of Section 11”.

55. §12.1, §15, Table 18 — SELF-CONTRADICTION. “answered as a negative result” is an unqualified status for Problem 3.1, despite the explicit domain disclosure that the volume excludes the required margins 
𝑦
=
0
y=0–20 cm and 
𝑧
=
20
z=20–25 cm and extends beyond the required maximum depth of 250 cm.
Correction: “Partial-domain imaging: negative result within the computed volume.”

56. §12.1 — FACTUAL ERROR. “0.09 ns, four times smaller than the 1 ns compressed pulse”. The ratio is 
1
/
0.09
≈
11.1
1/0.09≈11.1.
Correction: “0.09 ns, approximately eleven times smaller than the 1 ns compressed pulse width.”

57. §12.2 — SELF-CONTRADICTION. “the same operator and the same grid” does not distinguish the wall-domain grid from the required Problem 3.2 domain, whose x extent is 0–130 cm rather than −20–140 cm.
Correction: “The metal volume uses the same operator and grid spacings. The required metal-scene domain is x ∈ [0,130], y ∈ [0,250], z ∈ [20,80] cm.” The actual metal-volume bounds are not independently established in the text.

58. §12.2 — SELF-CONTRADICTION. “87 of the 161 columns” is presented in the volume description, but the declared 2 cm x-spacing gives 81 columns over the wall domain or 66 over the required metal domain. Table 14 identifies 1.87 m as the two-dimensional value.
Correction: “In the 161-column two-dimensional section, the per-column peak sits at 1.87 m in 87 columns.”

59. §12.2 — FACTUAL ERROR. “the wall is -6.9 units stronger” contradicts §11.3, which reports a wall-minus-metal difference of +6.9 units at 0.30 m.
Correction: “the wall is 6.9 units stronger”.

60. §12.2, Table 14 — SELF-CONTRADICTION. “metal target (2-D value 1.87)” contradicts “neither object can be assigned coordinates” and the reported non-localisation.
Correction: “Metal-scene-specific ridge (2-D value 1.87 m); target identity unresolved.”

61. §12.3 — SELF-CONTRADICTION. “The residual then contains only what the metal objects add” contradicts §11.3, which establishes that the wall scene contributes its own near-field response and attenuation.
Correction: “The residual contains the registered metal-minus-wall scene difference, including differences in both wall and metal responses.”

62. §13, Table 17 — SELF-CONTRADICTION. “a single peak can only be located to about half of that even with infinite signal-to-noise ratio” contradicts §5.2: “a peak can be located to a small fraction of that ... when its signal-to-noise ratio is high”, and the +1 cm injection recovery in §10.
Correction: “The compressed-pulse width limits separation of nearby reflectors but does not impose a half-width lower bound on isolated-peak localisation precision.”

63. §§8.2, 13 — FACTUAL ERROR. “0.76 ns, and ... +1 cm, add up to the observed 11.4 cm”. The stated 0.76 ns already corresponds to 11.4 cm. Furthermore, the measured migration bias is negative, whereas the injection bias is positive.
Correction: “The measured migration bias is −11.38 cm, corresponding to an empirical correction of +0.114 m. The independently measured synthetic-injection bias is +1 cm; these values do not establish an additive error-budget closure.”

64. §13 — FACTUAL ERROR. “7 ps, is three orders of magnitude below the compressed pulse width”. The stated pulse width is 1 ns = 1000 ps, approximately 143 times larger than 7 ps.
Correction: “7 ps is approximately 2.15 orders of magnitude below the compressed pulse width.”

65. §14 — SELF-CONTRADICTION. “Three intermediate results of this work were wrong and were retracted.” Sections 14.1–14.4 enumerate four such results.
Correction: “Four intermediate results of this work were wrong and were retracted.”

66. §14.1 — TYPO / MECHANICAL. “B/F_c = 1.4, so across the band the phase of a delayed echo sweeps 1.4 cycles”. The dimensionless fractional bandwidth is not the phase excursion; the latter also depends on delay τ.
Correction: “B/F_c = 1.4, and across the band the phase of a delayed echo sweeps 
𝐵
𝜏
Bτ cycles.”

67. §15, Table 18 — TYPO / MECHANICAL. “detected limit 2-5 % of the direct wave”.
Correction: “detection limit of 2–5% of the direct wave”.

68. §15.1 — SELF-CONTRADICTION. “the 1.026 slope on twenty known standoffs” contradicts §8.1: “a slope of 1.016”.
Correction: “the 1.016 slope on twenty known standoffs”.

69. AI Use Report B — TYPO / MECHANICAL. “The three retractions of Section 11”. The three specified retractions appear in §§14.1–14.3.
Correction: “The three retractions described in Sections 14.1–14.3”.

70. AI Use Report C — SELF-CONTRADICTION. “We did not use AI to write the numerical results ... or to generate figures” contradicts Table A1's description of the local AI agent: “computed every number, produced every figure and table”.
Correction: “AI-assisted scripts computed the numerical results and generated the figures from the data. No numerical results or references were fabricated.”

71. Appendix A — TYPO / MECHANICAL. “the data set described in Section 2”. Section 2 contains definitions; the dataset inventory and file structure appear in §5.1.
Correction: “the data set described in Section 5.1”.

72. Appendix A, Table A2 — SELF-CONTRADICTION. “all eight figures of the paper”. The paper contains Figures 1–11.
Correction: “Figure generation scripts and outputs.” The exact subset generated by paper_figs.py cannot be determined from the supplied text.