from __future__ import annotations

import os
from typing import Any

from pypdf import PdfReader


def extract_text_from_bytes(file_bytes: bytes, file_extension: str) -> str:
    """Extract readable text from a file's bytes for document Q&A."""
    extension = (file_extension or "").lower().lstrip(".")
    if extension in {"txt", "md", "csv", "json", "yaml", "yml"}:
        try:
            return file_bytes.decode("utf-8")
        except UnicodeDecodeError:
            return file_bytes.decode("utf-8", errors="replace")

    if extension == "pdf":
        try:
            import io

            pdf = PdfReader(io.BytesIO(file_bytes))
            pages = []
            for page in pdf.pages:
                text = page.extract_text() or ""
                pages.append(text)
            return "\n\n".join(pages)
        except Exception:
            return ""

    if extension in {"docx"}:
        try:
            import zipfile
            import xml.etree.ElementTree as ET

            with zipfile.ZipFile(__import__("io").BytesIO(file_bytes)) as archive:
                content = archive.read("word/document.xml")
                root = ET.fromstring(content)
                ns = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
                paragraphs = []
                for para in root.findall(".//w:p", ns):
                    texts = [node.text for node in para.findall(".//w:t", ns) if node.text]
                    if texts:
                        paragraphs.append("".join(texts))
                return "\n".join(paragraphs)
        except Exception:
            return ""

    return ""


def build_document_context_prompt(filename: str, extracted_text: str) -> str:
    """Convert extracted document content into a context prompt for the assistant."""
    preview = extracted_text[:12000]
    return (
        "Use the following document content to answer questions accurately. "
        f"Document name: {filename}\n\n" 
        f"Content:\n{preview}\n\n"
        "If the answer cannot be found in the document, say so clearly and do not guess."
    )


def get_document_summary(file_name: str, file_text: str) -> str:
    """Create a short summary of document content for the UI."""
    preview = " ".join(file_text.strip().split())[:300]
    return f"{file_name}: {preview or 'Document uploaded successfully.'}"
