#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import fitz

pdf = '深圳复礼供应链.pdf'
try:
    doc = fitz.open(pdf)
    with open('pages_count.txt','w',encoding='utf-8') as f:
        f.write(str(len(doc)))
except Exception as e:
    with open('pages_count.txt','w',encoding='utf-8') as f:
        f.write('ERROR: '+str(e))
