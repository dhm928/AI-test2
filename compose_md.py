#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
合并提取的 PPTX / PDF / 图片 OCR 内容为一个或多个 Markdown 文件。

行为：
- 读取 `pptx_content.json`（由 `extract_pptx.py` 生成）并把每张幻灯片转换为 Markdown 段落。
- 读取 `ocr_pages` 或 `ocr_photo` 文件夹下的 `page_*.txt` 文本并合并为文档章节。
- 将 `photo/` 下的图片按文件名插入到适当位置（作为资源引用）。
- 输出到 `output/merged_document.md` 和资源引用相对路径。

用法：
  python compose_md.py

此脚本不会在缺少 OCR 输出时自动运行 OCR；先运行 `ocr_pdf_images.py` 或 `ocr_photo_batch.py`。
"""
import os
import json
import glob
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT_DIR = ROOT / 'output'
OUT_DIR.mkdir(exist_ok=True)

def read_pptx_json():
    p = ROOT / 'pptx_content.json'
    if not p.exists():
        return None
    try:
        return json.loads(p.read_text(encoding='utf-8'))
    except Exception:
        return None

def collect_page_txts(folder_names):
    texts = []
    for folder in folder_names:
        d = ROOT / folder
        if not d.exists():
            continue
        for fn in sorted(d.glob('page_*.txt')):
            t = fn.read_text(encoding='utf-8', errors='ignore')
            texts.append((fn.name, t))
    return texts

def collect_photo_images():
    d = ROOT / 'photo'
    imgs = []
    if not d.exists():
        return imgs
    for fn in sorted(d.iterdir()):
        if fn.suffix.lower() in ['.jpg','.jpeg','.png','.webp','.bmp']:
            imgs.append(fn)
    return imgs

def slide_to_md(slide):
    lines = []
    header = f"### Slide {slide.get('slide_number', '?')}"
    lines.append(header)
    for shape in slide.get('shapes', []):
        txt = shape.get('text')
        if txt:
            # 保持简单段落分割
            lines.append(txt.strip())
    lines.append('')
    return '\n\n'.join(lines)

def main():
    parts = []

    pptx = read_pptx_json()
    if pptx:
        parts.append('# PPTX 内容（幻灯片）')
        for slide in pptx.get('slides', []):
            parts.append(slide_to_md(slide))

    # PDF page text outputs from export_pdf.py or ocr_pdf_images.py
    page_texts = collect_page_txts(['ocr_pages','ocr_photo','.'])
    if page_texts:
        parts.append('# PDF / 图片 OCR 内容（按页）')
        for name, text in page_texts:
            parts.append(f'## {name}')
            parts.append(text or '(无文本)')

    # Add photo gallery references
    imgs = collect_photo_images()
    if imgs:
        parts.append('# 图片资源（photo/）')
        for img in imgs:
            rel = os.path.relpath(img, OUT_DIR)
            parts.append(f'![{img.name}]({rel})')

    md = '\n\n'.join(parts).strip()
    out_file = OUT_DIR / 'merged_document.md'
    out_file.write_text(md, encoding='utf-8')
    print('输出已写入：', out_file)

if __name__ == '__main__':
    main()
