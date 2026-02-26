#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from PyPDF2 import PdfReader

pdf_file = "深圳复礼供应链.pdf"

try:
    reader = PdfReader(pdf_file)
    total_pages = len(reader.pages)
    
    print(f"总页数: {total_pages}\n")
    print("=" * 60)
    
    for page_num in range(total_pages):
        page = reader.pages[page_num]
        text = page.extract_text()
        print(f"\n【第 {page_num + 1} 页】")
        print(text)
        print("-" * 60)
    
except Exception as e:
    print(f"读取错误: {e}")
