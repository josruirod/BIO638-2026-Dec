# BIO638 — Next Generation Sequencing Applied to Metagenomics (December 2026)

Welcome to the **December 2026** edition of **BIO638** at the **Functional Genomics Center Zurich (FGCZ / UZH / ETHZ)**!

## Quick Links
- **[Course Schedule (`.pdf`)](Schedule_Bio638_Dec_2026.pdf)**
- **[Lecture Slides](lectures/)** (`.pdf`)
- **[Practical Slides & Guides](lectures/practicals/)**
- **[Google Colab Notebooks](notebooks/)**
- **[Student Practical Worksheets (`worksheets/`)](worksheets/)**
- **B-Fabric Course Project (`p44069`):** [https://fgcz-bfabric.uzh.ch/bfabric/project/show.html?id=44069](https://fgcz-bfabric.uzh.ch/bfabric/project/show.html?id=44069)

> **Course Structure:** Days 1–2 cover wet-lab library preparation and sequencing (Illumina NextSeq 2000 16S amplicons & Oxford Nanopore PromethION long reads). Days 3–5 below cover the dry-lab bioinformatics curriculum (`@ FGCZ Y59-G32/34`).

### Dry-Lab Schedule Overview (Days 3–5)

| Day | Time | Session |
| :---: | :---: | :--- |
| **Day 3** | `09:00–10:30` | **Lecture 1:** Sequencing data file format and QC; Introduction to SUSHI |
| **Day 3** | `10:45–12:00` | **Practical 1:** Data QC |
| **Day 3** | `13:00–14:15` | **Lecture 2:** 16S data analysis |
| **Day 3** | `14:30–16:00` | **Practical 2:** 16S data analysis with QIIME 2 & R |
| **Day 3** | `16:00–16:45` | **Practical 2b:** Short-read vs. long-read 16S analyses |
| **Day 4** | `09:00–10:00` | **Lecture 3:** Introduction to shotgun metagenomics |
| **Day 4** | `10:15–12:00` | **Practical 3:** Metagenomic data analysis with Metagenome-Atlas Part 1 |
| **Day 4** | `13:00–14:15` | **Practical 3b:** Metagenomic data analysis with Metagenome-Atlas Part 2 |
| **Day 4** | `14:15–15:00` | **Project discussion / Data analysis consultation** |
| **Day 4** | `15:15–16:00` | **Guest talk:** Dr Jonas Grossmann (FGCZ-ETHZ/UZH) |
| **Day 4** | `16:00–16:45` | **FGCZ Lab Tour** |
| **Day 5** | `09:00–10:15` | **Lecture 4 / Practical 4:** Assembly-free approach to shotgun metagenomics |
| **Day 5** | `10:15–11:15` | **Guest talk:** Dr Julia Castillo-González (UNIL/CHUV) |
| **Day 5** | `11:30–12:15` | **Practical 4b:** Cancer microbiome case study |
| **Day 5** | `13:15–14:15` | **Lecture 5:** Introduction to metatranscriptomics |
| **Day 5** | `14:30–15:30` | **Practical 5:** Metatranscriptomics data analysis with SAMSA2 |
| **Day 5** | `15:30–15:45` | **Course wrap-up & feedback** |

---

### Student Course SUSHI & Compute Node Assignments (`p44069`)

Each participant has a dedicated **Course SUSHI Tutorial Project** (`https://fgcz-course1.bfabric.org/`, used in Practicals 1, 4A & 5 — no password required; select your project number in the top-right box) and a dedicated **FGCZ Compute Node** (used via SSH in Practical 3):

| B-Fabric Username | Course SUSHI Project (`fgcz-course1.bfabric.org`) | Compute Node (Practical 3) | Scratch Working Directory |
| :--- | :---: | :---: | :--- |
| **`currle`** | **`8001`** | `fgcz-h-901` | `/scratch/p44069/currle/WD` |
| **`karindadelacruz`** | **`8002`** | `fgcz-h-902` | `/scratch/p44069/karindadelacruz/WD` |
| **`kleinknecht`** | **`8003`** | `fgcz-h-903` | `/scratch/p44069/kleinknecht/WD` |
| **`pirminmue`** | **`8004`** | `fgcz-h-904` | `/scratch/p44069/pirminmue/WD` |
| **`eriped`** | **`8005`** | `fgcz-h-905` | `/scratch/p44069/eriped/WD` |
| **`ksrisa`** | **`8006`** | `fgcz-h-906` | `/scratch/p44069/ksrisa/WD` |

---

## Day 3 (Dry-Lab Day 1): Sequence QC & 16S rRNA Amplicon Analysis

### Practical 1: SUSHI & Raw Read Quality Control (`FastQC` / `MultiQC`)
1. Open the FGCZ course SUSHI instance: **[https://fgcz-course1.bfabric.org/](https://fgcz-course1.bfabric.org/)**
   ![SUSHI entry page](pictures/sushi_entry_page.png)
2. In the top-right **Project** box, enter or select **your assigned Course SUSHI Project** (`8001`–`8006`, see assignment table above) and click **DataSets**.
3. Open `p44069_Dec2026` (our December 2026 course wet-lab Illumina NextSeq 2000 16S amplicon run) or `16S_EarthMicrobiome`, and follow **[Practical 1 — FastQC Slides](lectures/practicals/Practical_1_FastQC.pdf)** ([Worksheet](worksheets/Practical_1_FastQC_Worksheet.md)) to launch **`FastqcApp`** (`showNativeReports = true`).
   - **Discussion questions:** Do read counts and duplication rates vary across samples? Is adapter contamination or 3' quality drop-off detected?

---

### Practical 2: 16S rRNA Amplicon Processing & Visualization (`QIIME 2` + `R`)

We analyse human microbiome samples across four body sites (*gut, tongue, left palm, right palm*) from the Earth Microbiome / Moving Pictures study using **QIIME 2 (`2026.1`)** (documentation: [https://amplicon-docs.qiime2.org/en/stable/](https://amplicon-docs.qiime2.org/en/stable/)) | **[Worksheet](worksheets/Practical_2_16S_QIIME2_Worksheet.md)**.

- **Part I — Read Importing, DADA2 Denoising, Phylogeny, Greengenes2/SILVA Taxonomy & ANCOM-BC:**  
  [![Open Read Processing in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/josruirod/BIO638-2026-Dec/blob/main/notebooks/01_QIIME2_Read_Processing.ipynb)

- **Part II — Publication Figures, Alpha/Beta PERMANOVA & Consensus Differential Abundance in R (`phyloseq`, `ANCOM-BC`, `DESeq2`, `edgeR`):**  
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

### Practical 2b: Short-Read vs. Long-Read 16S Analyses (`QIIME 2` & `Emu`)

Directly building on Practical 2 (`QIIME 2`) and your Days 1–2 wet-lab sequencing runs, we benchmark partial Illumina short reads (`QIIME 2 DADA2` + `Greengenes2`) against full-length Oxford Nanopore `V1–V9` (`~1,500 bp`) reads (`QIIME 2 DADA2` test vs. `QIIME 2 VSEARCH + RESCRIPt` OTUs vs. **[Emu](https://github.com/treangenlab/emu)** Expectation-Maximization) sequenced from the **exact same reference standards** (`ZymoBIOMICS D6300`, `ZymoGutStd D6331`, and `HumanFecalRef`):

- **Slides:** **[Practical 2b — SR vs. LR 16S Slides](lectures/practicals/Practical_2b_16S_SR_vs_LR.pdf)** | **Worksheet:** **[Practical 2b Worksheet](worksheets/Practical_2b_16S_SR_vs_LR_Worksheet.md)**
- **Interactive Benchmark in Google Colab (`QIIME 2 2026.1` + `Emu`):**  
  [![Open 16S Short vs Long Benchmark in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/josruirod/BIO638-2026-Dec/blob/main/notebooks/02b_16S_Short_vs_Long_Reads.ipynb)
- **Pre-Computed `QIIME 2` (`.qzv` / `.qza`) & `Emu` Outputs:** **[`data/16s_short_vs_long/qiime2_results/`](data/16s_short_vs_long/qiime2_results/)** *(drag `.qzv` files onto [view.qiime2.org](https://view.qiime2.org))* & **[`data/16s_short_vs_long/emu_results/`](data/16s_short_vs_long/emu_results/)** *(upload directly into [exploreMetaTax](https://shiny-public.fgcz.uzh.ch/app/exploreMetaTax))*

---

## Day 4 (Dry-Lab Day 2): Assembly-Based Shotgun Metagenomics (`Metagenome-Atlas`)

Follow **[Practical 3 — Metagenome-Atlas Slides](lectures/practicals/Practical_3_MetagenomeAtlas.pdf)** ([Worksheet](worksheets/Practical_3_MetagenomeAtlas_Worksheet.md)).

### Practical 3: Metagenome-Atlas Part 1 (Cluster Login, Assembly, Binning & Gene Catalog)
- **[Cluster Login Guide — macOS & Linux](lectures/practicals/cluster_mac_linux.md)**
- **[Cluster Login Guide — Windows 10 / 11](lectures/practicals/cluster_windows.md)**

Once connected to your assigned compute node and scratch folder, your prompt will look similar to:
![Cluster prompt](pictures/cluster_location_scshot.png)

<img src="pictures/bashcheetsheet.png" width="320" alt="Bash cheat sheet">

- Interactive tutorial & quiz: **[https://shiny-public.fgcz.uzh.ch/app/atlas_tutorial](https://shiny-public.fgcz.uzh.ch/app/atlas_tutorial)**
  - *Command note:* When extracting `test_reads.tar.gz`, run `tar xzf test_reads.tar.gz` (single `z`).
  - Pre-computed reference files in this repo: [Assembly Report HTML](https://josruirod.github.io/BIO638-2026-Dec/data/assembly_report.html) | [Assembly Graph (`Bandage` `.gfa`)](data/assembly_graph_with_scaffolds.gfa)

### Practical 3b: Metagenome-Atlas Part 2 (MAG Quality, GTDB Taxonomy & DRAM Pathways in R)
- Interactive quiz: **[https://shiny-public.fgcz.uzh.ch/app/atlas_tutorial2](https://shiny-public.fgcz.uzh.ch/app/atlas_tutorial2)**
- Perform all analyses and plots in our updated Google Colab workbook:  
  [![Open Metagenome-Atlas Part 2 in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/josruirod/BIO638-2026-Dec/blob/main/notebooks/03_MetaVizAtlas_TutorialPart2.ipynb)
  - *GTDB Lookup Tip:* `MAG03` (`NM07-P-09 sp004793925` in GTDB r207) has since been formally named *Leptogranulimonas caecicola* (`GCF_004793925.1`) in recent GTDB releases—select **Taxon History** on [gtdb.ecogenomic.org](https://gtdb.ecogenomic.org/) when looking up the legacy name `NM07-P-09`.
- Upstream reference tutorial: [https://github.com/metagenome-atlas/Tutorial](https://github.com/metagenome-atlas/Tutorial)

---

## Day 5 (Dry-Lab Day 3): Assembly-Free Profiling (`Kraken2`) & Metatranscriptomics (`SAMSA2`)

### Practical 4: Assembly-Free Taxonomic Profiling (`Kraken2` & `exploreMetaTax`)
- Slides: **[Practical 4 — Kraken2](lectures/practicals/Practical_4_Kraken.pdf)** ([Worksheet](worksheets/Practical_4_Kraken2_Worksheet.md))
- Part A (Course SUSHI, Project `8001`–`8006`): Open **`MetaAtlas_data`** and launch **`KrakenApp`** (`paired = true`, `krakenDBOpt = minikraken_8GB_20200312` or `Standard-8`) to generate `Kraken2` reports + `Krona` charts on the Metagenome-Atlas mock/test reads (2 species expected in `sample1`, 3 species in `sample2`).

<details>
  <summary><strong>Click to check expected species in Sample 1 & Sample 2</strong></summary>

  1. **Sample 1:** *Mesomycoplasma hyorhinis* (shown as *Mycoplasma hyorhinis* in older MiniKraken DBs), *Streptococcus thermophilus*
  2. **Sample 2:** *Mesomycoplasma hyorhinis* (*Mycoplasma hyorhinis*), *Ureaplasma urealyticum*, *Streptococcus thermophilus*
</details>

- Part B (Database & Confidence Benchmark): Download the 18 pig-gut Kraken2 8-column minimizer reports in **[`lectures/practicals/k2_reports_to_compare/`](lectures/practicals/k2_reports_to_compare/)** (`cnt` = `core_nt`, `gt` = `GTDB`, `p` = `PlusPFP` across confidence thresholds `0.0`, `0.2`, `0.5`) and explore them interactively in **[exploreMetaTax](https://shiny-public.fgcz.uzh.ch/app/exploreMetaTax)**.

---

### Practical 4b: Cancer Microbiome Case Study

How can incomplete host filtering, contaminated reference genomes, and supervised batch normalization create an illusory "pan-cancer microbiome"? We examine real sequencing reads and count matrices from **Poore et al. (*Nature* 2020, retracted June 2024)** and **Gihawi, Ge, Lu, ..., Pertea & Salzberg (*mBio* 2023)**:

- **Slides:** **[Practical 4b — Cancer Microbiome Case Study Slides](lectures/practicals/Practical_4b_Cancer_Microbiome_Case_Study.pdf)** | **Worksheet:** **[Practical 4b Worksheet](worksheets/Practical_4b_Cancer_Microbiome_Case_Study_Worksheet.md)**
- **Part 1 (15 min — Plasma `cfDNA` Minimizer Analysis in `exploreMetaTax`):** Download the 18 Kraken2 8-column reports in **[`lectures/practicals/k2_cancer_microbiome/`](lectures/practicals/k2_cancer_microbiome/)** (6 real Poore et al. `"hg19-filtered"` plasma cfDNA samples classified against `00_unscreened` vs. `00_t2t_clean` & `02_t2t_clean` with Human `T2T-CHM13v2.0`) and inspect them in **[exploreMetaTax](https://shiny-public.fgcz.uzh.ch/app/exploreMetaTax)**.
- **Part 2 (20 min — Matched TCGA Tumor & `Voom-SNM` Case Study in Colab):**  
  [![Open Cancer Microbiome Case Study in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/josruirod/BIO638-2026-Dec/blob/main/notebooks/04b_Cancer_Microbiome_Case_Study.ipynb)

---

### Practical 5: Metatranscriptomics (`SAMSA2` Bacterial Vaginosis Case Study)
- Slides: **[Practical 5 — SAMSA2](lectures/practicals/Practical_5_Samsa2.pdf)** ([Worksheet](worksheets/Practical_5_SAMSA2_Worksheet.md))
- In your assigned Course SUSHI project (`8001`–`8006`), open **`Samsa2_VaginalMicrobiome_response`** and **`Samsa2_VaginalMicrobiome_noresponse`**, run **`PostSamsa2AnalysisApp`** (`grouping = Medication`, `sampleGroup = after`, `refGroup = before`), and discuss the biological questions below:
  1. Is species and functional diversity (richness & evenness) higher before or after metronidazole therapy, and do responders and non-responders show the same trajectory?
  2. Which species dominate before vs. after treatment, and can baseline (`t1`) composition help explain treatment failure?
  3. How do species-specific transcript `log2FoldChange` shifts compare with 16S rRNA amplicon profiles—and why do DNA amplicon and RNA transcriptomic views differ?
     ![16S vs Metatranscriptomics](pictures/Metatranscriptomics_16S.png)
  4. Which SEED functional subsystems are upregulated or downregulated after successful cure vs. non-response—and how would paired shotgun DNA help separate *taxonomic abundance shifts* from *per-cell transcriptional regulation*?
