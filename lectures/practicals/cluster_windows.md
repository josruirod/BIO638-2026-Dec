# How to Log In to the FGCZ Linux Cluster (Windows 10 / 11)

## Option A (Recommended): Built-in Windows Terminal / PowerShell

Modern Windows 10 and Windows 11 include a native OpenSSH client—no extra software installation is required!

1. Open **Windows Terminal** or **PowerShell** from the Start menu.
2. Connect via SSH using your B-Fabric username:

```bash
ssh my_bfabric_name@fgcz-genomics.uzh.ch
```

*(Option B — Legacy PuTTY fallback: if using an older Windows installation without `ssh`, open PuTTY, enter Host Name `fgcz-genomics.uzh.ch` on Port `22`, and click Open:)*

![Putty](../../pictures/Putty_picture.jpeg)

---

## Navigating to Your Assigned Compute Node & Scratch Folder

Enter your B-Fabric password when prompted (characters are hidden as you type).

Once logged in, move into your course scratch directory (`p44069`; replace `my_bfabric_name` with your B-Fabric username):

```bash
cd /scratch/p44069/my_bfabric_name/
```

Connect to your assigned compute node from the course roster:

```bash
# Example — replace fgcz-c-XXX with your assigned compute node:
ssh my_bfabric_name@fgcz-c-XXX
```

Activate the Metagenome-Atlas Conda environment and enter your personal scratch folder:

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
