# Alfred Rojo · engineering portfolio

A static, framework-free portfolio. GitHub Pages serves the checked-in `docs/` folder. There are no runtime dependencies or analytics.

## Maintain and preview

1. Edit `projects.json` (English), `projects.fr.json` (French by ID), and `build.py` (shared pages and the curated groups). Both languages use the same project slugs. Unlisted pages retain their existing URLs and are marked noindex.
2. From this directory run `python3 build.py`. For diagram changes, edit `art.py` and `diagrams.fr.json`, then run `python3 art.py` before building. WebP images are optimised exports of the CV portrait and public FEMTO-ST project media. The silent MP4 is a web playback version of the public marker-grasp-trial.webp, with its first frame as the poster.
3. Run `python3 -m http.server 8765 --bind 127.0.0.1 --directory docs` and open `http://127.0.0.1:8765/`.
4. Run `python3 check.py`, inspect the affected pages, and review all staged files before pushing. Generated HTML is committed so hosting does not depend on a remote build.

`cv_content.py` is the single source for the English and French CVs. After changing it, run `python3 build.py` and `python3 cv_pdf.py /path/to/liberation-sans-folder` (ReportLab and LiberationSans-Regular.ttf / LiberationSans-Bold.ttf; the default is `/usr/share/fonts/truetype/liberation2`). Inspect both A4 pages per language. With pypdf installed, run `python3 check_cv.py` to check extraction, language-specific links and consistency with the website.

Use the branch publishing method with the `docs/` folder. Do not copy raw reports, private repository history, factory images, source data, or internal project notes here.
