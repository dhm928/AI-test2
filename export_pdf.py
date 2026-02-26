import pdfplumber

pdf_file = "深圳复礼供应链.pdf"

with pdfplumber.open(pdf_file) as pdf:
    print(f"总页数: {len(pdf.pages)}")
    for i, page in enumerate(pdf.pages, 1):
        text = page.extract_text()
        with open(f"page_{i}.txt", "w", encoding="utf-8") as f:
            f.write(f"=== 第 {i} 页 ===\n")
            f.write(text or "（无文本内容）")

print("✓ 已导出所有页面到单独的文本文件")
