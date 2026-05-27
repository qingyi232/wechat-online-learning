# -*- coding: utf-8 -*-
import fitz
import os
import numpy as np
from PIL import Image
import io
import easyocr

pdf_path = r'F:\26dan\基于微信小程序的在线学习平台的设计与实现\qy_基于微信小程序的在线学习平台设计与实现_李钰萍(3)_QQ浏览器转格式.pdf'
output_path = r'F:\26dan\基于微信小程序的在线学习平台的设计与实现\论文OCR文本.txt'

reader = easyocr.Reader(['ch_sim', 'en'], gpu=True)

doc = fitz.open(pdf_path)
all_text = []

for page_num in range(len(doc)):
    page = doc[page_num]
    mat = fitz.Matrix(2.0, 2.0)
    pix = page.get_pixmap(matrix=mat)
    
    img = Image.open(io.BytesIO(pix.tobytes("png")))
    img_np = np.array(img)
    
    result = reader.readtext(img_np)
    page_text = []
    for (bbox, text, confidence) in result:
        page_text.append(text)
    
    text_block = '\n'.join(page_text)
    all_text.append(f'===== 第 {page_num+1} 页 =====\n{text_block}\n')
    print(f'Page {page_num+1}/{len(doc)} done - {len(page_text)} lines', flush=True)

doc.close()

with open(output_path, 'w', encoding='utf-8') as f:
    f.write('\n'.join(all_text))

print(f'\nOCR complete. Output: {output_path}')
