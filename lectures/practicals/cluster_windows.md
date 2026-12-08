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

## Connecting to Your Assigned Compute Node & Scratch Folder

1. Enter your B-Fabric password when prompted *(characters are hidden as you type; if asked `Are you sure you want to continue connecting (yes/no)?`, type `yes` and press Enter)*.

2. Once logged into `fgcz-h-176`, connect to **your assigned dedicated compute node** from the table below *(if prompted to accept the host key, type `yes` and enter your B-Fabric password again)*:

| B-Fabric Username | Assigned Compute Node | Command to Run |
| :--- | :--- | :--- |
| **`currle`** | `fgcz-h-901` | `ssh fgcz-h-901` |
| **`karindadelacruz`** | `fgcz-h-902` | `ssh fgcz-h-902` |
| **`kleinknecht`** | `fgcz-h-903` | `ssh fgcz-h-903` |
| **`pirminmue`** | `fgcz-h-904` | `ssh fgcz-h-904` |
| **`eriped`** | `fgcz-h-905` | `ssh fgcz-h-905` |
| **`ksrisa`** | `fgcz-h-906` | `ssh fgcz-h-906` |

3. Move into your personal course scratch directory (`p44069`, replacing `my_bfabric_name` with your B-Fabric username) and activate the `Metagenome-Atlas` Conda environment:

```bash
cd /scratch/p44069/my_bfabric_name/
eval "$(/usr/local/ngseq/miniforge3/bin/conda shell.bash hook)"
conda activate gi_metagenome_atlas2.8.1
```

4. Your shell prompt should now look like:

```text
(gi_metagenome_atlas2.8.1) my_bfabric_name@fgcz-h-90X:/scratch/p44069/my_bfabric_name$
```

You are ready to begin **Metagenome-Atlas Part 1** (`https://shiny-public.fgcz.uzh.ch/app/atlas_tutorial`)!
