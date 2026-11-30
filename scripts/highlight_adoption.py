#!/usr/bin/env python3
"""Produce a review copy of the manuscript with the adopted passages highlighted.

green  = the co-author's text used as written
amber  = the co-author's paragraph used with the sentences that contradicted our measurements rewritten
"""
import re
import sys

import pymupdf

SRC = 'sn-article-revised.pdf'
OUT = 'reviews/sn-article-highlighted-coauthor.pdf'

GREEN = (0.72, 0.88, 0.72)
AMBER = (1.00, 0.90, 0.55)

# (colour, first ~8 words, last ~8 words) — both normalised to lowercase alphanumerics
MARKERS = [
    (GREEN, 'while structure based small molecule generation is vital',
            'overlook nucleic acid targets'),
    (GREEN, 'it pre trains by reconstructing molecules from 2 4 million',
            'features with the pre trained ed space'),
    (GREEN, 'on the smrtnet test set nucleic2smol achieved the highest',
            'among six external generators'),
    (GREEN, 'for the clivia fluorogenic aptamer the most frequently generated scaffold',
            'in solution and in cells'),
    (GREEN, 'for the kras promoter g quadruplex generation followed by post processing',
            'thioflavin t tht fluorescence'),
    (GREEN, 'nucleic2smol provides a framework for pocket conditioned molecular design',
            'experimental follow up'),
    (GREEN, 'small molecules that bind specific nucleic acid structures can modulate gene',
            'exploration of chemical space for nucleic acid targeted drug discovery'),
    (GREEN, 'a major obstacle is the scarcity of nucleic acid ligand complex structures',
            'cannot be readily applied to nucleic acid pockets'),
    (GREEN, 'here we present nucleic2smol a bayesian flow based framework',
            'cross modality structural information'),
    (AMBER, 'we evaluated nucleic2smol against six established three dimensional molecular',
            'experimental candidate prioritisation'),
    (AMBER, 'as shown in fig 1 we propose nucleic2smol a bayesian flow network',
            'evaluation methods'),
    (GREEN, 'we evaluated nucleic2smol on both rna and protein molecule generation tasks',
            'same docking filtering and evaluation pipeline'),
    (AMBER, 'as shown in fig 2 on the smrtnet test set nucleic2smol gave',
            'across 64 targets'),
    (GREEN, 'to evaluate chemical space recovery we calculated target level recovery',
            'higher target recovery than every protein trained baseline'),
    (AMBER, 'we further audited chemical overlap between the benchmark actives',
            'robustness of recovery to it'),
    (GREEN, 'to distinguish genuine chemical generalization from training set memorization',
            'preserved the same ranking trends'),
    (GREEN, 'we further evaluated the practical hit finding utility',
            'intrinsic per molecule chemical diversity'),
    (GREEN, 'we compared four configurations on the smrtnet rna test set',
            'cross view contrastive loss on top of that alignment'),
    (GREEN, 'pretrain only showed the largest change in docking score',
            'recovered towards the full model'),
    (GREEN, 'among the four configurations the full model had the most favourable',
            'increments 4 89 and 139 molecules'),
    (GREEN, 'the scarcity of nucleic acid ligand complex structures has limited',
            'scarce nucleic acid complex data'),
    (GREEN, 'our ablation experiments reveal that transferring structural priors',
            'conditioning and molecular geometry'),
    (GREEN, 'nucleic2smol achieved strong performance on both rna and protein benchmarks',
            'performance on protein pockets'),
    (GREEN, 'the chemical overlap analysis further clarifies the scope',
            'important challenge for future development'),
    (AMBER, 'two case studies illustrate how nucleic2smol can support experimental candidate',
            'experimental assessment'),
    (GREEN, 'several limitations remain the available nucleic acid complex dataset',
            'other target classes with limited structural data'),
    (AMBER, 'workflow training and candidate prioritisation strategy of nucleic2smol',
            'van der waals'),
]


def norm(tok: str) -> str:
    return re.sub(r'[^a-z0-9]', '', tok.lower())


def main():
    doc = pymupdf.open(SRC)
    words = []            # (page, x0, y0, x1, y1, token)
    for pno, page in enumerate(doc):
        for x0, y0, x1, y1, w, *_ in page.get_text('words'):
            if re.fullmatch(r'\d{1,4}', w) and (x0 < 140 or y0 > page.rect.height - 60):
                continue        # margin line numbers and the folio digit
            tok = norm(w)
            if tok:
                words.append([pno, x0, y0, x1, y1, tok])
    # match in character space: spaces, punctuation and line-break hyphenation all disappear
    flat = ''.join(w[5] for w in words)
    starts, pos = [], 0
    for w in words:
        starts.append(pos)
        pos += len(w[5])

    def word_at(char_idx):
        lo, hi = 0, len(starts) - 1
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if starts[mid] <= char_idx:
                lo = mid
            else:
                hi = mid - 1
        return lo

    marks = {}            # (page, y0 rounded) -> [x0, y1, x1, colour]
    for colour, start_phrase, end_phrase in MARKERS:
        s_tok = ''.join(norm(t) for t in start_phrase.split())
        e_tok = ''.join(norm(t) for t in end_phrase.split())
        s_idx = flat.find(s_tok)
        if s_idx < 0:
            print('start not found:', start_phrase[:50], file=sys.stderr)
            continue
        e_idx = flat.find(e_tok, s_idx + len(s_tok))
        if e_idx < 0:
            print('end not found:', end_phrase[:50], file=sys.stderr)
            continue
        i0, i1 = word_at(s_idx), word_at(e_idx + len(e_tok) - 1)
        for w in words[i0:i1 + 1]:
            pno, x0, y0, x1, y1, _ = w
            key = (pno, round(y0 / 3))
            box = marks.get(key)
            if box is None:
                marks[key] = [x0, y0, x1, y1, colour]
            else:
                box[0] = min(box[0], x0)
                box[2] = max(box[2], x1)
                box[1] = min(box[1], y0)
                box[3] = max(box[3], y1)

    for (pno, _), (x0, y0, x1, y1, colour) in marks.items():
        page = doc[pno]
        r = pymupdf.Rect(x0 - 1.5, y0 - 0.8, x1 + 1.5, y1 + 0.8)
        annot = page.add_highlight_annot(r)
        annot.set_colors(stroke=colour)
        annot.set_opacity(0.45)
        annot.update()

    # ---- legend page
    import textwrap
    n_green = sum(1 for m in marks.values() if m[4] == GREEN)
    n_amber = sum(1 for m in marks.values() if m[4] == AMBER)
    page = doc.new_page(0, width=595, height=842)
    page.insert_text((56, 76), 'Highlighted review copy', fontsize=19, fontname='hebo')
    page.insert_text((56, 100), 'Where the co-author\'s draft text is used in the manuscript', fontsize=11)
    page.draw_rect(pymupdf.Rect(56, 122, 84, 136), color=None, fill=GREEN, width=0)
    page.insert_text((94, 133), 'used as written (%d lines)' % n_green, fontsize=10)
    page.draw_rect(pymupdf.Rect(56, 144, 84, 158), color=None, fill=AMBER, width=0)
    page.insert_text((94, 155), 'paragraph used, sentences contradicting our data rewritten (%d lines)' % n_amber, fontsize=10)
    y = 186
    for line in ["Unmarked text is our own wording: content the draft does not contain, or passages",
                 "that describe measurements the draft predates.", "Figures 1-5 are not marked."]:
        page.insert_text((56, y), line, fontsize=10)
        y += 13
    y += 8
    page.insert_text((56, y), 'The amber passages, in order', fontsize=10, fontname='hebo')
    y += 16
    items = [
        'Results, overview: "aligns them in the shared feature space" replaced by the output-level alignment.',
        'Results, benchmark: "consistently outperformed ... pose-relaxation RMSD, and SEI" replaced by our meas-',
        'urement (RMSD and SEI are similar across methods, P = 1.00 / 0.35; Table 1).',
        'Results, audit: "confirming the robustness ... against potential data leakage" replaced by "tested the',
        'robustness of recovery to it" (recovery falls to 0.053 once pretraining-similar actives are removed).',
        'Discussion, case studies: the combinatorial-library / two-compound account replaced by the post-NMR',
        'version (single 2,4-diarylquinoline Al-1, IC50 3.29 uM, 43.4% / 34.9% of Mock; qPCR for KRAS).',
        'Figure 1 caption: the four-group structure is the draft\'s; the 356/382 and 457/274/7 details are ours.',
    ]
    for line in items:
        page.insert_text((56, y), line, fontsize=9)
        y += 12
    print('highlighted lines:', len(marks), '(green %d, amber %d)' % (n_green, n_amber), '| pages:', doc.page_count)
    doc.save(OUT, garbage=3, deflate=True)
    print('written', OUT)


if __name__ == '__main__':
    main()
