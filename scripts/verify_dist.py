"""Check the release archive without relying on the checkout or its imports."""
import argparse
import os
from pathlib import Path
import subprocess
import sys
import tempfile
from zipfile import ZipFile

from package import build


def verify(agda):
    with tempfile.TemporaryDirectory() as temp:
        archive = Path(temp) / "Casaubon.zip"
        build(archive)
        with ZipFile(archive) as z:
            z.extractall(temp)
        root = Path(temp) / "Casaubon"
        env = os.environ.copy()
        env.pop("PYTHONPATH", None)
        env["PYTHONNOUSERSITE"] = "1"
        for args in (["-m", "casaubon", "check"],
                     ["-m", "casaubon", "run", "all", "--quiet"],
                     ["-m", "unittest"]):
            subprocess.run([sys.executable, "-B", *args], cwd=root, env=env, check=True)
        subprocess.run([agda, "--no-libraries", "All.agda"],
                       cwd=root / "agda", env=env, check=True)
        subprocess.run([sys.executable, "-B", "scripts/package.py"],
                       cwd=root, env=env, check=True)
        second = root / "dist" / "Casaubon.zip"
        if archive.read_bytes() != second.read_bytes():
            raise RuntimeError("Rebuilding the release changed its bytes")
        print("Two identical builds. Python, replay and Agda passed in the extracted archive.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--agda", default="agda")
    verify(parser.parse_args().agda)
