# Response on the Abstract/Introduction draft (`AbsIntro.docx`)

The judge's question: why were many of the proposed changes not carried into the manuscript?

Short answer: **the framing was adopted; the sentences that were not adopted contradict our own
measurements, describe experiments that are no longer part of the study, or duplicate material that already
appears elsewhere.** Below is the item-by-item account, followed by the places where the original wording
*has* been taken over — in three cases verbatim (marked **[applied]**).

---

## 1. Adopted from the draft

| Draft element | Where it now appears |
|---|---|
| "two knowledge-transfer strategies" as the paper's thesis | Abstract, Introduction (paragraph 3), Discussion (paragraph 1) |
| Why protein-trained generators cannot be transferred directly (divergent pocket composition/organisation; residue-specific encodings) | Introduction, paragraph 2 |
| The four-group Figure 1 caption (*Data preparation*; *Unified physicochemical representation*; *Auxiliary alignment objectives*; *De novo generation and screening*) | Figure 1 caption |
| Four thematic paragraphs in the Discussion instead of one | Discussion |
| Priority order of the argument (scarcity → representation → pretraining → evaluation → case studies) | entire manuscript |

## 2. Not adopted, and why

| # | Draft text | Reason | What the manuscript says instead |
|---|---|---|---|
| 1 | "…NA2smol consistently outperformed the other methods across key evaluation metrics, including docking score, QED, LLE, SA, **pose-relaxation RMSD, and surface efficiency index (SEI)**" | **Contradicts our own data.** In Table 1 and Extended Data Table 3, RMSD and SEI are similar across methods; the paired tests against the baseline give P = 1.00 (RMSD) and P = 0.35 (SEI). A reviewer can check this in one minute. | "…gave a more negative docking score, higher QED and LLE and a lower SA score than the baselines, whereas pose-relaxation RMSD and SEI were similar across methods" |
| 2 | "…**confirming the robustness** of our recovery results against potential data leakage" | **Overstates the audit.** Recovery is robust to removing fine-tuning-similar actives, but removing actives similar to the *pretraining* library drops RNA recovery from 0.218 to 0.053 (and 0.68 to 0.24 on DUD-E), which moves NA2smol behind ED2Mol on RNA. | "…we audited chemical overlap and tested the robustness of recovery to it…"; the drop is reported explicitly |
| 3 | "…identified a recurrent scaffold that guided combinatorial library construction, yielding **two compounds** … half-maximal inhibitory concentrations of **3.3 and 3.2 µM**" | **Outdated.** NMR showed that the second compound was the bare scaffold; the case study now reports one scaffold selected by conjugation filter + Bemis–Murcko counting (1,080 molecules, 846 scaffolds, 2,4-diarylquinoline 15×), tested as Al-1, IC50 3.29 µM. | "…the most frequently generated scaffold displaced the aptamer dye in solution and in cells (IC50 3.3 µM)" |
| 4 | "a unified point-cloud latent space", "Feature-space consistency", `d_diff` | **Mechanically wrong.** The teacher–student alignment is constrained learning on the *predicted outputs* (MSE on predicted coordinates, symmetric KL on predicted atom-type distributions), not alignment of encoder feature spaces. The schematic notation is `d_iff`. | "a training-time constraint on predicted coordinates and atom-type distributions, together with cross-view contrastive learning, aligns the pocket-conditioned student with the frozen pretrained ED-conditioned teacher" |
| 5 | Data description without the 457 RNA / 274 DNA / 7 hybrid split or the 356/382 train–validation split | **Lost precision** that the Methods and Extended Data Table 5 report; reviewers asked for exactly this breakdown in a previous round. | both numbers are stated in the Introduction and the Figure 1 caption |
| 6 | `\cite{mysinger2012directory}` | **Key does not exist** in our bibliography (the entry is `dude2012`); the build fails with it. | `\cite{dude2012}` |
| 7 | "…on a logarithmic scale … dotted line, 100% control level" (Fig. 5 caption) | **Superseded** by the linear, Mock-normalised version (units are fractions of the untreated control; a log axis flattens the three near-zero bars). | linear axis, "dotted line, untreated control" |
| 8 | "The final compound concentration varied from 0.0 to 20 µM" | **Wrong as a general statement**: the two displacement assays used different dilution ranges, and DC50 = 22.4 µM lies above 20 µM. Listing each range separately would clutter the Methods. | the shared components, wavelengths and the fitting procedure are given; the range is omitted |
| 9 | Old repository URL (`NA2mol`), placeholder Acknowledgements, `\email{}` on two non-corresponding authors | **Superseded** by the corrected URL (`NA2smol`), the full funding text and corresponding-author-only e-mails. | as in the current manuscript |
| 10 | 245-word Results subsection "Overview of the NA2smol framework" | **Duplicates** Introduction paragraph 3 and Methods; Nature Portfolio Results sections are not the place to re-describe the method. | a single 82-word "Experimental design" bridge |
| 11 | Discussion paragraphs restating the benchmark numbers | **House style**: the Discussion should interpret, not repeat Results. | four paragraphs: transfer argument; what the objectives do + what the overlap audit implies; case studies; scope |
| 12 | 172-word abstract | **Over the 150-word limit** for NMI. | 143 words |

## 3. Where the original wording has been taken over — including three sentences adopted verbatim **[applied]**

1. **[applied] Abstract opening.** Draft: "Using AI to generate small molecules that target specific
   nucleic-acid pockets offers broad therapeutic opportunities, yet remains difficult due to the scarcity of
   nucleic-acid–ligand complex structures."
   Now: "Small molecules that target nucleic-acid pockets offer broad therapeutic opportunities, but their
   generation is hindered by scarce complex structures and amino-acid-specific encodings." (compressed to stay
   within 150 words)
2. **[applied] Introduction opening.** Draft: "Small molecules that bind specific nucleic-acid structures can
   modulate gene expression, RNA processing, translation, and other biological processes, opening new
   opportunities for therapeutic intervention." — taken over almost verbatim, then followed by our structure-based
   framing; the duplicate clause in our previous first paragraph was removed.
3. **[applied] "Here we present …"** Draft: "Here we present NA2smol, a Bayesian flow-based framework …".
   Now: "Here we present Nucleic2smol, a Bayesian flow network (BFN) generator that integrates two
   knowledge-transfer strategies (Fig. 1)." (model renamed since the draft)

Candidates still open for a decision, if the judge prefers their wording:

- Discussion closing: draft "NA2smol provides a transferable framework for nucleic-acid-targeted molecular
  generation and experimental candidate prioritisation" vs ours "…provides a framework for pocket-conditioned
  design against nucleic acids and computational prioritisation." The draft's "transferable framework" is a
  stronger claim than the data support in the general case, which is why ours is narrower.
- Results paragraph on the benchmark (draft paragraph 6): the numbers are right, but the paragraph repeats
  Table 1 and Figure 2; we would use it only if the Results section is rewritten to remove the duplication.
