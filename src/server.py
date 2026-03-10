from mcp.server.fastmcp import FastMCP
from docx import Document
import pdfplumber
import os

mcp = FastMCP("document-reader")

def read_docx(file_path):
    doc = Document(file_path)
    return "\n".join([p.text for p in doc.paragraphs])

def read_pdf(file_path):
    text = []
    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            text.append(page.extract_text() or "")
    return "\n".join(text)

def read_txt(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()

@mcp.tool()
def read_document(file_path: str) -> str:
    """
    读取本地文档 (docx/pdf/txt/md)
    """

    if not os.path.exists(file_path):
        return "文件不存在"

    ext = file_path.lower().split(".")[-1]

    if ext == "docx":
        return read_docx(file_path)

    if ext == "pdf":
        return read_pdf(file_path)

    if ext in ["txt", "md"]:
        return read_txt(file_path)

    return "不支持的文件格式"

if __name__ == "__main__":
    mcp.run()
