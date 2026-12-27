"""Builds the README images, light and dark, from the paper's own source. Needs tectonic and PyMuPDF: python3 assets/build.py"""
import pathlib, re, subprocess, tempfile
import pymupdf

HERE = pathlib.Path(__file__).resolve().parent
NAMES = ["title", "abstract", "btn-paper", "btn-results", "btn-runs", "btn-reproduce", "btn-kit", "btn-cite",
         "fig-ways", "fig-levels", "fig-rewrite", "fig-fragile", "fig-design"]
# Highlighted in the abstract card. The words stay as they are in the paper.
KEYS = [r"88\% of records right", r"76\%", r"28\%", "an exception inside an exception", r"89\%", r"40\% to 97\%",
        "ten times less", r"70\% on the hardest rules", r"98\% of the rest right"]

body = re.search(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", (HERE.parent / "paper/latex/full.tex").read_text(), re.S).group(1).strip()
for k in KEYS:
    assert body.count(k) == 1, k
    body = body.replace(k, rf"\key{{{k}}}")
temporary = [HERE / "abstract-body.tex", HERE / "light.tex", HERE / "dark.tex"]
temporary[0].write_text(body)
try:
    for mode in ("light", "dark"):
        (HERE / f"{mode}.tex").write_text(rf"\newif\ifdark\{'darktrue' if mode == 'dark' else 'darkfalse'}\input{{figures}}")
        with tempfile.TemporaryDirectory() as tmp:
            subprocess.run(["tectonic", "-o", tmp, str(HERE / f"{mode}.tex")], check=True)
            doc = pymupdf.open(f"{tmp}/{mode}.pdf")
            assert len(doc) == len(NAMES), len(doc)
            for page, name in zip(doc, NAMES):
                svg = page.get_svg_image(text_as_path=True)
                if mode == "light" and name.startswith("fig-"):  # keeps a figure readable where the dark set isn't served
                    svg = re.sub(r"(<svg[^>]*>)", rf'\1<rect width="{page.rect.width:.2f}" height="{page.rect.height:.2f}" rx="5" fill="#fff"/>', svg, count=1)
                (HERE / f"{name}-{mode}.svg").write_text(svg)
finally:
    for f in temporary:
        f.unlink(missing_ok=True)
