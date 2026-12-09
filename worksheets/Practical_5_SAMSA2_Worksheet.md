# Practical 5 Worksheet — Metatranscriptomics (`SAMSA2` Bacterial Vaginosis Case Study)

**Course:** BIO638 — Next Generation Sequencing Applied to Metagenomics (FGCZ, Dec 2026)  
**Slides:** [`Practical_5_Samsa2.pdf`](../lectures/practicals/Practical_5_Samsa2.pdf) | **Reference:** Deng et al. (2018), *mSphere* (`10.1128/mSphereDirect.00262-18`)  
**Platform:** SUSHI (`https://fgcz-course1.bfabric.org/`)

---

## Study Design & SUSHI Task
- **Assigned Course SUSHI Project (`https://fgcz-course1.bfabric.org/`):** `currle`=`8001`, `karindadelacruz`=`8002`, `kleinknecht`=`8003`, `pirminmue`=`8004`, `eriped`=`8005`, `ksrisa`=`8006`.
- **Clinical Cohort:** 8 women with Bacterial Vaginosis (BV) sampled **before** (`refGroup = before`) and **after** (`sampleGroup = after`) oral **metronidazole** antibiotic treatment:
  - **`Samsa2_VaginalMicrobiome_response`** *(pre-computed `Samsa2App` annotation child dataset of `Metatranscriptomics_VaginalMicrobiome_response`, $n = 4$ women clinically **cured** after therapy)*
  - **`Samsa2_VaginalMicrobiome_noresponse`** *(pre-computed `Samsa2App` annotation child dataset of `Metatranscriptomics_VaginalMicrobiome_noresponse`, $n = 4$ women with **persistent BV / non-response**)*
- **Task:** In your assigned Course SUSHI project (`8001`–`8006`), open **both** `Samsa2_VaginalMicrobiome_response` and `Samsa2_VaginalMicrobiome_noresponse` under **DataSets** and launch **`PostSamsa2AnalysisApp`** with:
  - `grouping`: **`Medication`**
  - `sampleGroup`: **`after`**
  - `refGroup`: **`before`**

---

## Comparative Analysis & Discussion Sheet

| Question | Responders (`response`, Cured) | Non-Responders (`noresponse`, Persistent BV) |
| :--- | :--- | :--- |
| **1. Taxonomic & Functional Alpha Diversity** *(richness & evenness `after` vs. `before`)* | | |
| **2. Dominant Active Species** *(`before` vs. `after` therapy)* | | |
| **3. Baseline (`before`) Differences** *(anything distinguishing non-responders prior to therapy?)* | | |
| **4. Species Transcript `log2FoldChange`** *(direction & magnitude for *Lactobacillus* vs. BV anaerobes)* | | |
| **5. Upregulated / Downregulated SEED Functions** *(metabolic & stress/defense pathways)* | | |

### Synthesis Questions
1. **Why did 16S rRNA gene amplicon results (`pictures/Metatranscriptomics_16S.png`) differ so dramatically from metatranscriptomics** (where *Gardnerella vaginalis* averaged ~47% of active transcripts vs. only ~5% in 16S amplicons)? Name **two distinct technical/biological reasons**:
   - *Reason 1 (Technical / PCR):* `________________________________________________________`
   - *Reason 2 (Biological):* `________________________________________________________`

2. **Mechanism of Metronidazole Persistence:** Metronidazole is a prodrug activated under anaerobic conditions to generate nitro radicals that cause **DNA strand breaks**. Which specific *Gardnerella vaginalis* gene systems (e.g., CRISPR-Cas / DNA repair / methyltransferases) were upregulated in non-responders, and how might they protect *G. vaginalis* from metronidazole?
   - *Your notes:* `____________________________________________________________________`

3. **Critical Methodological Question (RNA vs. Paired DNA):** When `SAMSA2` reports a positive `log2FoldChange` for a *Lactobacillus* pathway after successful treatment (without normalizing against paired shotgun metagenomic DNA), how do you distinguish **per-cell transcriptional upregulation** from **a 100-fold increase in *Lactobacillus* cell abundance**?
   - *Your notes:* `____________________________________________________________________`
