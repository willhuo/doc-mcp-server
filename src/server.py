from mcp.server.fastmcp import FastMCP
from docx import Document
import pandas as pd
from pptx import Presentation
import pdfplumber
import pytesseract
from PIL import Image
import tempfile

mcp = FastMCP("doc-reader")

def save_temp(file_bytes):
    tmp = tempfile.NamedTemporaryFile(delete=False)
    tmp.write(file_bytes)
    tmp.close()
    return tmp.name


@mcp.tool()
def read_word(file_bytes: bytes) -> str:
    """读取Word文档"""
    path = save_temp(file_bytes)

    doc = Document(path)
    text = "\n".join(p.text for p in doc.paragraphs)

    return text


@mcp.tool()
def read_pdf(file_bytes: bytes) -> str:
    """读取PDF"""
    path = save_temp(file_bytes)

    text = []
    with pdfplumber.open(path) as pdf:
        for page in pdf.pages:
            text.append(page.extract_text())

    return "\n".join(text)


@mcp.tool()
def read_excel(file_bytes: bytes) -> str:
    """读取Excel"""
    path = save_temp(file_bytes)

    df = pd.read_excel(path)

    return df.to_string()


@mcp.tool()
def read_ppt(file_bytes: bytes) -> str:
    """读取PPT"""
    path = save_temp(file_bytes)

    prs = Presentation(path)

    text = []
    for slide in prs.slides:
        for shape in slide.shapes:
            if hasattr(shape, "text"):
                text.append(shape.text)

    return "\n".join(text)


@mcp.tool()
def ocr_image(file_bytes: bytes) -> str:
    """图片OCR"""
    path = save_temp(file_bytes)

    img = Image.open(path)

    text = pytesseract.image_to_string(img)

    return text


if __name__ == "__main__":
    mcp.run()
