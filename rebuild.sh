#!/bin/bash
set -e
cd "$(dirname "$0")"
quarto render
python3 build_pdf.py
