# LaTeX 交付版（XeLaTeX，GPT 沙箱编译）

- `MCM2027_A_latex.pdf` — **最终交付版**，33 页。由网页 GPT 在其沙箱内用 XeLaTeX + xeCJK
  （Noto Serif CJK SC）编译，本地下载后独立验证。
- `MCM2027_A_latex_prev.pdf` — 同一构建的前一版（Table A3 表头把 τ_i 印成字面 `\034`，
  已由 GPT 修正后重编译，此版仅留作对照）。
- `page-text.json` — 从最终 PDF 逐页提取的文本（自写 ToUnicode 解码器 `code/r20_pdftext.py`
  生成），用于核对内容未丢。

## 本地独立验证结果
| 项 | 值 |
|---|---|
| 总页数 | 33 |
| 正文范围 | p5 “1. Introduction” — p29 “15.1 Strengths and weaknesses”，**25 页** |
| 前置页 | p1 承诺书（中文正常）、p2 Control Sheet、p3 Summary Sheet+标题+摘要、p4 目录（带页码） |
| 后置 | p30 References、p31 AI Use Report、p32–33 Appendix |
| 字体 | 全部嵌入（/FontFile 8 个对象族，含 CMMI/CMR/CMSY 数学字体），无 Type3、无 LastResort |
| 缺字 | 0（`\034` 字面串已在最终版归零） |
| 关键数字 | 30/30 在 PDF 文本中命中（见 `notes/w73-status.md`） |

注：希腊字母（τ、α、Γ 等）由 CMMI 字体渲染，该字体无 ToUnicode 映射，因此从 PDF 抽文本时
看不到希腊字母，属提取限制，PDF 显示正常（已在 p32 表头 `τ_i (ns)` 抽查确认）。

## 生成方式
网页 GPT 沙箱内执行两遍 `xelatex -interaction=nonstopmode -halt-on-error main.tex`。
`.tex` 源码由 GPT 提供但未随 PDF 一并取回（ZIP 链接在后续会话中已不可用）。
