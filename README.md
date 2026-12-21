# Hong Kong immigration · DSAN 5000

Run `quarto render` at the root to build the website from saved notebook outputs. Upload the contents of _site to Georgetown Domains.

To rerun the notebooks, restore data/raw with the immd and census snapshots. Use Python 3.11 with Jupyter, pandas, numpy, scikit-learn, matplotlib and seaborn. Run technical-details/*/DSAN_5000_final_*.ipynb in navigation order from data collection through supervised learning. Copy updated charts from outputs/figures into report/figures if needed.

For PDF export, install reportlab, pypdf, beautifulsoup4 and pillow in Python 3. Run bash rebuild.sh from the project root with data/ present. Report.pdf contains the seven sections. Combined.pdf includes the data appendix.

Preview from the project folder with `quarto preview`. The browser will use a local web address. Keep link_notes.py alongside _quarto.yml.
