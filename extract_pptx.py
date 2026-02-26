#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from pptx import Presentation
import json

pptx_file = "深圳复礼供应链.pptx"

try:
    prs = Presentation(pptx_file)
    
    content = {
        "total_slides": len(prs.slides),
        "slides": []
    }
    
    for slide_num, slide in enumerate(prs.slides, 1):
        slide_data = {
            "slide_number": slide_num,
            "shapes": []
        }
        
        for shape in slide.shapes:
            shape_info = {
                "type": shape.shape_type,
                "name": shape.name,
            }
            
            # 提取文本内容
            if hasattr(shape, "text"):
                shape_info["text"] = shape.text
            
            # 提取表格内容
            if shape.has_table:
                table = shape.table
                rows = []
                for row in table.rows:
                    cells = [cell.text for cell in row.cells]
                    rows.append(cells)
                shape_info["table"] = rows
            
            slide_data["shapes"].append(shape_info)
        
        content["slides"].append(slide_data)
    
    # 保存为JSON
    with open("pptx_content.json", "w", encoding="utf-8") as f:
        json.dump(content, f, ensure_ascii=False, indent=2)
    
    print("✓ 成功提取PPTX内容")
    print(f"✓ 总页数: {len(prs.slides)}")
    print("✓ 内容已保存到 pptx_content.json")
    
except Exception as e:
    print(f"✗ 错误: {e}")
