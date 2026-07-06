from pathlib import Path

import fitz

out_dir = Path("tmp/pdfs/bitwarden")
out_dir.mkdir(parents=True, exist_ok=True)

doc = fitz.open("joao_soares_curriculum_vitae.pdf")
for index in range(len(doc)):
    pix = doc[index].get_pixmap(matrix=fitz.Matrix(1.5, 1.5), alpha=False)
    pix.save(out_dir / f"page_{index + 1}.png")

print(len(doc))
