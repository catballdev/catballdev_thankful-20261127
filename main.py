#!/usr/bin/env python3
"""Read line.txt and write its exact contents to entry.txt in the output directory."""

import os
from pathlib import Path

# Locate line.txt relative to this script's directory (not the CWD)
script_dir = Path(__file__).resolve().parent
line_path = script_dir / "line.txt"

# Read the thank-you text from line.txt (UTF-8 encoded)
with open(line_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Determine output directory: honour MAKEFUN_OUTPUT_DIR env var, default to /output
output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')

# Create the output directory if it does not already exist
os.makedirs(output_dir, exist_ok=True)

# Write entry.txt to the output directory
output_path = os.path.join(output_dir, 'entry.txt')
with open(output_path, 'w', encoding='utf-8') as f:
    f.write(content)

# Set file permissions so that everyone can read it (mode 0644)
os.chmod(output_path, 0o644)