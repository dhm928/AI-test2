import pdfplumber
import sys

pdf_file = "深圳复礼供应链.pdf"

with pdfplumber.open(pdf_file) as pdf:
    print(f"总页数: {len(pdf.pages)}", file=sys.stderr)
    for i, page in enumerate(pdf.pages, 1):
        print(f"\n=== 第 {i} 页 ===", file=sys.stderr)
        text = page.extract_text()
        print(text, file=sys.stderr)
        sys.stderr.flush()
