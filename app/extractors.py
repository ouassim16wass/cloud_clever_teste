import os
from bs4 import BeautifulSoup

import PyPDF2
import docx
import pptx
import openpyxl

from .models import UnifiedDocument
from .layout import split_into_sections
from .pdf_utils import pdf_pages_to_text_via_mistral
from .mistral_ocr import ocr_mistral_image_path


def _read_pdf_text_only(path: str) -> str:
    text_parts = []
    with open(path, "rb") as f:
        reader = PyPDF2.PdfReader(f)
        for page in reader.pages:
            text_parts.append(page.extract_text() or "")
    return "\n\n".join(text_parts)


def _read_docx(path: str) -> str:
    doc = docx.Document(path)
    paras = [p.text for p in doc.paragraphs if p.text.strip()]
    return "\n".join(paras)


def _read_pptx(path: str) -> str:
    prs = pptx.Presentation(path)
    slides_text = []
    for i, slide in enumerate(prs.slides, start=1):
        parts = []
        for shape in slide.shapes:
            if hasattr(shape, "text"):
                parts.append(shape.text)
        if parts:
            slides_text.append(f"--- Diapositive {i} ---\n" + "\n".join(parts))
    return "\n\n".join(slides_text)


def _read_xlsx(path: str) -> str:
    wb = openpyxl.load_workbook(path, data_only=True)
    text_parts = []
    for sheet in wb.worksheets:
        text_parts.append(f"### Feuille : {sheet.title}")
        for row in sheet.iter_rows(values_only=True):
            cells = [str(c) for c in row if c is not None]
            if cells:
                text_parts.append(" | ".join(cells))
    return "\n".join(text_parts)


def _read_html(path: str) -> str:
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        html = f.read()
    soup = BeautifulSoup(html, "html.parser")
    for tag in soup(["script", "style"]):
        tag.decompose()
    text = soup.get_text(separator="\n")
    lines = [l.strip() for l in text.splitlines()]
    return "\n".join([l for l in lines if l])


def _read_image_via_mistral(path: str) -> str:
    return ocr_mistral_image_path(path)


def detect_type(filename: str) -> str:
    ext = os.path.splitext(filename)[1].lower()
    if ext == ".pdf":
        return "pdf"
    if ext == ".docx":
        return "docx"
    if ext == ".pptx":
        return "pptx"
    if ext in [".xlsx", ".xlsm", ".xls"]:
        return "xlsx"
    if ext in [".html", ".htm"]:
        return "html"
    if ext in [".png", ".jpg", ".jpeg", ".tif", ".tiff"]:
        return "image"
    if ext in [".mp3", ".wav", ".m4a"]:
        return "audio"
    return "unknown"


def load_document(path: str) -> UnifiedDocument:
    filename = os.path.basename(path)
    doc_type = detect_type(filename)

    # 1) Extraction brute
    if doc_type == "pdf":
        raw_text = _read_pdf_text_only(path)
        # Si le PDF semble vide → probablement scanné → OCR Mistral
        if len(raw_text.strip()) < 50:
            raw_text = pdf_pages_to_text_via_mistral(path)
    elif doc_type == "docx":
        raw_text = _read_docx(path)
    elif doc_type == "pptx":
        raw_text = _read_pptx(path)
    elif doc_type == "xlsx":
        raw_text = _read_xlsx(path)
    elif doc_type == "html":
        raw_text = _read_html(path)
    elif doc_type == "image":
        raw_text = _read_image_via_mistral(path)
    else:
        with open(path, "r", encoding="utf-8", errors="ignore") as f:
            raw_text = f.read()

    # 2) Layout “light” : découpe en sections
    sections = split_into_sections(raw_text)

    return UnifiedDocument(
        filename=filename,
        doc_type=doc_type,
        text=raw_text,
        sections=sections,
        metadata={},
    )
