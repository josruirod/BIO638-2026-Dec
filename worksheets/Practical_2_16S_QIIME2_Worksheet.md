# Practical 2 Worksheet — 16S rRNA Amplicon Analysis (`QIIME 2` & `R`)

**Course:** BIO638 — Next Generation Sequencing Applied to Metagenomics (FGCZ, Dec 2026)  
**Slides:** [`Practical_2_16S_QIIME2.pdf`](../lectures/practicals/Practical_2_16S_QIIME2.pdf)  
**Dataset:** Moving Pictures of the Human Microbiome (*gut, tongue, left palm, right palm*; 2 subjects; Caporaso et al. 2011)

---

## Part A: Read Processing & Diversity in QIIME 2 (`01_QIIME2_Read_Processing.ipynb`)
Open [`notebooks/01_QIIME2_Read_Processing.ipynb`](../notebooks/01_QIIME2_Read_Processing.ipynb) in Google Colab (`File > Save a copy in Drive`), inspect `.qzv` artifacts at **[https://view.qiime2.org](https://view.qiime2.org)** (or via the precomputed HTML reports in [`README.md`](../README.md)), and record your answers:

1. **Quality Trimming (`demux_seqs.qzv`):**
   - Total demultiplexed reads & read length: `________________`
   - At which nucleotide position does median Phred quality drop sharply? Why is `--p-trunc-len 135` (or `120–130 bp`) chosen for DADA2?
   - *Your notes:* `____________________________________________________________________`

2. **DADA2 Denoising & Feature Table (`dada2_denoising_stats.qzv` & `table.qzv`):**
   - What percentage of input reads is retained after filtering, denoising, and chimera removal across samples? `________________`
   - At `--p-sampling-depth 1100`, how many of the 34 samples are retained, which samples are excluded, and to which body site do those excluded samples belong?
   - *Your notes:* `____________________________________________________________________`

3. **Beta Diversity Outlier Check (`bray_curtis_pcoa.qzv`):**
   - Color the 3D Emperor PCoA plot by `body-site` and `subject`. Do all samples cluster cleanly with their labeled body site, or do you spot an unusual sample clustering inside a different body site? Which sample, and what could explain it?
   - *Your notes:* `____________________________________________________________________`

4. **Taxonomic Composition & ANCOM-BC (`taxa_barplot.qzv` & `ancombc_gut_subject_l6_barplot.qzv`):**
   - Which phyla and genera clearly distinguish `gut` from `tongue` and `palms`?
   - Within `gut` samples, how many genera differ significantly (`q < 0.05`) between `subject-1` and `subject-2` in ANCOM-BC?
   - *Your notes:* `____________________________________________________________________`

---

## Part B: Statistical Analysis & Publication Figures in R (`02_16S_DataAnalysis_Visualisation.ipynb`)
Open [`notebooks/02_16S_DataAnalysis_Visualisation.ipynb`](../notebooks/02_16S_DataAnalysis_Visualisation.ipynb) in Google Colab and record your answers to the embedded checkpoints:

| Checkpoint | Question | Your Answer |
| :--- | :--- | :--- |
| **Q1** (Cell 14) | Sample with minimum / maximum **input** reads? (`A` `L4S63/L3S313`, `B` equal, `C` `L3S341/L4S137`, `D` `L1S76/L2S309`) | `____` |
| **Q2** (Cell 15) | Range of `% input non-chimeric` reads retained? (`A` `98.5–99.9%`, `B` `2–100%`, `C` `36.99–77.88%`, `D` `50–100%`) | `____` |
| **Q3** (Cell 20) | Genus showing the strongest enrichment in gut vs. other sites? (`A` *Rothia*, `B` *Lactococcus*, `C` *Akkermansia*, `D` *Bacteroides*) | `____` |
| **Q4** (Cell 27) | Do Genus-level heatmaps show the same body-site patterns as the top-50 ASV barplots? | `____` |
| **Q5** (Cell 30) | Two dominant bacterial genera in the **tongue**? (`A` *Megamonas/Flavobacterium*, `B` *Moryella/Enhydrobacter*, `C` *Haemophilus/Neisseria*) | `____` |
| **Q6** (Cell 35) | **Conceptual:** How can **8 ASVs** be shared across all 4 body sites, while **9 Genera** are shared across all 4 body sites? | `________________` |
| **Q7** (Cell 56) | Do body sites differ by Jaccard / Bray–Curtis / UniFrac PERMANOVA—and which pair of body sites does **not** differ significantly? | `____` |
| **Q8** (Cell 67) | Number of globally significant taxa in ANCOM-BC (`q < 0.05`)? (`A` `3`, `B` `9`, `C` `80`, `D` `103`) | `____` |
| **Q9** (Cell 75) | How well do the consensus `DESeq2 ∩ edgeR` significant genera overlap with ANCOM-BC? | `________________` |
