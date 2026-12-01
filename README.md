# Alfred Rojo · engineering portfolio

A static, framework-free portfolio. GitHub Pages serves the checked-in `docs/` folder. There are no runtime dependencies or analytics.

## Maintain and preview

1. Edit project entries in `projects.json` and the shared pages in `build.py`.
2. From this directory run `python3 build.py`. If you change a diagram, edit `art.py` and run `python3 art.py` as well.
3. Run `python3 -m http.server 8765 --bind 127.0.0.1 --directory docs` and open `http://127.0.0.1:8765/`.
4. Run `python3 check.py`, inspect the affected pages, and review all staged files before pushing. Generated HTML is committed so hosting does not depend on a remote build.

After editing the CV copy, regenerate the PDF downloads with `python3 cv_pdf.py` (requires ReportLab solely for PDF generation).

Use the branch publishing method with the `docs/` folder. Do not copy raw reports, private repository history, factory images, source data, or internal project notes here.
