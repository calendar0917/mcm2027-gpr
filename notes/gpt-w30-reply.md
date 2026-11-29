1. Verdict on the seven sub-problems

Judged solely from the supplied text; actual figure contents, raw data, scripts and JSON outputs are not available for verification.

Problem

	

Verdict

	

Justification




1.1

	

ANSWERED

	

Amplitude, phase and delay corrections are formulated, with before/after plots described and calibration parameters tabulated.




1.2

	

ANSWERED

	

Suppression and target-echo preservation are quantified over twenty groups in §7.




1.3

	

ANSWERED

	

Both wall and metal-plate ranging results are provided, although the wall RMSE requires qualification.




2.1

	

PARTIAL

	

An increasing gain is implemented, but improved back-wall visibility is explicitly withdrawn.




2.2

	

PARTIAL

	

A 2-D section is reported, but neither wall is uniquely localised and the required strike and identifiability comparison remain incomplete.




3.1

	

PARTIAL

	

A 3-D volume is reported, but the imaging domain differs from the specified domain.




3.2

	

PARTIAL

	

The 27-shot reconstruction is performed, but neither the cylinder nor the shovel receives a position.

None qualifies as DODGED: every sub-problem receives substantive treatment, even where the required output is missing.

2. Summary-to-body numerical audit

MATCH means the body reports the same statistic; it does not establish independent correctness. The Summary does not explicitly cite the underlying artefacts.

Summary claim

	

Audit




64 channels, 1 Tx, 63 Rx, 8×16 array

	

MATCH — §5.1.




3 packets, 8×16000 samples, 48000 samples, 4 GHz, 12 periods, 1 µs

	

PARTIAL MATCH — §5.1; metal-plate files have variable packet counts (§8.4); A2 incorrectly gives 4000 samples/packet.




Period correlation 0.99996

	

MATCH — §5.1, but measured on one representative channel/group.




Digital 0.3–1.7 GHz; physical 2.3–3.7 GHz

	

MATCH — §5.2.




Tx 27; RMS 26.5 versus 11000

	

MATCH — §5.1.




Reference channel 36

	

MATCH — §6.1.




26.7 ps, 0.15 dB repeatability

	

MATCH — §6.2, although Table 3 ambiguously defines the delay statistic as across channels.




Slope 1.04 versus 1.00

	

MATCH — §6.2.




Coherence 0.276→0.508; gain 25.6→31.1 dB; ceiling 36.0 dB

	

MATCH — Table 3, but the stated formula gives approximately 24.8→30.1 dB from those coherence values.




Suppression 0.555→0.359

	

MISSING — neither amplitude appears in the body.




Suppression 3.8 dB

	

OUTDATED — §7 replaces this with 8.0 dB over twenty groups.




Echo kept at −9.3 dB

	

DEFINITION MISMATCH — −9.3 dB is relative echo strength; preservation is measured as −0.28 dB in §7.




20 wall distances, 42–121 cm; 0.68 cm RMSE; correlation 0.9995

	

MATCH numerically — §8.1, but RMSE is scatter around the fitted regression, not absolute ranging error.




Metal-plate RMSE 1.7 cm

	

MATCH — rounded from 1.74 cm, Table 5.




α=0.79; gain 1.26–5.51 over 0.4–2.6 m

	

MATCH — §9, Table 6.




Peak ratio 1.69→2.81; prediction 1.70

	

MISLEADING — §9 retracts that interpretation, reporting instead 1.69→1.47 under its subsequent check.




Injection 0.50→0.51 m; 1.90→1.91 m; widths 28 and 35–38 cm; +1 cm bias; factor-of-two exclusion

	

MATCH — §10, Table 7; validation is conditional on synthetic inputs.




20 distances; 7 ps; coherence 0.876

	

MATCH — §6.2; only 63 receivers are live, not 64.




Bias −11.38 cm; spread 1.64 cm

	

MATCH — Table 4; subsequent “1.64 lay zero” is corrupted text.




33 shots; 5 cm imaging grid

	

PARTIAL MATCH — 5 cm is established as shot spacing, not imaging-grid spacing.




+6.0–6.9 units over 0.22–0.50 m; nothing beyond 0.55 m

	

MISMATCH — §11.3 reports +2.2–6.9 over 0.25–0.50 m, then zero or negative differences.




27 pairs; A interval 0.23–0.79 m; deletion sensitivity 0.479–0.514 m

	

MATCH — §11.4, but Table 10 gives a competing A position of 0.37–0.41 m.




1.23 m ridge; 4.9, 8.1, 3.6 dB

	

MATCH — §11.4; Table 9 instead gives 8.0 dB.




Coherences 0.20, 0.10 versus 0.876

	

MATCH — §11.6.




63-channel 3-D; 1.26±0.04 and 1.70±0.12 m

	

MATCH — Table 14, but spreads are IQRs, not symmetric uncertainty bounds.




Metal features 1.87 and 1.60–1.65 m

	

MATCH — §12.2.




Injected 60 cm; recovered 60.0±8.1 cm

	

MATCH — §12.2; does not exclude all real-data operator defects (§10).




Height ±20 cm

	

Numerically present in §12, but contradicted by the reported full-grid height ambiguity.

3. Figure and table audit

Numbering: All caption numbers are consecutive: Figures 1–11, Tables 1–17 and A1–A3.

Uncited figures: 4, 5, 6, 7, 8.

Uncited tables: 1, 2, 4, 5, 6, 8, 12, 13, 14, 15, 16, A1. Table A2 is cited only outside the numbered body.

Incorrect citations: §9 calls Figures 9–10 the 2-D sections; these are Figure 8. §12.1 calls Figure 11 the 3-D projections; these are Figure 9. §§11.2 and 14.3 incorrectly cite Table 7 instead of Table 8.

Narrative order: Figure 2 precedes Figure 1 in first citation; Figure 11 precedes Figures 9–10. Table 10 is cited before Table 3. Calibration Figures 3–4 belong in §6.

Missing sections: §8.7, §14.5 and §14.6.

4. Template compliance

Requirement

	

Status




Chinese pledge

	

Present; names, IDs and signatures incomplete.




Control Sheet

	

All required fields present.




Summary Sheet

	

Correct heading and title; pagination unverifiable.




Contents

	

Empty.




Numbered body

	

Present.




Template section names

	

Listed names present; Strengths and Weaknesses nested under Conclusion; References unnumbered.




References

	

Present; no corresponding in-text bibliographic citations.

5. Three cheapest improvements

Reconcile numerical claims (45 minutes). Correct Summary discrepancies, Table A3's reference gain (−15.31 versus 0 dB), Table 2's obsolete metal-ranging failure and Tables 8/14's rejected B identifications.

Repair numbering and template (45 minutes). Populate Contents and pledge; fix every missing or incorrect cross-reference, corrupted caption and section reference.

Add a seven-problem answer table (30 minutes). State final results and unresolved outputs explicitly. Disclose the §12.1 domain discrepancy: y=20–260 instead of 0–250 cm; z=25–80 instead of 20–80 cm. Remove unsupported position and uncertainty claims without inventing replacements.