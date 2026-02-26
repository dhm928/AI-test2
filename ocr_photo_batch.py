#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os
from PIL import Image
import pytesseract
import json
import sys

PHOTO_DIR = 'photo'
OUT_DIR = 'ocr_photo'
os.makedirs(OUT_DIR, exist_ok=True)

# 检查 tesseract
try:
    v = pytesseract.get_tesseract_version()
    tess_ok = True
except Exception as e:
    tess_ok = False
    tess_err = str(e)

files = sorted([f for f in os.listdir(PHOTO_DIR) if f.lower().endswith(('.png','.jpg','.jpeg','.tiff','.bmp'))])
summary = {'tesseract_ok': tess_ok, 'file_count': len(files), 'results': []}

for fn in files:
    path = os.path.join(PHOTO_DIR, fn)
    out_txt = os.path.join(OUT_DIR, fn + '.txt')
    item = {'file': fn, 'text': ''}
    try:
        if tess_ok:
            img = Image.open(path)
            text = pytesseract.image_to_string(img, lang='chi_sim+eng')
            item['text'] = text
            with open(out_txt, 'w', encoding='utf-8') as f:
                f.write(text)
        else:
            item['note'] = 'tesseract not available; OCR skipped'
            with open(out_txt, 'w', encoding='utf-8') as f:
                f.write('')
    except Exception as e:
        item['error'] = str(e)
    summary['results'].append(item)

with open(os.path.join(OUT_DIR, 'summary.json'), 'w', encoding='utf-8') as f:
    json.dump(summary, f, ensure_ascii=False, indent=2)

print('Done. Output dir:', OUT_DIR)
if not tess_ok:
    print('tesseract not available. Install it to enable OCR.')
    if os.name == 'nt':
        print('Windows: install from https://github.com/tesseract-ocr/tesseract/releases and add to PATH')
    else:
        print('Linux/macOS: install via package manager (apt/brew)')
