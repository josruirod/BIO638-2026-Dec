# How to Log In to the FGCZ Linux Cluster (macOS & Linux)

Open the **Terminal** application (`Applications > Utilities > Terminal` on macOS) and connect via SSH using your B-Fabric username:

```bash
ssh my_bfabric_name@fgcz-genomics.uzh.ch
```

Enter your B-Fabric password when prompted (note: characters will not echo on screen while typing).

Once logged into the gateway node, navigate to your course scratch directory (`p44069`; replace `my_bfabric_name` with your B-Fabric username):

```bash
cd /scratch/p44069/my_bfabric_name/
```

Next, check which dedicated compute node is assigned to you from the course roster and connect to it:

```bash
# Example — replace fgcz-c-XXX with your assigned compute node:
ssh my_bfabric_name@fgcz-c-XXX
```

Activate the Metagenome-Atlas Conda environment and move back into your personal scratch folder:

```bash
eval "$(/usr/local/ngseq/miniforge3/bin/conda shell.bash hook)"
conda activate gi_metagenome_atlas2.8.1
cd /scratch/p44069/my_bfabric_name/
```

Your shell prompt should now look like:

```text
(gi_metagenome_atlas2.8.1) my_bfabric_name@fgcz-c-XXX:/scratch/p44069/my_bfabric_name$
```

You are ready to begin **Metagenome-Atlas Part 1** (`https://shiny-public.fgcz.uzh.ch/app/atlas_tutorial`)!
