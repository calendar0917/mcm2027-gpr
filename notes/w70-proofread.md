# W70/W71 校对轮（72 条三分）

真问题 **48** 条，GPT 误读 **20** 条，超范围/模板 **4** 条。

## 改掉的类别（举例）
- 交叉引用错节号（12 处）：§6 里写成"Section 3"、§5.2 的 §11.1、§8.2 的 §5.2、§12.1 的 §8、§11.6 的 §3、
  Appendix 的 §2 等 → 全部改为正确节号；"shallow-hyperbola operator of Section 6"→§8。
- 算术/单位（9 处）：(1.27/0.635)^0.79 由 1.70→1.73；"within 0.5 cm"→"differ by 0.7 cm"；
  "0.09 ns four times smaller"→"about eleven times"；"7 ps three orders"→"2.2 orders"；
  1.026→1.016；K=B/T_p 由 1.4 MHz/µs→1.4 GHz/µs。
- 口径矛盾（11 处）：删掉"0.76 ns + 1 cm 加和为 11.4 cm"的闭合论证，改为"两个量不同、不主张可加"；
  一致增益带由"0.1-0.8 dB 全三带"改为"底 -0.47…+0.84、峰 -1.21…-0.03 dB"；
  1.75→1.47 与 1.69 统一；"spread 1.6-2.2"→"1.64-3.49 across four variants"；8.0→8.1 dB。
- 事实错误（10 处）：64 通道→63 路（4 处）；增益范围排除死道 -15.31…+15.48；时延 -0.49…+1.76 ns；
  K 集合补 \setminus{27}；空场由"range-varying standoff"改为"fixed array without a target"；
  "the wall is -6.9 units stronger"→"6.9 units stronger"；"detected limit"→"detection limit"。
- 术语/标签（8 处）：width 由"−3 dB at half of the peak"改为"half amplitude（−6 dB amplitude）"；
  "shoulder of B"→"shoulder of the scene-independent ridge"；B 的 strike 改为"ridge 的 apparent strike"；
  "Three retracted"→"Four retracted"；"eight figures"→"Figures 1–11"；AI 报告与 Table A1 口径统一。

## 判为误读（未改）
- #1 承诺书"2026年美国赛"：组委会模板原文，按指示只报告不改。
- #5 相干增益公式：正文已显式说明"逐组计算后平均，故不等于用均值 Γ 代入公式"，并给出 24.8/30.1 作对照。
- #12/#13 "three batches/1 cm steps"：已在此前轮次改为 five batches 与 "20 standoffs spanning"。
- #50 "Table 10 是 2.2 的答案"：已改为 partial 表述并在 Table 18 写明缺失项。
- 其余 15 条（#18/#20/#26/#35 后半/#41/#44/#47 前半/#52/#55/#57/#58/#60/#61/#67/#70）：
  引用文本在新版已不存在或已改，或属"建议加强"，非校对项。

## 验收
正文 25 页；缺字形 0、LastResort 0、Type3 0；引用检查 32/32；数值审计 24/24。
