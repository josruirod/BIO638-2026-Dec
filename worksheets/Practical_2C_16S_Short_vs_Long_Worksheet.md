# Practical 2C Worksheet — Short-Read (Illumina) vs. Long-Read (Oxford Nanopore) 16S Benchmarking (`QIIME 2` & `Emu`)

**Course:** BIO638 — Next Generation Sequencing Applied to Metagenomics (FGCZ, Dec 2026)  
**Slides:** [`Practical_2C_16S_Short_vs_Long.pptx`](../lectures/practicals/Practical_2C_16S_Short_vs_Long.pptx)  
**Notebook:** [`notebooks/04_16S_Short_vs_Long_Reads_Benchmark.ipynb`](../notebooks/04_16S_Short_vs_Long_Reads_Benchmark.ipynb)  
**QIIME 2 `.qzv` Visualizations:** [`data/16s_short_vs_long/qiime2_results/`](../data/16s_short_vs_long/qiime2_results/) *(drag onto **[https://view.qiime2.org](https://view.qiime2.org)**)*

---

## Part 1: Read Length, Effective Phred Quality & Zero-Error Probability (`Part 1` in Colab)
Open [`notebooks/04_16S_Short_vs_Long_Reads_Benchmark.ipynb`](../notebooks/04_16S_Short_vs_Long_Reads_Benchmark.ipynb) in Google Colab (`File > Save a copy in Drive`), execute **Part 1**, and record your values:

| Sequencing Run | Median Length (`bp`) | Median Effective Phred (`Q`) | Median Error Rate ($P_e$) | $P(\text{0 errors across entire read})$ |
| :--- | :---: | :---: | :---: | :---: |
| **`Illumina R1 (Short)`** | | | | |
| **`Illumina R2 (Short)`** | | | | |
| **`ONT V1–V9 (Long)`** | | | | |

1. **Checkpoint Q1 & Q2 (`QIIME 2 DADA2` on Short Reads vs. Nanopore vs. PacBio HiFi):**
   - Compare `illumina_dada2_stats.qzv` vs. `ont_dada2_stats.qzv` (or the printed `Part 2` table): what `% of input non-chimeric` reads survived `qiime dada2 denoise-single` on **Illumina** (`________%`) vs. **Nanopore `V1–V9`** (`________%`)?
   - Using $P(\text{0 errors})$ above, explain *why* `DADA2` succeeds on **Illumina** and **PacBio HiFi** (`>Q30` CCS, Lecture 2 Slide 67) yet discards ~99.8–99.96% of single-pass **Oxford Nanopore** reads:
   - *Your notes:* `____________________________________________________________________`

---

## Part 2: 3-Way `ZymoBIOMICS D6300` Benchmark (`QIIME 2` Short vs. `QIIME 2` ONT `VSEARCH` vs. `Emu` ONT)
Run **Part 3** of the Colab notebook (and optionally inspect `illumina_taxa_barplot.qzv` vs. `ont_denovo98_taxa_barplot.qzv` on `view.qiime2.org`):

| Pipeline | Mock Genera Resolved (`/ 8`, `L6`) | `%` Unresolved at Species (`L7`) | Exact Mock Species (`/ 8`, `L7`) | False-Positive Species (`FP`) |
| :--- | :---: | :---: | :---: | :---: |
| **1. Illumina Short — `QIIME 2` (`DADA2` + `Greengenes2`)** | | | | |
| **2. Nanopore `V1–V9` — `QIIME 2` (`VSEARCH` 98% OTUs + `RESCRIPt` + `GG2`)** | | | | |
| **3. Nanopore `V1–V9` — `Emu` (`minimap2` + Expectation-Maximization)** | | | | |

2. **Orientation & Taxonomic Resolution:**
   - Why did we need `qiime rescript orient-seqs` (or `--p-strand both`) before classifying Nanopore ligation amplicons in `QIIME 2`?
   - Which 2 mock genera could `QIIME 2` not resolve at Genus level (`L6`) on short Illumina reads, and why did `QIIME 2 VSEARCH` rescue **`8 / 8` genera** on Nanopore `V1–V9` while `Emu` resolved **`8 / 8` exact species (`0` FP)**?
   - *Your notes:* `____________________________________________________________________`

3. **`16S` Operon Copy Number (`rrn`) & Genome Size Normalization:**
   - Why is *Bacillus subtilis* ~6.7× more abundant than *Pseudomonas aeruginosa* in raw full-length 16S reads despite equimolar `12.5%` genomic DNA input? What happens to the L1 error vs. `12.5%` gDNA after normalizing by `rrn_copies` and `genome_Mb`?
   - *Your notes:* `____________________________________________________________________`

---

## Part 3: Complex Gut Microbiomes (`ZymoGutStd D6331` & `HumanFecalRef`)
Run **Part 4** of the notebook (comparing identical DNA extraction tubes across all 3 pipelines):

4. **Species-Level Resolution on Real Gut Communities:**
   - What percentage of reads remain **unresolved at Species level (`s__`)** in `QIIME 2` on Illumina short reads vs. Nanopore `V1–V9` (`QIIME 2 VSEARCH` and `Emu`) for `ZymoGutStd` and `HumanFecalRef`?
   - Look at *Escherichia coli* in `ZymoGutStd`: how is it classified in Illumina `QIIME 2` vs. Nanopore `QIIME 2 VSEARCH` vs. `Emu`?
   - *Your notes:* `____________________________________________________________________`

5. **Project Design Synthesis:** When would you choose **Illumina Short-Read 16S (`QIIME 2 + DADA2`)**, **PacBio HiFi 16S (`QIIME 2 + DADA2 denoise-ccs`)**, **Nanopore Full-Length 16S (`QIIME 2 VSEARCH` / `Emu`)**, or **Shotgun Metagenomics**?
   - *Your notes:* `____________________________________________________________________`
