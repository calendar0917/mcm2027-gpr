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

## 字体修复（2026-11-28 11:52，审稿人指出 PDF 上下标为方块）
- 根因：`demath.py` 把 `^`/`_` 翻成 U+2070–209F Unicode 上下标，Liberation Serif 无此码位 → matplotlib 回退
  `LastResortHE-Regular` Type3，渲染成方块。
- 修法：① 上下标改为**排版级**（小字号 0.70、基线 −0.16em / +0.38em），不再使用任何 Unicode 上下标码位；
  ② `build_pdf.py` 增加**逐字符字体回退链** Liberation Serif → DejaVu Sans（`pick()`/`has_glyph()`）；
  ③ `matplotlib.rcParams['pdf.fonttype'] = 42`，嵌 TrueType 子集，文本可复制可检索；
  ④ `build_paper.py` 的 DOCX 侧用 Word 原生 `run.font.subscript/superscript`（93 下标 + 17 上标 run，
  全篇 0 个 U+2070–209F 字符）。
- 验收（`paper/verify.py` → `notes/paper-verify.json`，脚本给出、非肉眼）：
  - PDF 内 `LastResort` 出现 **0** 次；`/Subtype /Type3` **0** 次；`/FontFile2` 5 个（TrueType 已嵌）。
  - 全篇 104 个不同字符：103 个在 Liberation Serif charmap 内，1 个（`∈`）走 DejaVu Sans 回退，**缺字 0**。
  - 页数：总 24 页，**正文 19 页**（p3–p21），仍在 25 页内。

## W21 修订（2026-11-28 13:2x）
- **跨 shot 相干增益**（`code/q26_cohgain.py` → `notes/q26-cohgain.json`）：A 0.36–0.51 m 底 2.20→2.42（+0.84 dB）、
  峰 3.52→3.17（−0.90）、net −1.74 dB；B 1.15–1.35 m 底 4.37→4.42（+0.10）、峰 6.23→6.20（−0.03）、net −0.13；
  对照 0.28–0.32 m 底 3.37→3.20（−0.47）、峰 4.06→3.53（−1.21）、net −0.74。phasor 0.92–1.00。
  **零结果**：三带相同，因为平面迁移对台位平移不变，逐 shot 完全确定，没有可平均的随机分量。
- 判据自身对照（`code/q26_cohgain2.py` → `notes/q26-cohgain-ctrl.json`）：同相注入 1.90 m 平面峰增益 0.0 dB；
  逐 shot 随机相位则 −18.9 dB。判据有分辨力，数据没有随机分量。
- **波前曲率检验**（`code/q27_curv.py` → `notes/q27-curv.json`）：共用 lag 窗，A/B 带通道间相干度仅 0.20/0.10
  （已知距离真回波 0.876），峰锁定 0.01±0.01 样点 → 曲率不可测，斜率的 −0.03 ns/m² 是锁定伪像，不用。
- **B 降级为候选**：Table 8 加 status 列；新增 §11.6 两参数反例 P_W = g·P_M + Q_A（g=0.59，Q_A 定于 0.30 m），
  复现两个差分到 0.4 dB，但复现不了 40 % 展宽与 1 个样点位移 —— 这两项是 B 的全部证据。
- **金属段重写**：撤 13.6°/1.98 m/x 局域目标，改成"未分辨横向局域金属目标"；保留 1.87 与 1.60–1.65 两个窄特征、
  台位正对照 60.0±8.1 cm / 斜率 0.058 / 截距 56.2、负对照 95 cm（≥35 cm）。§11.5 记录 13.6° 撤回。
- GPT 第四轮（`lanes/gpt-w21.md` → `notes/gpt-w21.json`、`notes/gpt-w21-reply.md`，conversation
  `6b0a567a-ea30-83e8-b496-fdaba2d33510`）：建议用双基地时延曲率 dτ/db²=1/(4cY) 判真墙 —— 已实现并给出零结果；
  (c) 明确"不能排除两参数反例"，与我们的处理一致。
- 版面：总 25 页，**正文 20 页**（p3–p22），缺字 0，LastResort/Type3 = 0。

## W22 收尾（定稿）
- 新增 §8.4 证据分级表 **Table 9**（A/B 各依赖哪几条、证据类型、数值与误差），正文表号顺延：
  T10 跨 shot 相干、T11 三维体、T12 误差预算；图 1–8 不变。
- 摘要、§8.4、结论都加了同一句限定：A/B 两带的通道间相干度 0.20 / 0.10，对比附件2 已知墙面 0.876，
  所以两条都不是干净平面回波，位置是估计值。
- A 与 B 的差别写实：A 靠"墙−金属差分 + 离纹波齿 0.277 m + 显著度 7.8 dB"，B 靠"差分 + 展宽"，但 B 落在齿上（0.005 m）。
- 新增 `code/q28_derived.py` → `notes/paper-derived.json`：相干度均值 0.276/0.508、相干增益 25.62/31.12、
  纹波齿 0.6375/1.275/1.9125/2.55、反例 g=0.591、Q_A=10.58、预测脊高 9.41。
- 数字可追溯自查：350 个数字 token，15 个非逐字命中，全部是四舍五入（0.020/3.52/5.03/5.51/10.51/14.80）、
  文献年份页码、2027、16000，均有来源。
- 版面：总 26 页，**正文 21 页**（p3–p23）；缺字 0；LastResort/Type3 = 0。

## W57 返工（2026-11-29）
- 按 `论文核验报告.md` + GPT 裁定重做。模板页补齐：承诺书（A 题 / H095 / 姓名学号占位符 / 2026-12-4）、
  Control Sheet（T1-T4/F1-F4）、Summary Sheet；章节按模板重排为 Introduction / Definitions / Assumptions /
  Symbols / Data Collection and Processing / … / Conclusion / Strengths and Weaknesses / References。
- P0：数据模型 8×16000 / 48000 点 / 12 周期；解析参考匹配滤波（250:1、0.70、3-4 样点）；A 降级为
  "未唯一定位"（0.37-0.41 m 单一瓣，0.30-0.47 无第二极大，`notes/r7-Afaces.json`）；B "未探测到"
  （空场显著度 8.1 dB > 墙 3.6 dB）；精度降到 5 mm 网格；公式集合 {0..63}；LFM/FMCW；AI 报告口径统一；
  0 字节文件剔除说明。
- P1 正结果：金属板 20 组 RMSE **1.74 cm**、相关 0.9973、去偏 1.08 cm（`notes/r3-metal-range.json`）；
  12 周期相干峰增益实测 **0 dB**（周期本已相干到 1e-4），未写 +10.8 dB 的虚言。
- 3.2 相干算子：注入自测 4 点全 0 cm 误差、真实记录注入精确恢复；真实数据仍无局域目标，诊断数字
  （通道幅度比 69.3、max-over-channels 1.54、台位斜率 -0.63/+0.08/-0.60）在 `notes/r4-metal-image.json`。
- 1.1 交付：`fig9_calresponse.png`（63 路幅相曲线）、`fig10_beforeafter.png`（ch36 校准前后波形/频谱）、
  附录 Table A3（63 行校正量表，`notes/r6-caltable.json`）。
- 版面：总 33 页，**正文 24 页**（p5-p28）；图 1-10、表 1-14 + A1-A4 编号连续；缺字 0、LastResort/Type3 = 0。

## W58 评委审稿返工（2026-11-29）
- **动作 1 统一深度坐标表**：新增 Table 11，把 2.2 与 3.1 的每个特征写成 原始深度 / 零点校正 / 校正后 /
  空场显著度 / 墙场景显著度 / 判定。矛盾解清：3.1 的 1.26 m 带 = 2.2 的 1.23 m 脊（不同估计器，非独立证据），
  1.70 m 带 = 同一背景脊的肩（IQR 0.12 m），两者都不是墙（`notes/r10-coords.json`）。
- **动作 2 三维结果**：新增 Figure 9（XY/XZ/YZ 正交投影，两个场景同一 40 dB 标尺）+ Table 13（检测判据）。
  金属场景四个候选位的局部对比度 0.80/1.38/1.37/0.99 dB，墙对照 0.69/1.80/1.83/1.38 dB —— 无差别；
  定量下限：本算子下目标需 > 约 2 dB 局部对比度才可分。金属柱与铲**分开写**、均判"未定位"。
- **动作 3 验证指标**：1.2 二十组重算 —— 直达波 0.877→0.348（**−8.0 dB**）、墙回波 0.625→0.605（**−0.28 dB**）、
  信杂比 0.71→1.76（**+7.8 dB**），首次给出"抑制不伤目标"的对照；旧的 3.8 dB 是单组窄窗口径，已替换。
  2.1 —— 两种定义都算：固定峰原始比 1.69→（除以增益）1.47，对预测 1.73；表观升到 2.81 是峰位 1.30→1.35 的
  选峰伪像（`notes/r9-verify.json`），改写成"增益律行为正确、先前提升是伪像"。
- **精度口径**：全文区分 5 mm 搜索网格 / 约 1 格点经验散布 / 11.4 cm 系统偏置（偏置不是误差棒）。
- **+1 cm vs −11.4 cm**：明确写"注入实验不经过真实电缆与触发，无法证明真实失败源于场景"，零点只作经验校正，
  物理来源标为**未解释**。
- 版面：总 33 页，**正文 25 页**（p5–p29）；图 1–11、表 1–16 + A1–A3 连续且全部被引用；缺字 0、
  LastResort/Type3 = 0。
