# Comparison: collaborator rewrite vs current manuscript

Sources compared (30 Nov 2026)

| Source | What it is |
|---|---|
| `_1_2em (1).zip` | Overleaf export of the shared project after two co-authors edited it. Their edits are: a new **abstract**, a new **introduction** (4 paragraphs), a new **Fig. 1 caption**, a Results subsection "Overview of the NA2smol framework", renamed/expanded Results prose, and older versions of several Methods/back-matter items. Our latest factual fixes for the Clivia case study (1,080 molecules, 846 scaffolds, 2,4-diarylquinoline, no Al-2, single IC50 3.29 uM) survive in this export. |
| `AbsIntro.docx` | An earlier, standalone draft by the same two co-authors: **Abstract (172 w)**, **Introduction (460 w, numeric citations)**, the **Overview** text, and a **six-paragraph Discussion (545 w)**. It still carries the pre-NMR Clivia story (two compounds, 3.3 and 3.2 uM). |
| current `sn-article-revised.tex` | Our version: abstract 151 w, introduction 469 w, results 1,311 w, discussion 447 w (single paragraph), Methods with the corrected Clivia/KRAS protocols. |

---

## 1. Abstract

| | Current | Collaborator (docx) |
|---|---|---|
| Length | 151 w (limit 150; needs a 1-word trim) | **172 w — over the limit by 22** |
| Opening | "Three-dimensional molecular generation offers a route to designing compounds for nucleic-acid binding sites." | "Using AI to generate small molecules that target specific nucleic-acid pockets offers broad therapeutic opportunities, yet remains difficult due to the scarcity of nucleic-acid–ligand complex structures." |
| Framing | descriptive: BFN + "shared physicochemical descriptors, simulated electron-density pretraining and a teacher–student alignment loss" | **two knowledge-transfer strategies** named explicitly: (i) shared physicochemical descriptors transfer from protein complexes; (ii) ligand electron-density pretraining + teacher–student distillation transfer 3D priors |
| Benchmarks | "on an RNA test set … highest multi-objective screening retention and reference-ligand recovery among six external generators" | "superior reference-ligand recovery and multi-objective screening performance on our collected RNA benchmark while maintaining competitive performance on protein targets" |
| Clivia | scaffold identified by frequency and tested; one compound, IC50 3.3 uM | **two compounds that displaced the dye, IC50 3.3 and 3.2 uM** (outdated) |
| KRAS | DC50 22.4 uM | same |
| Closing | "framework for pocket-conditioned molecular design against nucleic acids and computational prioritisation" | "transferable framework for nucleic-acid-targeted molecular generation and experimental candidate prioritisation" (≈ same) |

**Assessment.** Their framing ("two knowledge-transfer strategies") is crisper and reads better for a machine-intelligence audience; it is also the frame their introduction, overview and discussion use. But the abstract must be cut to <=150 words and must adopt the post-NMR Clivia statement. Recommended: take their structure, keep our corrections, target 148–150 words.

## 2. Introduction

| | Current (4 paragraphs, 469 w) | Collaborator (4 paragraphs, 473 w in the zip; 460 w in the docx) |
|---|---|---|
| P1 | protein generators, density conditioning, flow matching / pocket-sequence conditioning (7 citations); nucleic acids underrepresented; **three categories** of prior RNA work; "recent RNA-pocket methods identify binding sites rather than generate ligands"; **explicit novelty claim** ("To our knowledge, three-dimensional ligand structures have not previously been generated directly from … an explicitly supplied nucleic-acid binding pocket") | protein-only field, non-protein targets underexplored; nucleic acids as a target class; **direct transfer of protein models fails because pocket composition/organisation differ**; "dedicated models are essential" |
| P2 | two bottlenecks: data scarcity (738 records: 457 RNA / 274 DNA / 7 hybrid) **and** residue features with no nucleotide analogue | data scarcity only (738 curated records) + consequence ("difficult to learn how shape and functionality determine compatibility … limits generalisation"); residue features mentioned in one closing sentence |
| P3 | design (shared descriptors, ED encoder + pocket encoder, pretraining, alignment, post-processing) | same design, but written as **"two core design choices"** with explicit transfer language and "2.4 million drug-like molecules" |
| P4 | roadmap: RNA test set + DUD-E + training configurations; Clivia; KRAS | roadmap + two case studies + a mini-conclusion ("These results demonstrate …") |

Citation cost of their version: it drops 7 of our positioning citations (ED2Mol density conditioning; flow-matching/pocket-sequence approaches; the three-category taxonomy of RNA methods; pocket-identification methods) and drops the explicit novelty claim.

**Assessment.** Their prose is more readable and the "transfer" argument is sharper. But losing the prior-work taxonomy and the novelty statement weakens positioning for a methods-oriented journal. Recommended merge: their P1 skeleton + keep a compressed version of our taxonomy sentence and of the "to our knowledge" claim; their P2 + our DNA/RNA split numbers; their P3 (best) + one clause on the contrastive objective; their P4 with the updated Clivia wording.

## 3. Results

| | Current | Collaborator |
|---|---|---|
| Heading set | "Experimental design"; "Transferable pocket-conditioned generation on RNA and protein targets"; "The training components act on different candidate properties"; Clivia and KRAS subsections | "**Overview of the NA2smol framework**" (245 w); "Results of RNA and protein molecule generation"; "Ablation studies on NA2smol"; then our Clivia/KRAS subsections |
| Claim: RNA metrics | "more negative docking score, higher QED and LLE, lower SA score … whereas pose-relaxation RMSD and SEI were **similar** across methods" | "consistently outperformed … across key evaluation metrics, including docking score, QED, LLE, SA, **pose-relaxation RMSD, and SEI**" — **contradicted by our own numbers** (RMSD and SEI are not better; the paired test gives P = 1.00 and P = 0.35) |
| Claim: DUD-E | "it stayed within the range of the protein-trained baselines … retained 3,726 molecules across 83 targets against 2,361 across 64 for the best baseline" | "performed competitively … **substantially outperformed** the strongest baseline, MolCRAFT" |
| Claim: leakage audit | "we audited chemical overlap between benchmark actives and training ligands and tested the robustness of recovery to it" | "confirming the **robustness** of our recovery results against potential data leakage" — **overstated**: recovery falls from 0.218 to 0.053 when pretraining-similar actives are removed |
| Overview subsection | not present (design is in the Introduction + Methods) | 245 w that repeat the Introduction P3 and Methods (ED encoder, 2.4 M ligands, 127 k protein complexes, 356/382 split, inference without ED, post-processing) |

**Assessment.** Do not adopt their Results prose as it stands: two of its sentences overstate what the numbers show. If their Overview subsection is wanted, cut it to ~100 w and keep it distinct from the Introduction (it can serve as the "how it works" bridge before the benchmark results); alternatively keep our "Experimental design" paragraph.

## 4. Figure 1 caption

| | Current (≈145 w after trim) | Collaborator (≈210 w) |
|---|---|---|
| Structure | one flowing paragraph; panel-by-panel but dense; states the 356/382 split and points to Supplementary Tables 5 and 9 | four labelled groups: **Data preparation / Unified physicochemical representation / Auxiliary alignment objectives / De novo generation and screening**, each explained |
| Strength | precise about what is aligned (coordinates and atom-type distributions), abbreviations defined (LigED, NA, HBD, HBA, VdW) | maps one-to-one onto the schematic; easier for a non-specialist editor/reviewer to follow |

**Assessment.** Their grouped structure is better for the figure; ours is more precise. Recommended: adopt their four-group structure, restore "constrained learning on the predicted outputs" and the 356/382 split, keep the abbreviation list.

## 5. Discussion

| | Current | Collaborator (docx) |
|---|---|---|
| Structure | one paragraph (447 w): overlap audit → two case studies | six paragraphs (545 w): (i) scarcity + two strategies; (ii) ablation (7→11→100→239 candidates); (iii) benchmark performance; (iv) chemical-overlap scope (0.218→0.053; scaffold advantage lost at matched size); (v) two case studies; (vi) limitations |
| Repetition | low | (ii)–(iv) largely restate Results |
| Limitations | kept in the Methods "Limitations and scope" subsection | adds a 77-w limitations paragraph in the Discussion |
| Clivia wording | scaffold identified by frequency, one compound at 3.29 uM | outdated ("recurrent scaffold guided combinatorial library construction", "two compounds, 3.3 and 3.2 uM") |

**Assessment.** Their segmented structure is easier to read, but 545 w with three paragraphs that repeat Results is too much. Recommended: 4 paragraphs, ~420 w — (i) the transfer argument (their text, trimmed), (ii) what the components do + what the overlap audit implies (merge their ii and iv, no repetition of numbers already in Results), (iii) the two case studies (corrected), (iv) scope/future (short, factual — and decide whether to keep limitations in Methods only).

## 6. Items in the collaborator files that are older than ours and must not be taken

| Item | Collaborator | Current |
|---|---|---|
| Code URL (back matter) | `Gallo13th/NA2mol` | `Gallo13th/NA2smol` |
| Fig. 5h caption | "on a logarithmic scale … 100% control level" | linear, normalised to Mock; "dotted line, untreated control" |
| Methods competition assays | "final compound concentration varied from 0.0 to 20 uM"; DC50 for both compounds | range removed; IC50 for Al-1, DC50 for candidate 01 |
| Acknowledgements | "Funder and computational-platform acknowledgements will be added" | full NKRD / NSFC / PUMCH / BioComputing Platform text |
| Title page | `\email{}` on the two regular authors (prints "Contributing authors") | corresponding-author e-mails only |
| Clivia case study in docx | two compounds, combinatorial library | scaffold selected by frequency, Al-1 only, IC50 3.29 uM |

## 7. Proposed merge plan (for discussion)

1. **Abstract**: rebuild on their two-transfer-strategy framing, keep our corrections, cut to 148–150 w.
2. **Introduction**: their paragraph skeleton; restore (a) two sentences of prior-work taxonomy, (b) a compact novelty claim, (c) the 457/274/7 breakdown; keep their "transfer fails because pockets differ" rationale.
3. **Results**: keep our headings and our numerically careful claims; add a short (<=100 w) "how it works" paragraph only if the Introduction no longer carries the design description; adopt none of their metric claims as written.
4. **Fig. 1 caption**: their four-group structure + our precision details.
5. **Discussion**: 4 paragraphs, ~420 w, their logic, corrected case studies, limitations decision needed.
6. Never take their Methods/back-matter/caption items listed in section 6.

## 8. Decisions needed

- Keep or drop the explicit novelty claim ("to our knowledge …") in the Introduction?
- Keep the prior-work taxonomy sentence (7 citations) or accept their leaner positioning?
- Limitations: keep only in Methods (current) or add a short Discussion paragraph (their draft)?
- Do we want the "Overview of the NA2smol framework" subsection in Results at all (it duplicates Intro + Methods)?
- Their Discussion paragraphs (ii)–(iv) restate Results: compress into one interpretive paragraph (recommended) or keep their full text?
