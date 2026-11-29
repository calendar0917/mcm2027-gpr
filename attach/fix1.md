The PDF downloaded and I verified it independently: 33 pages, p1 pledge, p2 Control Sheet, p3 Summary Sheet + title + Summary, p4 Contents with page numbers, p5 starts "1. Introduction", p29 ends the body (so exactly 25 body pages), p30 References, p31 AI Use Report, p32-33 Appendix. 20 embedded fonts, no Type3, no LastResort. All 30 critical numbers I checked are present in the extracted text. Good work.

One defect to fix, then recompile and give me the new PDF link:

Table A3 (page 32) has a broken header. The extracted text reads `ch\034i(ns)gi(dB)` where it should read `ch`, `τ_i (ns)`, `g_i (dB)`. In other words the `\tau` in that table header was emitted as the literal characters backslash-0-3-4 instead of a typeset τ. Please fix that header so the τ is a real math glyph, and check no other table header has the same problem (search the .tex for any occurrence of `\034` or any escaped backslash ending up in text mode).

While you are at it, confirm in your reply:
- that Table A3's header now shows τ_i and g_i correctly;
- that inline math in §6.1 (the K_i(f) = g_i exp(-j2πfτ_i) expression) and in §8.2 (τ_i(y)=sqrt(b_i²+4y²)/c) renders with real Greek glyphs and a real square root;
- the new page count and that the body is still exactly 25 pages.

Deliver the recompiled PDF (whole paper) and the page count. Nothing else needs to change.
