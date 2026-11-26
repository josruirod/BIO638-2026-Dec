# Practical 3 Worksheet — Genome-Resolved Metagenomics (`Metagenome-Atlas`)

**Course:** BIO638 — Next Generation Sequencing Applied to Metagenomics (FGCZ, Dec 2026)  
**Slides:** [`Practical_3_MetagenomeAtlas.pdf`](../lectures/practicals/Practical_3_MetagenomeAtlas.pdf)

---

## Part 1: Assembly, Binning & Gene Catalog on the FGCZ Linux Cluster
**Cluster Guides:** [macOS / Linux](../lectures/practicals/cluster_mac_linux.md) | [Windows 10/11](../lectures/practicals/cluster_windows.md)  
**Interactive Tutorial:** **[https://shiny-public.fgcz.uzh.ch/app/atlas_tutorial](https://shiny-public.fgcz.uzh.ch/app/atlas_tutorial)**

> **Command Tip:** When extracting `test_reads.tar.gz` in the Initialisation section, use `tar xzf test_reads.tar.gz` (single `z`).

| # | Topic | Question | Your Answer |
| :--- | :--- | :--- | :--- |
| **1** | Initialisation | Which `atlas` subcommand initializes a new project from FASTQ reads? | `________________` |
| **2** | Initialisation | With the default `config.yaml`, what is the maximum memory limit (`mem`)? | `________________` |
| **3** | Run atlas | How many Snakemake rules/steps are scheduled in `--dryrun`? | `________________` |
| **4** | QC + Assembly | How many QC FASTQ files are produced per paired-end sample, and what is in the 3rd file? | `________________` |
| **5** | Binning | What is the name of the first contig in `sample2/binning/maxbin/cluster_attribution.tsv`? | `________________` |
| **6** | Binning | Into which MaxBin2 bin is the longest contig of `sample2` placed? | `________________` |
| **7** | Binning | Is finding stretches of `'NNN'`s inside a bin's FASTA sequence a good or bad sign—and why do they occur? | `________________` |
| **8** | Investigate bins | Across both `sample1` and `sample2`, how many distinct bacterial species are present (via `sendsketch.sh`)? | `________________` |
| **9** | Gene catalog | Total non-redundant genes in `Genecatalog/gene_catalog.faa`, and how many originate from `sample2`? | `________________` |

---

## Part 2: MAG Quality, GTDB Taxonomy & DRAM Pathways in R
**Interactive Quiz:** **[https://shiny-public.fgcz.uzh.ch/app/atlas_tutorial2](https://shiny-public.fgcz.uzh.ch/app/atlas_tutorial2)**  
**Colab Workbook:** [`notebooks/03_MetaVizAtlas_TutorialPart2.ipynb`](../notebooks/03_MetaVizAtlas_TutorialPart2.ipynb) *(14 C57BL/6 mouse fecal metagenomes: `HF` high-fat diet vs. `chow` control)*

> **GTDB Web Lookup Note (Q5):** `MAG03` (`NM07-P-09 sp004793925` in GTDB r207) was formally renamed *Leptogranulimonas caecicola* (`GCF_004793925.1`) in recent GTDB releases. Select **Taxon History** in the search bar on `https://gtdb.ecogenomic.org/` when searching `NM07-P-09`.

| # | Topic | Question | Your Answer |
| :--- | :--- | :--- | :--- |
| **1** | Output files | Total number of dereplicated MAGs (`genomes/`)? | `________________` |
| **2** | Taxonomy | Which GTDB phyla contain the most MAGs? *(note GTDB split of Firmicutes!)* | `________________` |
| **3** | Taxonomy | How many MAGs have formally named Latin binomial species (excluding `sp00...` placeholders and `NA`)? | `________________` |
| **4** | MAG quality | Which MAG/species has the highest CheckM quality score (`Completeness - 5 × Contamination`)? | `________________` |
| **5** | Look up in GTDB | How many GTDB species representatives appeared under `NM07-P-09` (in GTDB r207 / Taxon History)? | `________________` |
| **6** | Look up in GTDB | Based on its phylum (*Actinobacteriota* / *Actinomycetota*), is it Gram-positive or Gram-negative? | `________________` |
| **7** | Look up in GTDB | Beyond marker-gene completeness (CheckM), what independent evidence confirms a MAG is a real genome? | `________________` |
| **8** | Quantification | Which species (`MAG29`) has the highest cumulative relative abundance across all mouse samples? | `________________` |
| **9** | Differential abundance | Approximate relative body-weight increase (%) in high-fat diet (`HF`) mice vs. `chow` controls? | `________________` |
| **10** | Differential abundance | Major Phylum-level shifts in `HF` vs. `chow` diet? | `________________` |
| **11** | Differential abundance | Major Family-level shifts in `HF` vs. `chow` diet? | `________________` |
| **12** | Functional differences | Which core KEGG modules (`step_coverage > 0.8`) are present at ~100% abundance across all samples? | `________________` |
