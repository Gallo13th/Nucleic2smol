# Response on the Abstract/Introduction draft (`AbsIntro.docx`)

Status after the latest revision: **the draft's text is now used almost everywhere.** Sections 1 lists what has been
taken over verbatim; section 2 lists the only places that were not adopted, all of which involve a measurement, a data
version or a format limit; section 3 lists the mechanical edits made while transplanting the text.

## 1. Adopted from the draft (text now in the manuscript)

| Draft element | Status | Where |
|---|---|---|
| Abstract, first sentence ("While structure-based small-molecule generation is vital for drug discovery, existing methods focus overwhelmingly on proteins…") and the two-stage-training description | **adopted**, 147 words in total | Abstract |
| Introduction, all four paragraphs (protein-only field → transfer failure → data scarcity → two design choices → evaluation roadmap) | **adopted verbatim** | Introduction |
| Results subsection "Overview of the NA2smol framework" | **adopted**, mechanism sentence corrected (see 2.3) | Results, first subsection |
| Results subsection "Results of RNA and protein molecule generation" (benchmark, recovery, overlap audit, screening cascade, scaffold paragraph) | **adopted**, two sentences corrected (see 2.1, 2.2) | Results, second subsection |
| Results subsection "Ablation studies" (already shared) | heading taken over | Results, third subsection |
| Discussion, all six paragraphs | **adopted**, case-study paragraph corrected (see 2.4) | Discussion |
| Figure 1 caption's four labelled groups | adopted earlier, retained | Fig. 1 caption |

## 2. Not adopted — the only remaining differences

| # | Draft text | Why it cannot be used | What the manuscript says |
|---|---|---|---|
| 2.1 | "…Nucleic2smol consistently outperformed the other methods across key evaluation metrics, including … pose-relaxation RMSD, and surface efficiency index (SEI)" | **Contradicted by our own numbers** (Table 1, Extended Data Table 3): RMSD and SEI are similar across methods; paired tests against the baseline give P = 1.00 and P = 0.35 | "…gave a more negative docking score, higher QED and LLE, and a lower SA score than the baselines, whereas pose-relaxation RMSD and SEI were similar across methods" |
| 2.2 | "…confirming the robustness of our recovery results against potential data leakage" | **Contradicted by the audit**: removing actives similar to the pretraining library drops RNA recovery from 0.218 to 0.053 and DUD-E from 0.68 to 0.24. The paragraph that follows (also the draft's) reports exactly this drop | "…we audited chemical overlap between the benchmark actives and training ligands and tested the robustness of recovery to it" |
| 2.3 | "…aligns them in the shared feature space with the point cloud representations from the ED encoder during training" | **Mechanically inaccurate**: the teacher–student alignment is constrained learning on the *predicted outputs* (MSE on predicted coordinates, symmetric KL on predicted atom-type distributions), not alignment of encoder feature spaces | "a training-time constraint on the predicted coordinates and atom-type distributions, together with cross-view contrastive learning, aligns the pocket-conditioned student with the frozen pretrained ED-conditioned teacher" |
| 2.4 | "…a recurrent scaffold that guided combinatorial library construction, yielding two compounds … 3.3 and 3.2 µM" | **Outdated experiment**: after the NMR check the second compound was the bare scaffold. The study now reports one scaffold (2,4-diarylquinoline, 15 occurrences; 1,080 molecules, 846 scaffolds), tested as Al-1, IC50 3.29 µM, plus the cellular fluorescence values | "the most frequently generated scaffold (2,4-diarylquinoline, designated Al-1) displaced the aptamer-associated dye in solution, with a half-maximal inhibitory concentration of 3.3 µM, and reduced fluorescence in cells expressing the aptamer (43.4% and 34.9% of the Mock signal at 1 and 10 µM)" |
| 2.5 | 172-word abstract | **Over the 150-word limit** for Nature Machine Intelligence | 147 words, same content |
| 2.6 | `\cite{mysinger2012directory}` | **Key not in the bibliography**; the build fails | `\cite{dude2012}` |
| 2.7 | Fig. 5 caption "on a logarithmic scale … dotted line, 100% control level" | **Superseded data presentation** (linear axis normalised to Mock; the three near-zero bars are unreadable on a log axis) | "normalised to the untreated control; dotted line, untreated control" |
| 2.8 | "The final compound concentration varied from 0.0 to 20 µM" | **Not true for both assays** (different dilution ranges; DC50 = 22.4 µM lies above 20 µM) | the shared components, wavelengths and fitting procedure are given; the range is omitted |
| 2.9 | Old repository URL, placeholder Acknowledgements, `\email{}` on two non-corresponding authors | **Superseded** | `NA2smol` URL (the repository's actual name), full funding text, corresponding-author e-mails only |
| 2.10 | Data description without the 457/274/7 split or the 356/382 split | Restored for precision; reviewers asked for these breakdowns in the previous round | Introduction and Fig. 1 caption carry both |

## 3. Mechanical edits made while transplanting the text

- Model name updated from NA2smol to **Nucleic2smol** throughout.
- Figure floats are typeset **after the reference list** (submission layout), so the draft's inline `\begin{figure}`
  blocks were not taken over; its in-text `Fig.~\ref{…}` references work unchanged because the labels travel with the
  figures.
- `Fig.~\ref{benchmark_pair_fig}` / `\ref{ablation_fig}` point at the existing Figure 2 / Figure 3 labels; `Eq.~10`
  and the Extended Data / Supplementary table numbers were left as in our numbering.
- The draft's British/American spelling was harmonised to British (e.g. organisation, prioritisation, labelled).

If any of 2.1–2.4 later turns out to be acceptable (for example if the judged claims are meant to refer to a different
comparison), the sentences can be dropped in unchanged — they are one line each.
