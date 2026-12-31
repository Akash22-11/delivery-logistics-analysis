#!/usr/bin/env python3
"""Execute the Delivery Analysis notebook and report results."""
import subprocess
import sys
import os

# Change to the inner Delivery_Analysis folder where data/ and notebooks/ live
script_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(script_dir)
os.chdir(project_root)

print(f"Working directory: {os.getcwd()}")

# Use nbconvert to execute the notebook in-place
result = subprocess.run([
    sys.executable, "-m", "nbconvert",
    "--to", "notebook",
    "--execute",
    "--inplace",
    "--ExecutePreprocessor.timeout=600",
    "notebooks/Delivery_Analysis.ipynb"
], capture_output=True, text=True)

print("STDOUT:")
print(result.stdout)
if result.stderr:
    print("STDERR:")
    print(result.stderr)
print(f"Return code: {result.returncode}")

sys.exit(result.returncode)
