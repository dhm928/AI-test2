#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import pdfplumber

pdf_file = "深圳复礼供应链.pdf"

try:
    with pdfplumber.open(pdf_file) as pdf:
        print(f"总页数: {len(pdf.pages)}\n")
        print("=" * 80)
        
        for page_num, page in enumerate(pdf.pages, 1):
            print(f"\n【第 {page_num} 页】")
            print("-" * 80)
            
            # 提取文本
            text = page.extract_text()
            if text:
                print(text)
            
            # 提取表格
            tables = page.extract_tables()
            if tables:
                print("\n【表格内容】")
                for table_idx, table in enumerate(tables, 1):
                    print(f"\n表格 {table_idx}:")
                    for row in table:
                        print(" | ".join([str(cell) if cell else "" for cell in row]))
            
            print("\n" + "=" * 80)
    
    print("\n✓ PDF 读取完成！")

except Exception as e:
    print(f"✗ 错误: {e}")
    import traceback
    traceback.print_exc()
