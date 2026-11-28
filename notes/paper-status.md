# 论文状态（2026-11-28 11:32）

- 交付：`paper/MCM2027_A.pdf`（24 页）、`paper/MCM2027_A.docx`（同内容）。
- 结构：p1 标题+一页摘要；p2 目录；**正文 p3–p21 = 19 页**（上限 25）；p22 参考文献（12 条）；p23 AI 使用报告；p24 代码附录。
- 字数：正文 9 245 词 + 表格 905 词；12 张表、8 张图。
- 排版：`paper/build_pdf.py`（自写排版引擎，用 Liberation Serif 字体度量，页码与目录由两遍渲染确定）；`paper/build_paper.py`（python-docx 出 docx）；`paper/demath.py`（LaTeX 子集→Unicode，两个渲染器共用）；`paper/render_pdf.py`（两遍渲染 + 写 `paper/toc.json`）。
- 平台限制：`office_convert` 在本机报 "No usable fonts were found"，docx→pdf 不可用，故 PDF 由自写引擎生成（与 docx 同源同一份 `paper/content.py`）。

## 图清单（figures/ → 论文图号 → 数据来源）
1. `fig1_resolution.png` → Figure 1 压缩脉冲 −3 dB = 4 样点 → `scratch/q25_z20.npy`
2. `fig2_calibration.png` → Figure 2 通道时延/增益/相干度/相干增益 → `notes/q1-numbers.json`, `q1-selfcheck.json`
3. `fig3_ranging.png` → Figure 3 20 组测距 → `notes/q25-rmse.json`
4. `fig5_injection.png` → Figure 4 注入自检 → `notes/q25-inject.json`
5. `fig7_scene_diff.png` → Figure 5 三场景剖面 + 墙−金属差分 → `notes/q25-scene.json`
6. `fig6_xoy_sections.png` → Figure 6 两张 xOy 剖面 → `notes/q25-maps.json`
7. `fig4_wall_profile_gain.png` → Figure 7 墙剖面峰表 + Q2.1 增益曲线 → `notes/q25-scene.json`, `q21-gaincheck.json`
8. `fig8_volume.png` → Figure 8 三维体切片 → `notes/q25-vol3d.json`
