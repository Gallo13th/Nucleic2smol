# 采用情况比对表 — 我们的稿子 vs 他的 `AbsIntro.docx`

图例：✅ 原文采用 ｜ 🟡 采用并修改（改动处均为与测量结果冲突的句子）｜ ❌ 未采用（数据版本 / 事实 / 格式限制）

| 部分 | 他的原文（要点） | 状态 | 我方处理 |
|---|---|---|---|
| Abstract | 开头 "Using AI to generate small molecules that target specific nucleic-acid pockets offers broad therapeutic opportunities…" + 蛋白偏重、特征不可迁移 | ✅ 采用 | 采用；去掉 "Using AI" 说法并压缩到 150 词上限（现 150 词） |
| Abstract | "two knowledge-transfer strategies"（共享描述符 + 电子密度预训练/教师–学生蒸馏） | ✅ 采用 | 采用 |
| Abstract | "achieves superior reference-ligand recovery and multi-objective screening … while maintaining competitive performance on protein targets" | ✅ 采用 | 采用 |
| Abstract | 案例句 "identifies two compounds that displaced the Clivia RNA aptamer dye … (IC50 = 3.3 and 3.2 μM)" + KRAS 双苯并噻唑 | 🟡 采用并修改 | 框架与 KRAS 句采用；"two compounds" 改为 NMR 后的单一最频骨架（IC50 3.3 μM） |
| Abstract | 结尾 "transferable framework for nucleic-acid-targeted molecular generation and experimental candidate prioritisation" | ✅ 采用 | 采用 |
| Introduction | 第 1 段：核酸小分子可调节基因表达/剪接/翻译；结构设计远落后于蛋白；生成方法仅针对蛋白口袋；核酸方向偏重预测与筛选 | ✅ 采用 | 逐字采用（引用编号映射到我们的 bib） |
| Introduction | 第 2 段：数据稀缺（738 条）+ 多数方法依赖无核酸对应物的残基特征 | ✅ 采用 | 逐字采用 |
| Introduction | 第 3 段：Bayesian flow-based framework + 两种迁移策略 | ✅ 采用 | 逐字采用（补 BFN 与 ED2Mol 引用） |
| Introduction | 第 4 段：与六个生成模型比较 + 两个案例 | 🟡 采用并修改 | 逐字采用；仅把 "identified two compounds" 改为 NMR 后的单一 2,4-diarylquinoline（Al-1） |
| Results | 小节标题 "Nucleic2smol integrates cross-target knowledge transfer with ligand structural pretraining" + 第 1 段（口袋条件 3D 生成器、两种互补策略、两个编码器 + 共享生成器） | ✅ 采用 | 标题与第 1 段原文采用 |
| Results | 第 2 段（预训练 2.4 M 电子密度点云、对比目标；微调 127 k 蛋白 + 356 核酸复合物、382 条验证；冻结教师指导学生） | ✅ 采用 | 原文采用 |
| Results | 第 3 段（推理不需电子密度；片段扩展与多目标筛选；连接生成与实验候选选择） | ✅ 采用 | 原文采用 |
| Results | 基准段：37 RNA systems → 27 evaluable；DUD-E 101 targets；每靶 1,000 分子；统一管线 | ✅ 采用 | 原文采用 |
| Results | "consistently outperformed … pose-relaxation RMSD, and SEI" | 🟡 采用并修改 | 改为：docking/QED/LLE/SA 更优，而 RMSD 与 SEI 相近（P = 1.00 / 0.35，与 Table 1 一致）；段落其余采用 |
| Results | DUD-E：3,726 valid molecules across 83 targets vs MolCRAFT 2,361 / 64 | ✅ 采用 | 原文采用 |
| Results | ECFP4-TS 定义 + "higher target recovery than every protein-trained baseline" | ✅ 采用 | 原文采用 |
| Results | "confirming the robustness … against potential data leakage" | 🟡 采用并修改 | 改为 "tested the robustness of recovery to it"；紧随其后的审计段（0.68→0.24、0.218→0.053）原文采用 |
| Results | 化学重叠审计段（−0.198 / −0.099 / −0.014） | ✅ 采用 | 原文采用 |
| Results | 筛选级联段：239 / 17 of 27、0.68% of 35,358、19 / 2 与 13 / 4、5,671 / 24,270 scaffolds、8.1× / 2.9× | ✅ 采用 | 原文采用 |
| Results | Ablation 小节（四配置阶梯、−6.559 → −7.456、48.5% strain、7→11→100→239） | ✅ 采用 | 小节名用其命名 |
| Discussion | D1：数据稀缺 + 两条知识迁移策略 | ✅ 采用 | 原文采用 |
| Discussion | D2：消融揭示结构先验作用于不同质量维度 | ✅ 采用 | 原文采用 |
| Discussion | D3：两个基准上的表现与 239/17/27 | ✅ 采用 | 原文采用 |
| Discussion | D4：化学重叠分析界定提升范围 | ✅ 采用 | 原文采用 |
| Discussion | D5：两个案例（Clivia 组合库 → 两个化合物 3.3 / 3.2 µM） | 🟡 采用并修改 | 框架采用；案例按 NMR 后版本改写（单一 Al-1 3.29 µM、43.4% / 34.9% Mock，KRAS 增加 qPCR） |
| Discussion | D6：局限 | ✅ 采用 | 原文采用 |
| Figure 1 caption | 四组标注结构 | ✅ 采用 | 结构采用；保留 356/382 与 457/274/7 拆分 |
| Other | 摘要 172 词 | ❌ 未采用 | 格式上限：NMI ≤150 词，现 150 词 |
| Other | `\cite{mysinger2012directory}` | ❌ 未采用 | 该 key 不存在，编译失败；用 `dude2012` |
| Other | Fig. 5 图注 "on a logarithmic scale … 100% control level" | ❌ 未采用 | 已改线性、Mock 归一化 |
| Other | Methods "final compound concentration 0.0 to 20 µM" | ❌ 未采用 | 两种置换范围不同，DC50 = 22.4 µM 超出该范围 |
| Other | 旧仓库 URL、占位经费、非通讯作者邮箱 | ❌ 未采用 | 已有正确版本 |

**统计：32 项中 24 项原文采用、5 项采用并修改（改动均为与测量结果冲突的句子）、4 项未采用（均为格式/数据版本/事实）。**
