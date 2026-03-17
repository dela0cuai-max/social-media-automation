#!/usr/bin/env python3
"""
Generează imagini pentru social media (opțional)
Folosește API-uri gratuite sau skip dacă nu e necesar
"""
import os
import json
import base64
from datetime import datetime

def should_generate_image():
    """Decide dacă e nevoie de imagine"""
    # Poți genera imagini doar pentru anumite postări
    now = datetime.now()
    
    # Exemplu: imagini doar dimineața
    if now.hour == 8:
        return True
    
    # Sau pentru teme specifice
    try:
        with open('generated_content.json', 'r') as f:
            data = json.load(f)
            if 'tutorial' in data.get('tema', '').lower():
                return True
    except:
        pass
    
    return False

def generate_placeholder_image():
    """Generează o imagine simplă SVG (gratuit)"""
    svg = '''<svg width="1080" height="1080" xmlns="http://www.w3.org/2000/svg">
  <rect width="1080" height="1080" fill="#1a1a1a"/>
  <text x="540" y="500" font-family="Arial, sans-serif" font-size="80" fill="#ffd700" text-anchor="middle">
    Dela0cuAI
  </text>
  <text x="540" y="600" font-family="Arial, sans-serif" font-size="40" fill="#ffffff" text-anchor="middle">
    Automatizare pentru toți
  </text>
</svg>'''
    
    # Salvează ca SVG
    with open('social_image.svg', 'w') as f:
        f.write(svg)
    
    print("✅ Imagine SVG generată!")
    return 'social_image.svg'

def main():
    """Main function"""
    if not should_generate_image():
        print("ℹ️  Nu e nevoie de imagine pentru această postare")
        return
    
    # Pentru început folosim placeholder
    # Poți integra:
    # - Bannerbear API (free tier)
    # - Canva API
    # - HTML/CSS to image services
    # - Sau propriul generator cu Pillow
    
    image_path = generate_placeholder_image()
    
    # Salvează metadata pentru postare
    metadata = {
        'image_path': image_path,
        'image_type': 'svg',
        'generated_at': datetime.now().isoformat()
    }
    
    with open('image_metadata.json', 'w') as f:
        json.dump(metadata, f)

if __name__ == "__main__":
    main()