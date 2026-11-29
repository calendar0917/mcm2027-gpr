1. Verdicts on the seven sub-problems

1.1 — ANSWERED: Complex amplitude, phase and delay corrections are specified, with band-response and before/after plots identified in Figures 2–4.

1.2 — ANSWERED: Direct-wave suppression and target-echo preservation are quantified across twenty wall groups, although the template definition is inconsistent.

1.3 — ANSWERED: Both wall and metal-plate ranging results are provided, although wall regression residuals must be distinguished from absolute ranging errors.

2.1 — PARTIAL: An increasing depth-dependent gain is implemented, but its intended improvement in back-wall visibility is not demonstrated.

2.2 — PARTIAL: A two-dimensional section is produced, but A is ambiguously located, B is undetected, neither wall has a defensible strike estimate, and gain-assisted identification is unverified.

3.1 — PARTIAL: Three-dimensional imaging is reported, but the computed volume excludes two margins of the required domain.

3.2 — PARTIAL: Three-dimensional metal-scene imaging and detection tests are performed, but neither the cylinder nor the shovel receives the requested coordinates.

2. Summary-to-body numerical audit

MATCH means the value and measurement are identifiable in the supplied body; underlying scripts and JSON files have not been inspected.

Summary claim

	

Audit




64 channels, 1 Tx, 63 Rx, 8 × 16 array

	

MATCH — §5.1.




3 packets, 8 × 16000 samples, 48000 samples, 4 GHz, twelve 1 µs periods

	

CONDITIONAL — §5.1; §8.4 reports exceptions with 2–4 packets.




Period correlation 0.99996

	

MATCH — §5.1, but measured on one representative channel/group.




Digital 0.3–1.7 GHz, physical 2.3–3.7 GHz, second Nyquist zone

	

MATCH — §5.2.




Tx 27; RMS 26.5 versus 11000

	

MATCH — §5.1.




Reference 36; 26.7 ps; 0.15 dB

	

MATCH — §6.2/Table 3; delay-standard-deviation population is ambiguously labelled.




Geometric slope 1.04 versus 1.00

	

MATCH — §6.2.




Coherence 0.276→0.508; gain 25.6→31.1 dB; ceiling 36.0 dB

	

Numerical match — Table 3. Group-averaging explanation is absent from the body and needs reconciliation with the stated logarithmic formula.




0.877→0.348; 8.0 dB; −0.28 dB; SCR 0.71→1.76; +7.8 dB; twenty groups

	

MATCH — §7, but same-shot versus empty-field projection is inconsistently described.




Twenty walls, 42–121 cm; 0.68 cm RMSE; 0.9995 correlation

	

Numbers match §8.1, but RMSE measures regression residuals, not absolute ranging error.




Metal plate 1.7 cm RMSE

	

MATCH — Table 5, rounded from 1.74.




α = 0.79; factors 1.26–5.51 at 0.4–2.6 m

	

MATCH — Table 6.




1.75→1.47, predicted 1.73

	

MISMATCH — 1.75 appears nowhere in the body. §9 gives 1.69→1.47.




Naive ratio 1.69→2.81

	

Numbers match Table 6; front/back versus back/front definitions conflict.




Injection 0.50→0.51 m; 1.90→1.91 m; widths 28 and 35–38 cm

	

MATCH — §10/Table 7. Injection establishes +1 cm bias, not its exclusion.




7 ps; 0.876 coherence

	

MATCH — §6.2; applies to 63 live receivers, not 64.




−11.38 cm; 1.64 cm; 0.76 ns

	

MATCH — §8.2/Table 4. Physical origin is unresolved according to §10.




33 shots; 5 cm spacing

	

MATCH — §11.1.




5 cm depth grid

	

UNSUPPORTED as the imaging-grid specification; Table 11 instead states 5 mm.




+2.2–6.9 units at 0.25–0.50 m; direct wave = 1

	

MATCH — §11.3. Beyond 0.55 m the differential becomes negative, not simply zero.




27 pairs; 0.23–0.79 m; 0.479–0.514 m

	

MATCH — §11.4. Table 11 mislabels the narrower sensitivity interval.




1.23 m ridge; 4.9, 8.1, 3.6 dB

	

MATCH — §11.4; Table 9 instead gives 8.0 dB for empty field and 1.27 m for the wall ridge.




Coherences 0.20, 0.10, 0.876

	

MATCH — §11.6.




1.26 ± 0.04 m; 1.70 ± 0.12 m

	

Numbers match Table 14, but spreads are IQRs, not symmetric uncertainties.




Metal features 1.87 and 1.60–1.65 m

	

MATCH — §12.2.




Injected 60 cm; recovered 60.0 ± 8.1 cm

	

MATCH — §12.2; does not establish that real-scene failure is exclusively physical.




Height uncertainty ±20 cm

	

Appears in §12.1, contradicted by §12.2's unresolved height across the full grid.

3. Figure and table audit

Consecutive numbering: Figures 1–11, Tables 1–17 and A1–A3 are all present as captions, without numbering gaps.

Figure citations: All eleven are cited. First-citation order is 2, 1, 4, 3, 5, 11, 10, 8, 6, 7, 9.

Misplaced figures: Figures 3–4 belong in §6; Figure 11 belongs in §9. Figure 10 is incorrectly described in §9 as a gain-related section.

Table citations: Table 16 lacks an explicit textual citation. A1 and A2 are cited only in the AI Use Report, not the numbered body. A3 is cited correctly.

Incorrect table references: §11.2 and §14.3 cite Table 7 instead of Table 8; §11.4 cites Table 9 instead of Table 10. Table 10 is prematurely referenced in §3.

Malformed tables: Tables 12, 13 and 17 contain truncated captions, rows or headers.

Missing section: §14.5, containing the claimed counter-model, does not exist.

Actual graphical contents cannot be verified from captions alone.

4. Template compliance

Chinese pledge: Present; problem, team and date correct. Names, IDs and signatures missing.

Control Sheet: All required fields present.

Summary Sheet: Required heading, title and summary present. One-page compliance unverifiable.

Contents: Heading only; entries and page numbers missing.

Numbered structure: Present. Introduction, Definitions, Assumptions, Symbols, Data Collection and Processing, and Conclusion match. Strengths and Weaknesses is subordinate to Conclusion rather than standalone.

References: Present but unnumbered; no corresponding numbered literature citations in the body.

5. Three cheapest improvements

Numerical consistency pass (40 minutes): Correct 1.75, grid spacing, IQR notation, gain-ratio direction and unsupported ±6 cm uncertainty in Table 17.

Consolidate final answers (30 minutes): Explicitly distinguish feature positions from target positions, remove B's purported wall strike, and state the missing imaging margins and unresolved coordinates.

Structural repair (50 minutes): Populate Contents, complete pledge fields, reorder figures, repair cross-references and corrupted text, and remove references to the undocumented counter-model.