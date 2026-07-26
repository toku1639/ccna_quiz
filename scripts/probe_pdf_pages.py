# -*- coding: utf-8 -*-
"""Extract readable text from CCNA PDF for answer reconstruction."""
from pathlib import Path
import fitz

PDF = Path(r"c:\Users\yh200\Downloads\ccna\ccna\ccna_app\ccna.pdf")
OUT = Path(r"c:\Users\yh200\Downloads\ccna\ccna_quiz\ocr\_pdf_extract")
OUT.mkdir(parents=True, exist_ok=True)

doc = fitz.open(PDF)
print("pages", doc.page_count)

# Probe first pages to find offset between PDF index and book page numbers
for i in range(min(40, doc.page_count)):
    t = doc.load_page(i).get_text("text")
    head = " ".join(t.split())[:120]
    print(f"pdf[{i}] {head}")
