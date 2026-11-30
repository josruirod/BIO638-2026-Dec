# BIO638 — Next Generation Sequencing Applied to Metagenomics (December 2026)

Welcome to the **December 2026** edition of **BIO638** at the **Functional Genomics Center Zurich (FGCZ / UZH / ETHZ)**!

## Quick Links
- **[Lecture Slides](lectures/)** (`.pdf` & `.pptx`)
- **[Practical Slides & Guides](lectures/practicals/)**
- **[Google Colab Notebooks](notebooks/)**
- **[Student Practical Worksheets (`worksheets/`)](worksheets/)**
- **B-Fabric Course Project:** `https://fgcz-bfabric.uzh.ch/bfabric/project/show.html?id=XXXXX` *(update project ID once assigned)*

> **Course Structure:** Days 1–2 cover wet-lab library preparation and sequencing (Illumina NextSeq 2000 16S amplicons & Oxford Nanopore PromethION long reads). Days 3–5 below cover the dry-lab bioinformatics curriculum.

---

## Day 3 (Dry-Lab Day 1): Sequence QC & 16S rRNA Amplicon Analysis

### 1. SUSHI & Raw Read Quality Control (`FastQC` / `MultiQC`)
1. Open the FGCZ course SUSHI instance: **[https://fgcz-course1.bfabric.org/](https://fgcz-course1.bfabric.org/)**
   ![SUSHI entry page](pictures/sushi_entry_page.png)
2. In the top-right **Project** box, select your assigned tutorial project number (`8001`–`8013`, announced in class).
3. Follow **[Practical 1 — FastQC Slides](lectures/practicals/Practical_1_FastQC.pdf)**.
   - **Discussion questions:** Do read counts and duplication rates vary across samples? Is adapter contamination or 3' quality drop-off detected?

---

### 2. 16S rRNA Amplicon Processing & Visualization (`QIIME 2` + `R`)

We analyse human microbiome samples across four body sites (*gut, tongue, left palm, right palm*) from the Earth Microbiome / Moving Pictures study using **QIIME 2 (`2026.1`)** (documentation: [https://amplicon-docs.qiime2.org/en/stable/](https://amplicon-docs.qiime2.org/en/stable/)).

- **Part A — Read Importing, DADA2 Denoising, Phylogeny, Greengenes2/SILVA Taxonomy & ANCOM-BC:**  
  [![Open Read Processing in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/josruirod/BIO638-2026-Dec/blob/main/notebooks/01_QIIME2_Read_Processing.ipynb)

- **Part B — Publication Figures, Alpha/Beta PERMANOVA & Consensus Differential Abundance in R (`phyloseq`, `ANCOM-BC`, `DESeq2`, `edgeR`):**  
  [![Open 16S Visualisation in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/josruirod/BIO638-2026-Dec/blob/main/notebooks/02_16S_DataAnalysis_Visualisation.ipynb)

#### Pre-Computed Interactive QIIME 2 HTML Reports
*(Note: Once GitHub Pages is enabled on this repository's `main` branch under `Settings > Pages`, all links below open directly in your browser without login.)*

- [Combined Static Summary Report](https://josruirod.github.io/BIO638-2026-Dec/lectures/practicals/Practical_2_qiime2_reports/Results_Folder/00index.html)
- [Demultiplexed Read Counts & Quality (`demux_seqs.qzv`)](https://josruirod.github.io/BIO638-2026-Dec/lectures/practicals/Practical_2_qiime2_reports/Results_Folder/demux_seqs.qzv.zip.folder/data/index.html)
- [DADA2 Denoising Statistics (`dada2_denoising_stats.qzv`)](https://josruirod.github.io/BIO638-2026-Dec/lectures/practicals/Practical_2_qiime2_reports/Results_Folder/dada2_denoising_stats.qzv.zip.folder/data/index.html)
- [ASV Feature Table Summary (`table.qzv`)](https://josruirod.github.io/BIO638-2026-Dec/lectures/practicals/Practical_2_qiime2_reports/Results_Folder/table.qzv.zip.folder/data/index.html)
- [Representative ASV Sequences + NCBI BLAST Links (`dada2_rep_set.qzv`)](https://josruirod.github.io/BIO638-2026-Dec/lectures/practicals/Practical_2_qiime2_reports/Results_Folder/dada2_rep_set.qzv.zip.folder/data/index.html)
- [Interactive Taxonomy Barplots (`taxa-bar-plots.qzv`)](https://josruirod.github.io/BIO638-2026-Dec/lectures/practicals/Practical_2_qiime2_reports/Results_Folder/taxa-bar-plots.qzv.zip.folder/data/index.html)
- [ASV Taxonomic Assignments (`taxonomy.qzv`)](https://josruirod.github.io/BIO638-2026-Dec/lectures/practicals/Practical_2_qiime2_reports/Results_Folder/taxonomy.qzv.zip.folder/data/index.html)
- [Shannon Alpha Diversity Significance (`shannon_group_significance.qzv`)](https://josruirod.github.io/BIO638-2026-Dec/lectures/practicals/Practical_2_qiime2_reports/Results_Folder/shannon_group_significance.qzv.zip.folder/data/index.html)
- [Alpha Rarefaction Curves (`alpha-rarefaction.qzv`)](https://josruirod.github.io/BIO638-2026-Dec/lectures/practicals/Practical_2_qiime2_reports/Results_Folder/alpha-rarefaction.qzv.zip.folder/data/index.html)
- [Jaccard Beta Diversity PERMANOVA (`jaccard_group_significance.qzv`)](https://josruirod.github.io/BIO638-2026-Dec/lectures/practicals/Practical_2_qiime2_reports/Results_Folder/jaccard_group_significance.qzv.zip.folder/data/index.html)
- [Bray–Curtis Beta Diversity PERMANOVA (`bray_curtis_group_significance.qzv`)](https://josruirod.github.io/BIO638-2026-Dec/lectures/practicals/Practical_2_qiime2_reports/Results_Folder/bray_curtis_group_significance.qzv.zip.folder/data/index.html)
- [Jaccard 3D Emperor PCoA Plot (`jaccard_emperor_plot.qzv`)](https://josruirod.github.io/BIO638-2026-Dec/lectures/practicals/Practical_2_qiime2_reports/Results_Folder/jaccard_emperor_plot.qzv.zip.folder/data/index.html)
- [Bray–Curtis 3D Emperor PCoA Plot (`bray_curtis_emperor_plot.qzv`)](https://josruirod.github.io/BIO638-2026-Dec/lectures/practicals/Practical_2_qiime2_reports/Results_Folder/bray_curtis_emperor_plot.qzv.zip.folder/data/index.html)
- [Differential Abundance Report (`ancom_group.qzv`)](https://josruirod.github.io/BIO638-2026-Dec/lectures/practicals/Practical_2_qiime2_reports/Results_Folder/ancom_group.qzv.zip.folder/data/index.html)

![QIIME2 workflow](pictures/QIIME2.workflow.png)

---

### 3. Short-Read (`Illumina`) vs. Long-Read (`Oxford Nanopore V1–V9`) 16S Benchmarking with `QIIME 2` & `Emu` (`Practical 2C`)

Directly building on Practical 2A (`QIIME 2`) and your Days 1–2 wet-lab sequencing runs, we benchmark partial Illumina short reads (`QIIME 2 DADA2` + `Greengenes2`) against full-length Oxford Nanopore `V1–V9` (`~1,500 bp`) reads (`QIIME 2 DADA2` failure test vs. `QIIME 2 VSEARCH + RESCRIPt` OTUs vs. **[Emu](https://github.com/treangenlab/emu)** Expectation-Maximization) sequenced from the **exact same reference standards** (`ZymoBIOMICS D6300`, `ZymoGutStd D6331`, and `HumanFecalRef`):

- **Slides:** **[Practical 2C — Short vs. Long 16S Slides (`.pptx`)](lectures/practicals/Practical_2C_16S_Short_vs_Long.pptx)** | **Worksheet:** **[Practical 2C Worksheet](worksheets/Practical_2C_16S_Short_vs_Long_Worksheet.md)**
- **Interactive Benchmark in Google Colab (`QIIME 2 2026.1` + `Emu`):**  
  [![Open 16S Short vs Long Benchmark in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/josruirod/BIO638-2026-Dec/blob/main/notebooks/04_16S_Short_vs_Long_Reads_Benchmark.ipynb)
- **Pre-Computed `QIIME 2` (`.qzv` / `.qza`) & `Emu` Outputs:** **[`data/16s_short_vs_long/qiime2_results/`](data/16s_short_vs_long/qiime2_results/)** *(drag `.qzv` files onto [view.qiime2.org](https://view.qiime2.org))* & **[`data/16s_short_vs_long/emu_results/`](data/16s_short_vs_long/emu_results/)** *(upload directly into [exploreMetaTax](https://shiny-public.fgcz.uzh.ch/app/exploreMetaTax))*

---

## Day 4 (Dry-Lab Day 2): Assembly-Based Shotgun Metagenomics (`Metagenome-Atlas`)

Follow **[Practical 3 — Metagenome-Atlas Slides](lectures/practicals/Practical_3_MetagenomeAtlas.pdf)**.

### Step 1: Log In to the FGCZ Linux Cluster
- **[Cluster Login Guide — macOS & Linux](lectures/practicals/cluster_mac_linux.md)**
- **[Cluster Login Guide — Windows 10 / 11](lectures/practicals/cluster_windows.md)**

Once connected to your assigned compute node and scratch folder, your prompt will look similar to:
![Cluster prompt](pictures/cluster_location_scshot.png)

<img src="pictures/bashcheetsheet.png" width="320" alt="Bash cheat sheet">

### Step 2: Metagenome-Atlas Part 1 (Assembly, Binning & Gene Catalog on the Cluster)
- Interactive tutorial & quiz: **[https://shiny-public.fgcz.uzh.ch/app/atlas_tutorial](https://shiny-public.fgcz.uzh.ch/app/atlas_tutorial)**
  - *Command note:* When extracting `test_reads.tar.gz`, run `tar xzf test_reads.tar.gz` (single `z`).
  - Pre-computed reference files in this repo: [Assembly Report HTML](https://josruirod.github.io/BIO638-2026-Dec/data/assembly_report.html) | [Assembly Graph (`Bandage` `.gfa`)](data/assembly_graph_with_scaffolds.gfa)

### Step 3: Metagenome-Atlas Part 2 (MAG Quality, GTDB Taxonomy & DRAM Pathways in R)
- Interactive quiz: **[https://shiny-public.fgcz.uzh.ch/app/atlas_tutorial2](https://shiny-public.fgcz.uzh.ch/app/atlas_tutorial2)**
- Perform all analyses and plots in our updated Google Colab workbook:  
  [![Open Metagenome-Atlas Part 2 in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/josruirod/BIO638-2026-Dec/blob/main/notebooks/03_MetaVizAtlas_TutorialPart2.ipynb)
  - *GTDB Lookup Tip:* `MAG03` (`NM07-P-09 sp004793925` in GTDB r207) has since been formally named *Leptogranulimonas caecicola* (`GCF_004793925.1`) in recent GTDB releases—select **Taxon History** on [gtdb.ecogenomic.org](https://gtdb.ecogenomic.org/) when looking up the legacy name `NM07-P-09`.
- Upstream reference tutorial: [https://github.com/metagenome-atlas/Tutorial](https://github.com/metagenome-atlas/Tutorial)

---

## Day 5 (Dry-Lab Day 3): Assembly-Free Profiling (`Kraken2`) & Metatranscriptomics (`SAMSA2`)

### 1. Assembly-Free Taxonomic Profiling (`Kraken2` & `exploreMetaTax`)
- Slides: **[Practical 4 — Kraken2](lectures/practicals/Practical_4_Kraken.pdf)**
- Part A (SUSHI): Run `Kraken2` + `Krona` on the Metagenome-Atlas mock/test reads (2 species expected in `sample1`, 3 species in `sample2`).

<details>
  <summary><strong>Click to check expected species in Sample 1 & Sample 2</strong></summary>

  1. **Sample 1:** *Mesomycoplasma hyorhinis* (shown as *Mycoplasma hyorhinis* in older MiniKraken DBs), *Streptococcus thermophilus*
  2. **Sample 2:** *Mesomycoplasma hyorhinis* (*Mycoplasma hyorhinis*), *Ureaplasma urealyticum*, *Streptococcus thermophilus*
</details>

- Part B (Database & Confidence Benchmark): Download the 18 pig-gut Kraken2 8-column minimizer reports in **[`lectures/practicals/k2_reports_to_compare/`](lectures/practicals/k2_reports_to_compare/)** (`cnt` = `core_nt`, `gt` = `GTDB`, `p` = `PlusPFP` across confidence thresholds `0.0`, `0.2`, `0.5`) and explore them interactively in **[exploreMetaTax](https://shiny-public.fgcz.uzh.ch/app/exploreMetaTax)**.

---

### 2. Forensic Metagenomics Capstone: Re-Analyzing the Retracted Cancer Microbiome Study (`Practical 4C`)

How can subtle host-filtering omissions, contaminated reference genomes, and supervised batch normalization create an illusory "pan-cancer microbiome"? We perform a hands-on forensic re-analysis of **Poore et al. (*Nature* 2020, retracted June 2024)** and **Gihawi, Ge, Lu, ..., Pertea & Salzberg (*mBio* 2023)**:

- **Slides:** **[Practical 4C — Cancer Microbiome Forensics Slides (`.pptx`)](lectures/practicals/Practical_4C_Poore_Forensics.pptx)** | **Worksheet:** **[Practical 4C Worksheet](worksheets/Practical_4C_Poore_Forensics_Worksheet.md)**
- **Part 1 (15 min — Plasma `cfDNA` Minimizer Forensics in `exploreMetaTax`):** Download the 18 Kraken2 8-column reports in **[`lectures/practicals/k2_poore_forensics/`](lectures/practicals/k2_poore_forensics/)** (6 real Poore et al. `"hg19-filtered"` plasma cfDNA samples classified against `00_unscreened` vs. `00_t2t_clean` & `02_t2t_clean` with Human `T2T-CHM13v2.0`) and inspect them in **[exploreMetaTax](https://shiny-public.fgcz.uzh.ch/app/exploreMetaTax)**.
- **Part 2 (20 min — Matched TCGA Tumor & `Voom-SNM` Detective Workbook in Colab):**  
  [![Open Cancer Microbiome Forensics in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/josruirod/BIO638-2026-Dec/blob/main/notebooks/05_Poore_Cancer_Microbiome_Forensics.ipynb)

---

### 3. Metatranscriptomics (`SAMSA2` Bacterial Vaginosis Case Study)
- Slides: **[Practical 5 — SAMSA2](lectures/practicals/Practical_5_Samsa2.pdf)**
- Run `PostSamsa2AnalysisApp` on SUSHI and discuss the biological questions below:
  1. Is species and functional diversity (richness & evenness) higher before or after metronidazole therapy, and do responders and non-responders show the same trajectory?
  2. Which species dominate before vs. after treatment, and can baseline (`t1`) composition help explain treatment failure?
  3. How do species-specific transcript `log2FoldChange` shifts compare with 16S rRNA amplicon profiles—and why do DNA amplicon and RNA transcriptomic views differ?
     ![16S vs Metatranscriptomics](pictures/Metatranscriptomics_16S.png)
  4. Which SEED functional subsystems are upregulated or downregulated after successful cure vs. non-response—and how would paired shotgun DNA help separate *taxonomic abundance shifts* from *per-cell transcriptional regulation*?
