# 采用情况比对表 — 我们的稿子 vs 他的 `AbsIntro.docx` / Overleaf 版本

图例：✅ 原文采用 ｜ 🟡 采用并修改（改动处均为与测量结果冲突的句子）｜ ❌ 未采用（数据版本 / 事实 / 格式限制）

| 部分 | 他的原文（要点） | 状态 | 我方处理 |
|---|---|---|---|
| Abstract | 开头 "While structure-based small-molecule generation is vital for drug discovery…" | ✅ 采用 | 压缩以符合 150 词上限，现 147 词 |
| Abstract | 两阶段训练描述（~2.4 M ligand EDs；fine-tuning aligns pocket features with the pre-trained ED space） | ✅ 采用 | 采用 |
| Abstract | SMRTNet 基准：highest multi-objective screening retention and reference-ligand recovery among six generators | ✅ 采用 | 采用 |
| Abstract | Clivia 案例句（most frequent scaffold displaced the dye, IC50 3.3 µM） | ✅ 采用 | 采用，压缩措辞 |
| Abstract | KRAS 案例句（bis-benzothiazole, DC50 22.4 µM） | ✅ 采用 | 采用，压缩措辞 |
| Abstract | 结尾 "framework for pocket-conditioned molecular design … computational prioritisation" | ✅ 采用 | 采用 |
| Introduction | 第 1 段：核酸小分子可调节基因表达/剪接/翻译；结构设计远落后于蛋白；生成方法仅针对蛋白口袋；核酸方向偏重预测与筛选 | ✅ 采用 | 逐字采用（引用编号映射到我们的 bib） |
| Introduction | 第 2 段：数据稀缺（738 条）+ 多数方法依赖无核酸对应物的残基特征 | ✅ 采用 | 逐字采用 |
| Introduction | 第 3 段：Bayesian flow-based framework + 两种迁移策略（共享描述符 / 电子密度预训练 + 教师-学生） | ✅ 采用 | 逐字采用（补 BFN 与 ED2Mol 引用） |
| Introduction | 第 4 段：与六个生成模型比较 + 两个案例（Clivia 两个化合物、KRAS 双苯并噻唑） | 🟡 采用并修改 | 逐字采用；仅把 "identified two compounds" 改为 NMR 后的单一 2,4-diarylquinoline（Al-1） |
| Results | "Overview" 小节全文（245 词，三组件 + 预训练/微调） | 🟡 采用并修改 | 结构与小节名采用；"aligns them in the shared feature space" 改为对预测输出的约束（机制准确性） |
| Results | 基准段：37 RNA systems → 27 evaluable；DUD-E 101 targets；每靶 1,000 分子；统一管线 | ✅ 采用 | 原文采用 |
| Results | "consistently outperformed … pose-relaxation RMSD, and SEI" | 🟡 采用并修改 | 改为：docking/QED/LLE/SA 更优，而 RMSD 与 SEI 相近（P = 1.00 / 0.35，与 Table 1 一致）；段落其余采用 |
| Results | DUD-E：3,726 valid molecules across 83 targets vs MolCRAFT 2,361 / 64 | ✅ 采用 | 原文采用 |
| Results | ECFP4-TS 定义 + "higher target recovery than every protein-trained baseline" | ✅ 采用 | 原文采用 |
| Results | "confirming the robustness … against potential data leakage" | 🟡 采用并修改 | 改为 "tested the robustness of recovery to it"；紧随其后的审计段（0.68→0.24、0.218→0.053）原文采用 |
| Results | 化学重叠审计段：fine-tuning 匹配影响可忽略；预训练相似活性剔除后大幅下降；−0.198 / −0.099 / −0.014 | ✅ 采用 | 原文采用 |
| Results | 筛选级联段：239 / 17 of 27、0.68% of 35,358、19 / 2 与 13 / 4、5,671 / 24,270 scaffolds、8.1× / 2.9× | ✅ 采用 | 原文采用 |
| Results | Ablation 小节（四配置阶梯、−6.559 → −7.456、48.5% strain、7→11→100→239） | ✅ 采用 | 该段原本双方共用；小节名改用其命名 |
| Discussion | D1：数据稀缺 + 两条知识迁移策略 | ✅ 采用 | 原文采用 |
| Discussion | D2：消融揭示结构先验作用于不同质量维度 | ✅ 采用 | 原文采用 |
| Discussion | D3：两个基准上的表现与 239/17/27 | ✅ 采用 | 原文采用 |
| Discussion | D4：化学重叠分析界定提升范围（0.218→0.053；scaffold 优势在等量库消失） | ✅ 采用 | 原文采用 |
| Discussion | D5：两个案例（Clivia 组合库 → 两个化合物 3.3 / 3.2 µM） | 🟡 采用并修改 | 框架采用；案例按 NMR 后版本改写：单一 2,4-diarylquinoline（Al-1）3.29 µM、43.4% / 34.9% Mock，KRAS 增加 qPCR |
| Discussion | D6：局限（数据小、刚性受体、未含柔性/溶剂/离子） | ✅ 采用 | 原文采用 |
| Figure 1 caption | 四组标注（Data preparation / Unified physicochemical representation / Auxiliary alignment objectives / De novo generation and screening） | ✅ 采用 | 结构采用；保留 356/382 与 457/274/7 拆分 |
| Other | 摘要 172 词 | ❌ 未采用 | 格式上限：NMI ≤150 词，现 147 词 |
| Other | `\cite{mysinger2012directory}` | ❌ 未采用 | 该 key 不存在，编译失败；用 `dude2012` |
| Other | Fig. 5 图注 "on a logarithmic scale … 100% control level" | ❌ 未采用 | 已改为线性、Mock 归一化（对数轴下三根近零柱不可读） |
| Other | Methods "The final compound concentration varied from 0.0 to 20 µM" | ❌ 未采用 | 两种置换实验范围不同，且 DC50 = 22.4 µM 超出该范围 |
| Other | 旧仓库 URL、占位经费、两位非通讯作者邮箱 | ❌ 未采用 | 已有正确版本 |

**统计：31 项中 23 项原文采用、4 项采用并修改（改动均为与测量结果冲突的句子）、4 项未采用（均为格式/数据版本/事实）；引言四段现已全部采用 docx 原文，仅第 4 段的"两个化合物"按 NMR 后版本改写。**
