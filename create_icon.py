#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Script tạo icon đẹp cho PDF Cutter App
"""

from PIL import Image, ImageDraw, ImageFont
import os

def create_icon():
    """Tạo file icon app.ico"""
    
    # Tạo ảnh 256x256 với nền gradient (dark blue)
    img = Image.new('RGB', (256, 256), color=(30, 41, 59))  # Dark slate blue
    draw = ImageDraw.Draw(img)
    
    # Vẽ một hình vuông tròn làm background cho icon
    margin = 30
    draw.ellipse(
        [(margin, margin), (256-margin, 256-margin)],
        fill=(59, 130, 246),  # Blue
        outline=(96, 165, 250),
        width=3
    )
    
    # Vẽ icon PDF (một hình chữ nhật)
    rect_x1, rect_y1 = 80, 70
    rect_x2, rect_y2 = 176, 150
    draw.rectangle([(rect_x1, rect_y1), (rect_x2, rect_y2)], fill=(255, 255, 255))
    
    # Vẽ text "PDF" trên icon
    try:
        # Cố gắng dùng font mặc định
        font = ImageFont.load_default()
    except:
        font = None
    
    # Vẽ đoạn gạch ngang (giống như trang PDF)
    line_y = 160
    for i in range(3):
        draw.line([(85, line_y + i*15), (171, line_y + i*15)], fill=(200, 200, 200), width=2)
    
    # Vẽ emoji ✂️ ở dưới
    text = "✂️"
    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]
    text_x = (256 - text_width) // 2
    text_y = 180
    
    # Vẽ nền tròn cho emoji
    emoji_radius = 35
    draw.ellipse(
        [(text_x - emoji_radius, text_y - emoji_radius),
         (text_x + emoji_radius + text_width, text_y + emoji_radius + text_height)],
        fill=(251, 146, 60)  # Orange
    )
    
    # Lưu file icon
    icon_path = os.path.join(os.path.dirname(__file__), 'app.ico')
    img.save(icon_path, format='ICO', sizes=[(256, 256), (128, 128), (64, 64), (32, 32), (16, 16)])
    
    print(f"✅ Icon đã được tạo: {icon_path}")
    return icon_path

if __name__ == "__main__":
    try:
        create_icon()
        print("🎨 Icon đã sẵn sàng! Bạn có thể sử dụng cho shortcut hoặc build_exe.py")
    except Exception as e:
        print(f"❌ Lỗi tạo icon: {e}")
        print("💡 Nếu lỗi, hãy cài Pillow: pip install pillow")
