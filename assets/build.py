"""Builds the README images from the paper's own source. Needs tectonic and PyMuPDF: python3 assets/build.py"""
import pathlib, re, subprocess, tempfile
import pymupdf

HERE = pathlib.Path(__file__).resolve().parent
PAPER = HERE.parent / "paper"
NAMES = ["title", "abstract", "fig-ways", "fig-levels", "fig-rewrite", "fig-fragile", "fig-design"]
PREVIEW = [1, 4, 5, 6]

body = re.search(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", (PAPER / "latex/full.tex").read_text(), re.S).group(1).strip()
part = HERE / "abstract-body.tex"
part.write_text(body)
try:
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(["tectonic", "-o", tmp, str(HERE / "figures.tex")], check=True)
        doc = pymupdf.open(f"{tmp}/figures.pdf")
        assert len(doc) == len(NAMES), len(doc)
        for page, name in zip(doc, NAMES):
            svg = page.get_svg_image(text_as_path=True)
            w, h = page.rect.width, page.rect.height
            # A white sheet, so the figures stay readable on a dark page.
            svg = re.sub(r"(<svg[^>]*>)", lambda m: m.group(1) + f'<rect width="{w:.2f}" height="{h:.2f}" rx="5" fill="#fff"/>', svg, count=1)
            (HERE / f"{name}.svg").write_text(svg)
finally:
    part.unlink()

paper = pymupdf.open(PAPER / "read-rewrite-rule.pdf")
W, H = paper[0].rect.width, paper[0].rect.height
gap = 26
sheet = pymupdf.open()
page = sheet.new_page(width=len(PREVIEW) * W + (len(PREVIEW) - 1) * gap + 4, height=H + 4)
for i, n in enumerate(PREVIEW):
    box = pymupdf.Rect(0, 0, W, H) + (2 + i * (W + gap), 2, 2 + i * (W + gap), 2)
    page.draw_rect(box, color=(.75, .75, .75), fill=(1, 1, 1), width=2)
    page.show_pdf_page(box, paper, n - 1)
page.get_pixmap(matrix=pymupdf.Matrix(.8, .8), alpha=True).save(HERE / "pages.png")
