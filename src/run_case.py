#!/usr/bin/env python3
import subprocess, argparse, os
from pathlib import Path

def call(cmd, cwd):
    print(">>", " ".join(cmd))
    subprocess.check_call(cmd, cwd=cwd)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--case", default="openfoam_case")
    ap.add_argument("--steps", nargs="*", default=["blockMesh","simpleFoam"])
    args = ap.parse_args()

    case = Path(args.case).resolve()
    for step in args.steps:
        call([step], cwd=case)

if __name__ == "__main__":
    main()
