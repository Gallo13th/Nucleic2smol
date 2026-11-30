#!/usr/bin/env python3
"""Comparison table: which parts of the co-author's draft are in the manuscript."""
from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, RGBColor, Cm

GREEN, AMBER, RED, GREY = 'D9EAD3', 'FFF2CC', 'F4CCCC', 'EFEFEF'

ROWS = [
    ('Abstract', '开头："While structure-based small-molecule generation is vital for drug discovery, existing methods focus overwhelmingly on proteins…"', 'adopted',
     '采用；压缩以满足 150 词上限，摘要现 147 词'),
    ('Abstract', '两阶段训练描述（~2.4 M ligand EDs；fine-tuning aligns pocket features with the pre-trained ED space）', 'adopted', '采用'),
    ('Abstract', 'SMRTNet 基准：highest multi-objective screening retention and reference-ligand recovery among six generators', 'adopted', '采用'),
    ('Abstract', 'Clivia 案例句（most frequent scaffold displaced the dye, IC50 3.3 µM）', 'adopted', '采用，压缩措辞'),
    ('Abstract', 'KRAS 案例句（bis-benzothiazole, DC50 22.4 µM）', 'adopted', '采用，压缩措辞'),
    ('Abstract', '结尾："framework for pocket-conditioned molecular design … computational prioritisation"', 'adopted', '采用'),
    ('Introduction', '第 1 段：核酸小分子可调节基因表达/剪接/翻译；结构设计远落后于蛋白；生成方法仅针对蛋白口袋；核酸方向偏重预测与筛选', 'adopted',
     '逐字采用（[9,10]→2 篇、[1–4,7,8]→4 篇、[11–16]→6 篇引用映射到我们的 bib）'),
    ('Introduction', '第 2 段：数据稀缺（738 条）+ 多数方法依赖无核酸对应物的残基特征', 'adopted', '逐字采用'),
    ('Introduction', '第 3 段：Bayesian flow-based framework + 两种迁移策略（共享描述符 / 电子密度预训练 + 教师-学生）', 'adopted', '逐字采用（补 BFN 与 ED2Mol 引用）'),
    ('Introduction', '第 4 段：与六个生成模型比较 + 两个案例（Clivia 两个化合物、KRAS 双苯并噻唑）', 'adapted',
     '逐字采用；仅把 "identified two compounds" 改为 NMR 后的单一 2,4-diarylquinoline（Al-1）'),
    ('Results', '小节标题与 "Overview" 全文（245 词，三组件 + 预训练/微调）', 'adapted',
     '结构与小节名采用；把 "aligns them in the shared feature space" 改为对预测输出的约束（机制准确性）'),
    ('Results', '基准段：37 RNA systems → 27 evaluable；DUD-E 101 targets；每靶 1,000 分子；统一管线', 'adopted', '原文采用'),
    ('Results', '“consistently outperformed … pose-relaxation RMSD, and SEI”', 'adapted',
     '该句改为：docking/QED/LLE/SA 更优，而 RMSD 与 SEI 相近（P = 1.00 / 0.35，与 Table 1 一致）；段落其余采用'),
    ('Results', 'DUD-E：3,726 valid molecules across 83 targets vs MolCRAFT 2,361 / 64', 'adopted', '原文采用'),
    ('Results', 'ECFP4-TS 定义 + "higher target recovery than every protein-trained baseline"', 'adopted', '原文采用'),
    ('Results', '“confirming the robustness … against potential data leakage”', 'adapted',
     '改为 "tested the robustness of recovery to it"；紧随其后的审计段（0.68→0.24、0.218→0.053）原文采用'),
    ('Results', '化学重叠审计段：fine-tuning 匹配影响可忽略；预训练相似活性剔除后大幅下降；−0.198 / −0.099 / −0.014', 'adopted', '原文采用'),
    ('Results', '筛选级联段：239 / 17 of 27 targets、0.68% of 35,358、19 / 2 与 13 / 4、5,671 / 24,270 scaffolds、8.1× / 2.9×', 'adopted', '原文采用'),
    ('Results', 'Ablation 小节（四配置阶梯、−6.559 → −7.456、48.5% strain、7→11→100→239）', 'adopted', '该段原本双方共用，小节名改用其命名'),
    ('Discussion', 'D1：数据稀缺 + 两条知识迁移策略', 'adopted', '原文采用'),
    ('Discussion', 'D2：消融揭示结构先验作用于不同质量维度', 'adopted', '原文采用'),
    ('Discussion', 'D3：两个基准上的表现与 239/17/27', 'adopted', '原文采用'),
    ('Discussion', 'D4：化学重叠分析界定提升范围（0.218→0.053；scaffold 优势在等量库消失）', 'adopted', '原文采用'),
    ('Discussion', 'D5：两个案例（Clivia 组合库 → 两个化合物 3.3 / 3.2 µM）', 'adapted',
     '框架采用；案例内容按 NMR 后的实验版本改写：单一 2,4-diarylquinoline（Al-1）3.29 µM、43.4% / 34.9% Mock，KRAS 增加 qPCR'),
    ('Discussion', 'D6：局限（数据小、刚性受体、未含柔性/溶剂/离子）', 'adopted', '原文采用'),
    ('Figure 1 caption', '四组标注（Data preparation / Unified physicochemical representation / Auxiliary alignment objectives / De novo generation and screening）', 'adopted',
     '结构采用；保留 356/382 与 457/274/7 的拆分'),
    ('Other', '摘要 172 词', 'not adopted', '格式上限：NMI 要求 ≤150 词，现 147 词'),
    ('Other', '\\cite{mysinger2012directory}', 'not adopted', '该 key 不存在于参考文献，编译失败；用 dude2012'),
    ('Other', 'Fig. 5 图注 "on a logarithmic scale … 100% control level"', 'not adopted', '数据呈现已改为线性、Mock 归一化（对数轴下三根近零柱不可读）'),
    ('Other', 'Methods "The final compound concentration varied from 0.0 to 20 µM"', 'not adopted', '两种置换实验范围不同，且 DC50 = 22.4 µM 超出该范围'),
    ('Other', '旧仓库 URL、占位经费、两位非通讯作者邮箱', 'not adopted', '已有正确版本（NA2smol URL、完整经费、仅通讯作者邮箱）'),
]

HEADERS = ['Section', "Co-author's text (key point)", 'Status', 'What we did']
STATUS = {'adopted': ('✅ 采用', GREEN), 'adapted': ('🟡 采用并修改', AMBER), 'not adopted': ('❌ 未采用', RED)}


def shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), hexcolor)
    tcPr.append(shd)


def set_cjk(run, size=8.5, bold=False, color=None):
    run.font.size = Pt(size)
    run.font.bold = bold
    # CJK text is set in a font that carries the glyphs (Helvetica has none); Latin stays Helvetica
    has_cjk = any('\u4e00' <= ch <= '\u9fff' or '\uff00' <= ch <= '\uffef' for ch in run.text)
    run.font.name = 'PingFang SC' if has_cjk else 'Helvetica Neue'
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.find(qn('w:rFonts'))
    if rFonts is None:
        rFonts = OxmlElement('w:rFonts')
        rPr.insert(0, rFonts)
    rFonts.set(qn('w:eastAsia'), 'PingFang SC')
    rFonts.set(qn('w:cs'), 'PingFang SC')
    if color:
        run.font.color.rgb = RGBColor.from_string(color)


def build():
    doc = Document()
    sec = doc.sections[0]
    sec.left_margin = sec.right_margin = Cm(1.6)
    sec.top_margin = sec.bottom_margin = Cm(1.6)

    title = doc.add_paragraph()
    r = title.add_run('Figure manuscript vs. co-author draft — adoption table')
    set_cjk(r, 13, bold=True)
    sub = doc.add_paragraph()
    r = sub.add_run('状态：绿色 = 原文采用；黄色 = 采用但改写了与测量结果冲突的句子；红色 = 未采用（数据版本 / 事实 / 格式限制）。'
                    '行末为我方的对应处理。')
    set_cjk(r, 8.5)

    table = doc.add_table(rows=1, cols=4)
    table.style = 'Table Grid'
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    widths = [Cm(2.3), Cm(8.6), Cm(2.4), Cm(4.9)]
    for i, h in enumerate(HEADERS):
        cell = table.rows[0].cells[i]
        cell.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
        set_cjk(cell.paragraphs[0].add_run(h), 9, bold=True)
        shade(cell, GREY)
    for row in table.rows[0].cells:
        pass
    for i, w in enumerate(widths):
        for cell in table.columns[i].cells:
            cell.width = w

    prev_section = None
    for section, his, status, ours in ROWS:
        cells = table.add_row().cells
        label = section if section != prev_section else ''
        prev_section = section
        set_cjk(cells[0].paragraphs[0].add_run(label), 8.5, bold=bool(label))
        set_cjk(cells[1].paragraphs[0].add_run(his), 8.3)
        txt, colour = STATUS[status]
        cells[2].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
        set_cjk(cells[2].paragraphs[0].add_run(txt), 8.3)
        shade(cells[2], colour)
        if status == 'not adopted':
            shade(cells[1], 'FDF7F7')
        set_cjk(cells[3].paragraphs[0].add_run(ours), 8.3)
        for j, w in enumerate(widths):
            cells[j].width = w

    doc.save('reviews/adoption_comparison_table.docx')
    print('docx written')


if __name__ == '__main__':
    build()
