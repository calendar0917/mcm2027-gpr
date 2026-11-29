The previous message was missing attachments: the authoritative paper-text.txt and five of the eleven figures did not arrive. They are attached to THIS message. Please redo the full task now with the complete set.

Complete set now available:
- paper-text.txt (the authoritative full text of the paper)
- figmap.txt
- task-zh.tex, control-sheet.txt
- fig1_resolution.png, fig2_calibration.png, fig9_calresponse.png, fig10_beforeafter.png, fig3_ranging.png, fig5_injection.png, fig7_scene_diff.png, fig6_xoy_sections.png, fig11_3d_orthogonal.png, fig8_volume.png, fig4_wall_profile_gain.png (all eleven)

Deliver, in this order:
(a) the complete compilable .tex project (one code block per file), with every number and sentence of paper-text.txt preserved verbatim;
(b) an actual compiled PDF of the WHOLE paper (front matter + 25-page body p5-p29 + references + AI use report + appendix, ~33 pages), not just front matter;
(c) the figure-to-number mapping you used.

Notes from your last run that I want kept: XeLaTeX + xeCJK with Noto Serif CJK SC worked, 0 overfull hboxes, 0 missing characters, all fonts embedded, panel letters added to Figures 3 and 4. Keep all of that and extend it to the full document.

Two corrections:
1. In task-zh.tex the first line is a comment that begins with '%'; do not typeset it. Drop that first line.
2. Tables must use booktabs/longtable with a repeating header and no rule crossing a data line; never squeeze cell text to 5-6 pt.

If the whole-document compile fails on something you cannot fix in two attempts, deliver the .tex project and say exactly what failed.
