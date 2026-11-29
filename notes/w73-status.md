# W73 状态（18:40–）

## A：自制排版器三处缺陷（已完成，作为保险）
1. `front_page()` 行距 `sz*(gap/10.0)/72` → `sz*gap/72`（原来 11pt 字只有 1.6pt 行距）。
2. `table()` 单元格基线由"贴行底"`y - fs*0.30/72` 改为"行内居中"`y - rh*0.62`，横线仍在精确行边界。
3. 出图 dpi 150→300（`paper_figs.py`/`r6_calplots.py`/`r8_fig.py`），11 张图全部重生成。
几何自查（`code/r18_geom.py`、`r19_rules.py` → `notes/geom-audit.json`、`rule-audit.json`）：
- 相邻基线间距 < 0.85×字号：**0**（13729 条基线 / 33 页）
- 横线落进某行 [-0.25fs, +0.72fs] 带内：**0 / 42 条横线**
A 版 PDF：`paper/MCM2027_A.pdf`，正文 p5–p29 = 25 页，总 33 页；缺字 0 / LastResort 0 / Type3 0。
（顺手修掉封面行距修正后摘要被挤到两页的问题：Summary Sheet 那页 gap 1.15。）

## B：GPT 沙箱 XeLaTeX（主交付，已拿到 PDF）
- 桥的三处障碍逐个排掉：① `#prompt-textarea` 早就不存在，真实输入框是 `div.ProseMirror` 且有 2 个（一个隐藏），
  `code/gpt_attach.py` 改为取可见那个；② 一次挂 15 个附件会把 composer 卡死，重试还会叠加到 170 个 chip，
  必须新开会话、一次挂齐；③ **`paper-text.txt`（91 KB）稳定传不上去**，拆成 4 份 25/15/30/20 KB 后全部成功。
- GPT 交付：`paper/MCM2027_A_latex.pdf`，2.79 MB，**33 页**，字体 20/20 嵌入，无 Type3、无 LastResort。
- 独立验证（`code/r20_pdftext.py`，自己写 ToUnicode 解码器）：
  p1 承诺书（中文正常）、p2 控制页、p3 Summary Sheet+标题+摘要、p4 目录（带页码）、
  **p5 起 "1. Introduction"、p29 止（=25 页正文）**、p30 References、p31 AI、p32–33 附录。
  30 条关键数字全部在 PDF 文本中命中。
- 唯一已知瑕疵：Table A3 表头 `τ_i` 被写成字面 `\034`（p32），已发回让 GPT 修并重编译。

## 交付
- 主：`paper/MCM2027_A_latex.pdf`（XeLaTeX）
- 备：`paper/MCM2027_A.pdf` + `paper/MCM2027_A.docx`（自制排版器，A 已修）
