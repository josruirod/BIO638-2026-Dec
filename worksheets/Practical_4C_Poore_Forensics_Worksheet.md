# Practical 4C Worksheet — Forensic Re-Analysis of the Retracted Cancer Microbiome Study

**Course:** BIO638 — Next Generation Sequencing Applied to Metagenomics (FGCZ, Dec 2026)  
**Slides:** [`Practical_4C_Poore_Forensics.pptx`](../lectures/practicals/Practical_4C_Poore_Forensics.pptx)  
**Case Study:** Poore et al., *Nature* 2020 (*retracted June 2024*) & Gihawi, Ge, Lu, ..., Pertea & Salzberg, *mBio* 2023 (`10.1128/mbio.01607-23`)  
**Platforms:** **[exploreMetaTax](https://shiny-public.fgcz.uzh.ch/app/exploreMetaTax)** (Part 1) & **[Google Colab Workbook `05`](../notebooks/05_Poore_Cancer_Microbiome_Forensics.ipynb)** (Part 2)

---

## Part 1: Kraken2 Minimizer Forensics on Real Plasma `cfDNA` (`exploreMetaTax`, ~15 min)
Download the 18 Kraken2 8-column minimizer reports from [`lectures/practicals/k2_poore_forensics/`](../lectures/practicals/k2_poore_forensics/) (generated from 6 real Poore et al. ENA `"hg19-filtered"` plasma cell-free DNA FASTQ files: 2 Prostate Cancer `PC_patient*`, 2 Cancer Cohort B `Cancer_cohortB*`, and 2 Healthy Controls `Healthy_ctrl*`) and upload them into **[exploreMetaTax](https://shiny-public.fgcz.uzh.ch/app/exploreMetaTax)**.

**Naming key:** `{Sample}_{Confidence}_{Database}.txt`
- `00_unscreened`: `conf = 0.0`, microbial DB **without** human reference, including unscreened NCBI draft *Streptococcus pneumoniae* (`GCA_001116085.1`)
- `00_t2t_clean`: `conf = 0.0`, clean RefSeq microbes **plus** Human **`T2T-CHM13v2.0`** acrocentric/rDNA/pericentromeric regions
- `02_t2t_clean`: `conf = 0.2`, clean RefSeq microbes **plus** Human **`T2T-CHM13v2.0`**

| Sample (e.g. `Healthy_ctrl1` / `PC_patient2`) | `00_unscreened` (% *S. pneumoniae* & `dMin` Col 5) | `00_t2t_clean` (% *Homo sapiens* & % *S. pneumoniae*) | `02_t2t_clean` (Remaining Bacterial Taxa) |
| :--- | :--- | :--- | :--- |
| **`Healthy_ctrl1`** | | | |
| **`PC_patient2`** | | | |

1. **The Phantom Pathogen (*Streptococcus pneumoniae*):**
   - Why does *S. pneumoniae* appear as the #1 bacterium in `00_unscreened`, yet drop to **`0` reads** in `00_t2t_clean` and `02_t2t_clean`?
   - Why were thousands of genuine *Homo sapiens* reads still inside FASTQ files that Poore et al. had already "host-filtered" against `hg19`?
   - Once *Homo sapiens* (`T2T-CHM13`) is absorbed, do Prostate Cancer, Lung/Melanoma, and Healthy plasma profiles differ, or what recurring low-biomass "kitome" genera remain across all 6 samples?
   - *Your notes:* `____________________________________________________________________`

---

## Part 2: TCGA Tumor Microbiome & `Voom-SNM` Detective Workbook (Colab, ~20 min)
Open [`notebooks/05_Poore_Cancer_Microbiome_Forensics.ipynb`](../notebooks/05_Poore_Cancer_Microbiome_Forensics.ipynb) in Google Colab (`File > Save a copy in Drive`) and investigate the 175 matched TCGA samples (`BLCA`, `BRCA`, `HNSC`, `ACC`, `PRAD`):

2. **Act 1 — Ecological Plausibility & Legacy Human Reference Audit:**
   - Which legacy human genome builds (`NCBI36`/`hg18`, `GRCh37-lite`, `HG19_Broad_variant`) were TCGA BAMs aligned against?
   - Inspect the Top 10 machine-learning diagnostic features for Adrenocortical Carcinoma even in Poore's **"Most Stringent Decontamination (`MSD`)"** dataset (`Hepandensovirus`, `Comovirus`, `Thalassomonas`, `Leucothrix`). What hosts/habitats do these taxa inhabit in nature?
   - *Your notes:* `____________________________________________________________________`

3. **Act 2 — Re-Filtering Matched TCGA Patients (`Poore 2020` vs. `Gihawi 2023`):**
   - Record the median putative microbial reads per patient before vs. after `T2T-CHM13 + KrakenUniq` cleaning:
     - **`TCGA-BLCA` (Bladder):** `________` → `________` (`____%` removed)
     - **`TCGA-BRCA` (Breast):** `________` → `________` (`____%` removed)
     - **`TCGA-HNSC` (Head & Neck):** `________` → `________` (`____%` removed)
   - Why do oral/mucosal genera like *Prevotella* and *Fusobacterium* survive stringent re-filtering in **Head & Neck (`HNSC`)** tumors while *Streptococcus*, *Staphylococcus*, and *Mycobacterium* reads collapse by >98–99% in internal **Bladder (`BLCA`)** and **Breast (`BRCA`)** cohorts?
   - *Your notes:* `____________________________________________________________________`

4. **Act 3 — The `Voom-SNM` Data-Leakage Mirage (Predicting Cancer from Pure Zeros!):**
   - Out of the stringently decontaminated genera in `poore_tcga_voom_snm_msd.csv`, how many have **`0` raw sequencing reads in 100% (or ≥99%)** of our 175 TCGA patients? `________`
   - For **`Hepandensovirus`**, compare the raw read count distribution vs. the `Voom-SNM` normalized values (Kruskal–Wallis $H$ and $p$-value across the 5 cancer types): `________________`
   - In the 5-fold cross-validated Random Forest trained **exclusively on zero-read genera** (random chance = `20.0%`), what accuracy do you get on:
     - **Raw Kraken counts:** `________%`
     - **`Voom-SNM` normalized values:** `________%`
   - Explain in 1–2 sentences **how** passing `disease_type` into supervised `SNM` normalization across the whole cohort leaked the cancer label onto literal zero counts:
   - *Your notes:* `____________________________________________________________________`
