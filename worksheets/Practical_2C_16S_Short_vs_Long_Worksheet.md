# Practical 2C Worksheet — Short-Read (Illumina) vs. Long-Read (Oxford Nanopore) 16S rRNA Benchmarking

**Course:** BIO638 — Next Generation Sequencing Applied to Metagenomics (FGCZ, Dec 2026)  
**Slides:** [`Practical_2C_16S_Short_vs_Long.pptx`](../lectures/practicals/Practical_2C_16S_Short_vs_Long.pptx)  
**Notebook:** [`notebooks/04_16S_Short_vs_Long_Reads_Benchmark.ipynb`](../notebooks/04_16S_Short_vs_Long_Reads_Benchmark.ipynb)  
**Datasets:** Paired Illumina MiSeq (`2×300 bp`, `V3–V4`) & Oxford Nanopore MinION (`~1,500 bp`, full-length `V1–V9`) reads from identical DNA standards (`ZymoD6300`, `ZymoGutStd D6331`, `HumanFecalRef`)

---

## Part 1: Amplicon Read Length & Effective Phred Quality (`Part 1` in Colab)
Open [`notebooks/04_16S_Short_vs_Long_Reads_Benchmark.ipynb`](../notebooks/04_16S_Short_vs_Long_Reads_Benchmark.ipynb) in Google Colab (`File > Save a copy in Drive`), execute the setup and FASTQ summary cells, and record your observations:

| Sequencing Run | Read Count | Median Length (`bp`) | Median Effective Phred (`Q`) | Approx. Per-Base Error Rate ($10^{-Q/10}$) |
| :--- | :---: | :---: | :---: | :---: |
| **`Illumina R1 (Short)`** | | | | |
| **`Illumina R2 (Short)`** | | | | |
| **`ONT V1–V9 (Long)`** | | | | |

1. **Checkpoint Q1 (Quality vs. Information Content):**
   - Why does `Illumina R2` have lower effective Phred quality than `Illumina R1`?
   - Why can a `~1,500 bp` Nanopore read at lower per-base Phred quality still achieve **higher species-level taxonomic specificity** than a `300 bp` Q35 Illumina read?
   - *Your notes:* `____________________________________________________________________`

---

## Part 2: Ground-Truth Benchmark on `ZymoBIOMICS D6300` (8 Defined Bacterial Species)
Run **Part 3** of the Colab notebook (comparing `vsearch + Emu` short-read vs. `Emu` Nanopore long-read profiles against the 8 known `ZymoD6300` species):

| Platform / Pipeline | Total Species Reported | True Positives (`/ 8`) | False Positives (`FP`) | Species Precision (`%`) | L1 Error vs. Theoretical 16S `%` |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Illumina `V3–V4` (`2×300 bp`)** | | | | | |
| **Nanopore `V1–V9` (`~1,500 bp`)** | | | | | |

2. **Taxonomic Spillover (`FP` Analysis):**
   - Which **false-positive species** appear in the Illumina `V3–V4` profile of `ZymoD6300`, and which true mock species did they "spill over" from? Why does spanning all 9 hypervariable regions (`V1–V9`) eliminate them?
   - *Your notes:* `____________________________________________________________________`

3. **16S Operon Copy Number (`rrn`) & Genome Size Bias:**
   - Every bacterial genome in `ZymoD6300` was mixed at **equal `12.5%` genomic DNA mass**, yet in raw 16S reads *Bacillus subtilis* is ~5–6× more abundant than *Pseudomonas aeruginosa* on **both** Illumina and Nanopore! Why?
   - What happens to the L1 abundance error against `12.5%` equimolar genomic DNA after normalizing Nanopore counts by `rrn_copies` and `genome_Mb`? Why is `rrn` copy-number correction hard or noisy on unknown environmental samples?
   - *Your notes:* `____________________________________________________________________`

---

## Part 3: Complex Gut Microbiomes (`ZymoGutStd D6331` & `HumanFecalRef`)
Run **Part 4** of the notebook (and optionally upload the `data/16s_short_vs_long/emu_results/*_rel-abundance.tsv` files into **[exploreMetaTax](https://shiny-public.fgcz.uzh.ch/app/exploreMetaTax)** under `Emu`):

4. **Same DNA Tube, Different Species Richness & *E. coli* Abundance:**
   - How many total species are reported by Illumina `V3–V4` vs. Nanopore `V1–V9` on `ZymoGutStd` and on `HumanFecalRef`?
   - On the exact same `ZymoGutStd` QIAGEN DNA extraction tube, compare the reported relative abundance of *Escherichia coli* between Illumina `V3–V4` and Nanopore `V1–V9`. What technical factors explain the discrepancy?
   - *Your notes:* `____________________________________________________________________`

5. **Study Design Decision:** When would you recommend **Illumina short-read 16S (`V3–V4` / `V4`)**, **Oxford Nanopore full-length 16S (`V1–V9` / `16S-ITS-23S`)**, or **shotgun metagenomics** for a new FGCZ microbiome project?
   - *Your notes:* `____________________________________________________________________`
