# Practical 1 Worksheet — Illumina Raw Data Quality Control (`FastQC` & `MultiQC`)

**Course:** BIO638 — Next Generation Sequencing Applied to Metagenomics (FGCZ, Dec 2026)  
**Slides:** [`Practical_1_FastQC.pdf`](../lectures/practicals/Practical_1_FastQC.pdf) | **Platform:** SUSHI (`https://fgcz-course1.bfabric.org/`)

---

## Assigned Course SUSHI Projects (`https://fgcz-course1.bfabric.org/`)

| B-Fabric Username | `currle` | `karindadelacruz` | `kleinknecht` | `pirminmue` | `eriped` | `ksrisa` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **SUSHI Project ID** | **`8001`** | **`8002`** | **`8003`** | **`8004`** | **`8005`** | **`8006`** |

## Step-by-Step Tasks
1. Open **[https://fgcz-course1.bfabric.org/](https://fgcz-course1.bfabric.org/)** and enter your assigned **Project ID** (`8001`–`8006`) in the top-right box.
2. Click **DataSets**, open the course dataset discussed in class (`p44069_Dec2026` — your Dec 2026 wet-lab Illumina NextSeq 2000 16S run — or `16S_EarthMicrobiome`), scroll down to **QC**, and launch **`FastqcApp`**.
3. Verify parameters before clicking **Next / Submit**:
   - `paired`: **`true`** for `p44069_Dec2026` (`R1` + `R2`) or **`false`** for `16S_EarthMicrobiome` (single-end)
   - `showNativeReports`: **`true`** *(generates per-sample FastQC HTML reports alongside MultiQC)*
   - Resources: `cores = 4`, `ram = 15`, `scratch = 10`, `partition = course`
4. Monitor job completion under the **Jobs** tab, then inspect both the aggregated **`MultiQC`** report and individual **`FastQC`** HTML reports.

---

## Guided Questions & Observation Sheet

1. **Sequencing Depth & Library Balance:**
   - What is the range (minimum to maximum) of read counts across samples? Are any libraries under-sequenced relative to your biological goal (e.g., 16S amplicon vs. deep shotgun metagenomics)?
   - *Your notes:* `____________________________________________________________________`

2. **Per-Base & Per-Sequence Phred Quality Scores:**
   - Do quality scores remain in the green zone (`> Q28`) across the full read length, or do you observe 3' quality degradation (especially in `R2`)?
   - Do you notice quantized/binned Phred quality tiers (typical of modern Illumina NextSeq 2000 / NovaSeq RTA3–RTA4 chemistry)?
   - *Your notes:* `____________________________________________________________________`

3. **Per-Base Sequence Content & Per-Sequence GC Distribution:**
   - Does FastQC flag a `WARN` or `FAIL` on **Per base sequence content** (e.g., 5' priming bias or low diversity in amplicon libraries) or **Per sequence GC content** (multi-modal peaks)?
   - Why can a multi-modal GC distribution be **biologically expected** in a complex multi-species shotgun metagenome, yet still warrant checking for host DNA or rRNA/adapter dimers?
   - *Your notes:* `____________________________________________________________________`

4. **Sequence Duplication, Overrepresented Sequences & Adapter Contamination:**
   - Do duplication rates vary markedly across samples? (Contrast what high duplication means in *16S amplicon / metatranscriptomics* vs. *whole-metagenome shotgun DNA*.)
   - Is Illumina adapter read-through detected at the 3' end (indicating insert sizes shorter than read length)?
   - **Decision:** Which preprocessing steps (adapter trimming, 3' quality trimming, minimum length filtering, host removal) are needed before downstream taxonomic or assembly analysis?
   - *Your notes:* `____________________________________________________________________`
