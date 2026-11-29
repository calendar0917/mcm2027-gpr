# W28 轮（GPT 第三轮，冻结判定）

**第三轮判定：6 ANSWERED / 1 PARTIAL**（1.1/1.2/1.3/2.2/3.1/3.2 ANSWERED；2.1 PARTIAL，
评委明说"这是实验局限不是写作缺陷，诚实限定不能替代验证"）。**结论：FREEZE AFTER MINOR EDIT。**

**两处必改措辞（已改）**
1. 0.479–0.514 m 不能叫"localisation uncertainty"——它是**孔径删除下的峰位灵敏度**。
   正文（§11.4）已改为逐句区分：0.479–0.514 m = peak-position sensitivity to aperture deletion；
   0.23–0.79 m = 定位含糊度（argmax 集），且**摘要只印 0.23–0.79 m**，措辞为
   "not uniquely localised … conditional argmax set spanning 0.23–0.79 m, without statistically calibrated coverage"。
2. "+3.3 dB 是真实金属能量超出"→ 改为"**observed +3.3 dB excess** in the metal-minus-wall differential"，
   归因为展宽散射仍是推测。

**评委其他确认**：q.95 = 0.239×峰值 ⇒ 纳入阈值 52 % 峰值幅度（已写进正文）；2000 次 bootstrap 不能替代
独立实验信息；两组区间测量的是不同东西，不得当作同一个不确定度的两个估计。

**未解项（结构性，不再投入）**：2.1 缺少"同一标定反射体、多个已知深度、穿同一面墙、配对无目标测量"
这一配置，本数据集没有；−11.4 cm 零点物理来源未解释；3.2 无坐标（单一零实现无法给虚警率标定）。
