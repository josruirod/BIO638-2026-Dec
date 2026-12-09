# Practical 4 Worksheet — Assembly-Free Taxonomic Profiling (`Kraken2`, `Krona` & `exploreMetaTax`)

**Course:** BIO638 — Next Generation Sequencing Applied to Metagenomics (FGCZ, Dec 2026)  
**Slides:** [`Practical_4_Kraken.pdf`](../lectures/practicals/Practical_4_Kraken.pdf)  
**Platforms:** SUSHI (`https://fgcz-course1.bfabric.org/`) & **exploreMetaTax** (`https://shiny-public.fgcz.uzh.ch/app/exploreMetaTax`)

---

## Part A: Running `Kraken2` on SUSHI (`MetaAtlas_data` Mock Samples)
1. In Course SUSHI (**[https://fgcz-course1.bfabric.org/](https://fgcz-course1.bfabric.org/)**, using your assigned Project ID: `currle`=`8001`, `karindadelacruz`=`8002`, `kleinknecht`=`8003`, `pirminmue`=`8004`, `eriped`=`8005`, `ksrisa`=`8006`), click **DataSets** and open **`MetaAtlas_data`** (the exact same 2 paired-end samples you assembled in Practical 3 Part 1!).
2. Under **Metagenomics**, launch **`KrakenApp`** with:
   - `paired`: **`true`**
   - `krakenDBOpt`: **`minikraken_8GB_20200312`** *(or `Standard-8 (8.0 GB)`)*
   - `ram = 15`, `cores = 8` *(or `4`)*, `scratch = 30`, `partition = course`
3. Inspect the resulting Kraken2 tables and interactive **Krona** charts:
   - **Q1:** Which **2 dominant species** do you detect in `sample1`, and which **3 dominant species** in `sample2`? Do they match the MAGs recovered by Metagenome-Atlas?
     - `sample1`: `________________________________________________________`
     - `sample2`: `________________________________________________________`
   - **Q2:** Do you also see low-abundance tail hits to other bacteria/viruses in `minikraken` that were **not** assembled in Practical 3? Why do k-mer profilers produce low-abundance false-positive tails, and how long did Kraken2 take compared with de novo assembly?
     - *Your notes:* `________________________________________________________`

---

## Part B: Database & Confidence Threshold Benchmark (`k2_reports_to_compare` in `exploreMetaTax`)
Download the 18 Kraken2 8-column reports from [`lectures/practicals/k2_reports_to_compare/`](../lectures/practicals/k2_reports_to_compare/) and upload them into **[exploreMetaTax](https://shiny-public.fgcz.uzh.ch/app/exploreMetaTax)**.

**Naming key:** `sample{1,2}_{confidence}_{database}.txt`
- **Confidence thresholds:** `00` = `0.0` (default), `02` = `0.2`, `05` = `0.5`
- **Databases:** `cnt` = NCBI **`core_nt`** (includes vertebrates/eukaryotes), `gt` = **`GTDB`** (prokaryotes only), `p` = **`PlusPFP`** (Standard + Protozoa, Fungi, Plants, plus *Homo sapiens*)

### Investigation Matrix & Discussion Questions
Fill in key observations from `exploreMetaTax` (`Composition`, `Data Table`, `Alpha Diversity`, `Shared Taxa`) and raw 8-column reports (note **Column 5 = distinct minimizers**!):

| Database | Conf `0.0` (% Classified & Top Taxa) | Conf `0.2` (% Classified & Top Taxa) | Conf `0.5` (% Classified & Top Taxa) |
| :--- | :--- | :--- | :--- |
| **`cnt` (`core_nt`)** | | | |
| **`gt` (`GTDB`)** | | | |
| **`p` (`PlusPFP`)** | | | |

1. **Mystery Host Identification:** Based on `core_nt` (`cnt`), what animal host do `sample1` and `sample2` actually come from, and roughly what % of total reads is host DNA?
   - *Answer:* `____________________________________________________________________`
2. **Host-Missing Database Artifacts (`PlusPFP` & `GTDB`):**
   - What happens to those ~30–35% host reads when you classify against `PlusPFP` (which contains *Homo sapiens*, fungi, protozoa, and bacteria—but **not** this animal host)?
   - Inspect *Bifidobacterium santillanense* (`23.2%` in `sample1_00_p.txt`), *Homo sapiens* (`14.0%`), *Lignosus tigris*, and *Leishmania mexicana*: how many **distinct minimizers** (Column 5 of the `.txt` file) support the 4.28 million reads mapped to *B. santillanense*, and what happens at confidence `0.2` and `0.5`?
   - *Answer:* `____________________________________________________________________`
3. **Reference Genome Contamination Even in `core_nt`:**
   - In `sample1_00_cnt.txt` and `sample2_00_cnt.txt`, why does the intracellular protozoan parasite *Neospora caninum* appear at `2.9%–4.5%` abundance on ~3,200–3,400 distinct minimizers? Is the animal genuinely infected, or what happened when the *Neospora* reference assembly was sequenced?
   - *Answer:* `____________________________________________________________________`
4. **Take-Home Best Practices:** What **three steps** should you always perform before trusting species-level Kraken2 shotgun profiles on host-associated microbiome samples?
   - *Answer:* `____________________________________________________________________`
