#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import fitz  # PyMuPDF
from PIL import Image
import pytesseract
import os
import sys

PDF_FILE = "深圳复礼供应链.pdf"
OUT_DIR = "ocr_pages"

os.makedirs(OUT_DIR, exist_ok=True)

try:
    doc = fitz.open(PDF_FILE)
except Exception as e:
    print(f"✗ 无法打开 PDF 文件: {e}")
    sys.exit(1)

print(f"总页数: {len(doc)}")

# 检查 tesseract 可用性
tess_available = True
try:
    _ = pytesseract.get_tesseract_version()
    print("tesseract 可用。")
except Exception as e:
    tess_available = False
    print("警告：未检测到 tesseract，可用性受限。若需要 OCR，请安装 tesseract，并确保可执行路径在系统 PATH 中。")
    print("tesseract 错误信息:", e)

all_text = []
for i, page in enumerate(doc, start=1):
    pix = page.get_pixmap(dpi=300)
    img_path = os.path.join(OUT_DIR, f"page_{i}.png")
    pix.save(img_path)
    print(f"已渲染并保存: {img_path}")

    # 如果 tesseract 可用，进行 OCR
    text = ""
    if tess_available:
        try:
            img = Image.open(img_path)
            text = pytesseract.image_to_string(img, lang='chi_sim+eng')
            print(f"【第 {i} 页】提取字符数: {len(text)}")
        except Exception as e:
            print(f"OCR 失败（第 {i} 页）: {e}")
    else:
        print(f"跳过 OCR（第 {i} 页），因为未检测到 tesseract。")

    all_text.append({
        "page": i,
        "text": text
    })

# 保存结果
import json
with open(os.path.join(OUT_DIR, "ocr_result.json"), "w", encoding="utf-8") as f:
    json.dump(all_text, f, ensure_ascii=False, indent=2)

# 若有文本，也写成单页 txt
for item in all_text:
    p = item['page']
    t = item['text']
    with open(os.path.join(OUT_DIR, f"page_{p}.txt"), "w", encoding="utf-8") as f:
        f.write(t or "")

print("\n处理完成。输出目录:", OUT_DIR)
if not tess_available:
    print("注意：当前未检测到 tesseract，OCR 未执行。请按以下说明安装 tesseract 后重新运行脚本：")
    if os.name == 'nt':
        print("1) 下载并安装 tesseract: https://github.com/tesseract-ocr/tesseract/releases\n2) 将 tesseract 安装目录下的 tesseract.exe 添加到系统 PATH\n3) 重新运行: python ocr_pdf_images.py")
    else:
        print("在 Linux/macOS 上，使用包管理器安装 tesseract（如 apt/brew），然后重新运行脚本。")
