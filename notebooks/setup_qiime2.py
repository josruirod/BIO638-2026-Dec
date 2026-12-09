#!/usr/bin/env python3
"""Set up QIIME 2 (Amplicon distribution) on Google Colaboratory.

Updated for BIO638 (FGCZ / UZH / ETHZ) — December 2026 edition.
Defaults to QIIME 2 2026.1 (Python 3.10, scikit-learn 1.4.2, scikit-bio 0.6.2)
with automatic fallback support for 2025.4 / 2024.10 / 2024.2.

Do not run this script on a local workstation, especially not as root!
"""

import os
import shutil
import sys
from subprocess import PIPE, Popen

try:
    from rich.console import Console
except ImportError:
    r_pip = Popen(["pip", "install", "-q", "rich"], stdout=PIPE, stderr=PIPE)
    r_pip.communicate()
    try:
        from rich.console import Console
        con = Console()
    except ImportError:
        class _BasicConsole:
            def log(self, message, *args, **kwargs):
                print(message, *args)
        con = _BasicConsole()
else:
    con = Console()

PREFIX = "/content/miniforge3"
QIIME2_ENV_PATH = "/content/qiime2_env"
os.makedirs(PREFIX, exist_ok=True)

MINIFORGE_URL = (
    "https://github.com/conda-forge/miniforge/releases/latest/download/Miniforge3-Linux-x86_64.sh"
)
MINIFORGE_SCRIPT = "/tmp/Miniforge3-Linux-x86_64.sh"

# Default to QIIME 2 2026.1 (uses Python 3.10, scikit-learn 1.4.2, scikit-bio 0.6.2)
version = sys.argv[1] if len(sys.argv) == 2 else "2026.1"
q2_tuple = tuple(int(v) for v in version.split("."))


def resolve_yaml_urls(ver: str, ver_tuple: tuple[int, ...]) -> list[str]:
    """Return candidate Conda YAML URLs in priority order."""
    urls = []
    if ver_tuple >= (2025, 7):
        urls.append(
            f"https://raw.githubusercontent.com/qiime2/distributions/refs/heads/dev/{ver}/amplicon/released/qiime2-amplicon-ubuntu-latest-conda.yml"
        )
        # Fallback to 2025.4 if a newer dev branch moves
        urls.append(
            "https://data.qiime2.org/distro/amplicon/qiime2-amplicon-2025.4-py310-linux-conda.yml"
        )
    elif ver_tuple >= (2024, 5):
        urls.append(
            f"https://data.qiime2.org/distro/amplicon/qiime2-amplicon-{ver}-py310-linux-conda.yml"
        )
    elif ver_tuple >= (2023, 9):
        urls.append(
            f"https://data.qiime2.org/distro/amplicon/qiime2-amplicon-{ver}-py38-linux-conda.yml"
        )
    else:
        py_sfx = "36" if ver_tuple < (2021, 4) else "38"
        urls.append(
            f"https://data.qiime2.org/distro/core/qiime2-{ver}-py{py_sfx}-linux-conda.yml"
        )
    return urls


YAML_FILENAME = f"/tmp/qiime2-amplicon-{version}-conda.yml"


def cleanup():
    for path in (MINIFORGE_SCRIPT, YAML_FILENAME):
        if os.path.exists(path):
            os.remove(path)
    con.log(":broom: Cleaned up temporary installer files.")


def run_and_check(args, success_check_text, message, failure_message, success_message, fatal=True):
    con.log(f"[bold cyan]{message}[/bold cyan]")
    condarc_path = os.path.join(PREFIX, ".condarc")
    if os.path.isdir(PREFIX) and not os.path.exists(condarc_path):
        with open(condarc_path, "w", encoding="utf-8") as rc_f:
            rc_f.write("channel_priority: flexible\n")
    child_env = os.environ.copy()
    # QIIME 2 mixes conda-forge, bioconda, and packages.qiime2.org (e.g. deblur -> sortmerna==2.0),
    # which requires flexible channel priority under Miniforge / Mamba 2.x.
    child_env["CONDARC"] = condarc_path
    child_env["CONDA_CHANNEL_PRIORITY"] = "flexible"
    child_env["MAMBA_NO_BANNER"] = "1"
    proc = Popen(args, env=child_env, stdout=PIPE, stderr=PIPE, text=True)
    stdout, stderr = proc.communicate()
    combined = stdout + stderr
    if proc.returncode == 0 and (success_check_text is None or success_check_text in combined):
        con.log(f"[bold blue]{success_message}[/bold blue]")
        return True
    con.log(f"[bold red]{failure_message}[/bold red]")
    con.log(f"Command: {' '.join(args)} (exit code {proc.returncode})")
    if stdout.strip():
        con.log(f"stdout:\n{stdout[-2000:]}")
    if stderr.strip():
        con.log(f"stderr:\n{stderr[-2000:]}")
    if fatal:
        sys.exit(1)
    return False


if __name__ == "__main__":
    has_conda = "conda version" in os.popen(f"{PREFIX}/bin/conda info 2>/dev/null").read()
    qiime_bin = os.path.join(QIIME2_ENV_PATH, "bin", "qiime")
    has_qiime = (
        os.path.exists(qiime_bin)
        and "QIIME 2 release:" in os.popen(f"{qiime_bin} info 2>/dev/null").read()
    )

    con.log(f":wrench: Setting up QIIME 2 ({version}) in `{QIIME2_ENV_PATH}`...")

    if not has_conda:
        run_and_check(
            ["wget", "-nv", MINIFORGE_URL, "-O", MINIFORGE_SCRIPT],
            None,
            ":snake: Downloading Miniforge3 installer...",
            "Failed to download Miniforge3 installer.",
            ":snake: Miniforge3 installer downloaded.",
        )
        run_and_check(
            ["bash", MINIFORGE_SCRIPT, "-bfp", PREFIX],
            "installation finished.",
            ":snake: Installing Miniforge3...",
            "Failed to install Miniforge3.",
            f":snake: Miniforge3 installed to `{PREFIX}`.",
        )
    else:
        con.log(f":snake: Miniforge3 already present at `{PREFIX}`.")

    mamba_exe = os.path.join(PREFIX, "bin", "mamba")
    if not os.path.exists(mamba_exe):
        mamba_exe = os.path.join(PREFIX, "bin", "conda")

    if not has_qiime:
        downloaded = False
        for candidate_url in resolve_yaml_urls(version, q2_tuple):
            if run_and_check(
                ["wget", "-nv", candidate_url, "-O", YAML_FILENAME],
                None,
                f":mag: Downloading QIIME 2 environment YAML from `{candidate_url}`...",
                f"YAML not available at `{candidate_url}`.",
                f":mag: Downloaded `{YAML_FILENAME}`.",
                fatal=False,
            ):
                downloaded = True
                break
        if not downloaded:
            con.log("[bold red]All candidate QIIME 2 YAML URLs failed.[/bold red]")
            sys.exit(1)

        if os.path.exists(QIIME2_ENV_PATH):
            shutil.rmtree(QIIME2_ENV_PATH)

        run_and_check(
            [mamba_exe, "env", "create", "-y", "--prefix", QIIME2_ENV_PATH, "--file", YAML_FILENAME],
            None,
            f":mag: Creating QIIME 2 environment at `{QIIME2_ENV_PATH}` (takes ~4-8 min)...",
            "Could not create QIIME 2 Conda environment.",
            f":mag: QIIME 2 environment created at `{QIIME2_ENV_PATH}`.",
        )
        # NOTE: Do NOT `pip install empress` into QIIME 2 >= 2025.10 — PyPI empress (1.2.0)
        # triggers pip resolution against iow 1.0.5's `scikit-bio < 0.6.0` metadata and
        # downgrades scikit-bio from 0.6.2 to 0.5.9, breaking q2-phylogeny midpoint_root(reset=True).
    else:
        con.log(f":mag: QIIME 2 already installed at `{QIIME2_ENV_PATH}`.")

    # Self-heal if an older session installed empress and downgraded scikit-bio (<0.6.2)
    if q2_tuple >= (2025, 10):
        py_exe = os.path.join(QIIME2_ENV_PATH, "bin", "python")
        chk = Popen(
            [
                py_exe,
                "-c",
                "import inspect, skbio; assert 'reset' in inspect.signature(skbio.TreeNode.root_at_midpoint).parameters",
            ],
            stdout=PIPE,
            stderr=PIPE,
        )
        chk.communicate()
        if chk.returncode != 0:
            pip_exe = os.path.join(QIIME2_ENV_PATH, "bin", "pip")
            if os.path.exists(pip_exe):
                Popen(
                    [pip_exe, "uninstall", "-y", "empress", "iow", "scikit-bio"],
                    stdout=PIPE,
                    stderr=PIPE,
                ).communicate()
            run_and_check(
                [
                    mamba_exe,
                    "install",
                    "-y",
                    "--force-reinstall",
                    "--prefix",
                    QIIME2_ENV_PATH,
                    "-c",
                    "conda-forge",
                    "scikit-bio=0.6.2",
                ],
                None,
                ":wrench: Restoring `scikit-bio=0.6.2` compatibility for `q2-phylogeny`...",
                "Mamba `--force-reinstall` of `scikit-bio=0.6.2` did not complete; falling back to wheel.",
                ":wrench: Restored `scikit-bio=0.6.2` via Mamba.",
                fatal=False,
            )
            chk2 = Popen(
                [
                    py_exe,
                    "-c",
                    "import inspect, skbio; assert 'reset' in inspect.signature(skbio.TreeNode.root_at_midpoint).parameters",
                ],
                stdout=PIPE,
                stderr=PIPE,
            )
            chk2.communicate()
            if chk2.returncode != 0 and os.path.exists(pip_exe):
                run_and_check(
                    [pip_exe, "install", "--no-deps", "--force-reinstall", "scikit-bio==0.6.2"],
                    None,
                    ":wrench: Force-reinstalling `scikit-bio==0.6.2` wheel...",
                    "Failed to force-reinstall `scikit-bio==0.6.2`.",
                    ":wrench: Force-reinstalled `scikit-bio==0.6.2`.",
                )
            run_and_check(
                [
                    py_exe,
                    "-c",
                    "import inspect, skbio; assert 'reset' in inspect.signature(skbio.TreeNode.root_at_midpoint).parameters; print('verified skbio', skbio.__version__)",
                ],
                "verified skbio",
                ":mag: Verifying `TreeNode.root_at_midpoint(reset=...)` signature...",
                "`scikit-bio` signature verification failed.",
                ":white_check_mark: `scikit-bio` `0.6.2` signature verified!",
            )
            Popen([qiime_bin, "dev", "refresh-cache"], stdout=PIPE, stderr=PIPE).communicate()

    qiime2_bin_dir = os.path.join(QIIME2_ENV_PATH, "bin")
    os.environ["R_HOME"] = os.path.join(QIIME2_ENV_PATH, "lib", "R")
    os.environ["R_LIBS_USER"] = ""
    if qiime2_bin_dir not in os.environ.get("PATH", ""):
        os.environ["PATH"] = f"{qiime2_bin_dir}{os.pathsep}{os.environ.get('PATH', '')}"
        con.log(f":wrench: Prepended `{qiime2_bin_dir}` to PATH.")

    run_and_check(
        [qiime_bin, "info"],
        "QIIME 2 release:",
        ":bar_chart: Verifying QIIME 2 CLI via `qiime info`...",
        "QIIME 2 `info` verification failed.",
        ":bar_chart: QIIME 2 CLI verified and ready! :tada:",
    )

    cleanup()
    con.log("[bold green]QIIME 2 setup complete — all `!qiime` commands are ready to run.[/bold green]")
