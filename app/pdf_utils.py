import fitz  # pymupdf
import tempfile
import os
from typing import List

from .mistral_ocr import ocr_mistral_image_bytes


def pdf_pages_to_text_via_mistral(pdf_path: str) -> str:
    """Convertit chaque page PDF en image, envoie à Mistral OCR, concatène le texte."""
    doc = fitz.open(pdf_path)
    page_texts: List[str] = []

    for page_index in range(len(doc)):
        page = doc[page_index]
        # Rend en bitmap
        pix = page.get_pixmap(dpi=200)
        img_bytes = pix.tobytes("png")
        text = ocr_mistral_image_bytes(img_bytes)
        page_texts.append(f"--- Page {page_index + 1} ---\n{text}")

    doc.close()
    return "\n\n".join(page_texts)
