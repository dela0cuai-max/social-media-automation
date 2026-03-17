#!/usr/bin/env python3
"""
Verifică Google Drive pentru conținut manual
Dacă găsește, îl folosește în loc de AI generat
"""
import os
import json
import requests
from datetime import datetime, timedelta
import base64

# Opțiunea 1: Google Drive API (mai complex dar complet gratuit)
def check_google_drive_api():
    """Verifică folosind Google Drive API"""
    credentials = os.getenv('GOOGLE_CREDENTIALS')
    folder_id = os.getenv('GOOGLE_DRIVE_FOLDER_ID')
    
    if not credentials or not folder_id:
        print("ℹ️  Google Drive not configured")
        return None
    
    # Pentru simplitate, folosim direct link-uri publice
    # În producție, ai folosi OAuth2 flow
    pass

# Opțiunea 2: Google Sheets public (SUPER SIMPLU!)
def check_google_sheets():
    """Verifică un Google Sheets public pentru conținut"""
    # Exemplu spreadsheet public cu postări programate
    # Format: Data | Ora | Conținut | Hashtags | Imagine
    
    SHEET_ID = os.getenv('GOOGLE_SHEET_ID', '1234567890')  # ID-ul sheet-ului tău
    
    # URL pentru CSV export (nu necesită auth!)
    csv_url = f"https://docs.google.com/spreadsheets/d/{SHEET_ID}/export?format=csv"
    
    try:
        response = requests.get(csv_url)
        if response.status_code != 200:
            return None
            
        # Parsează CSV
        lines = response.text.strip().split('\n')
        if len(lines) <= 1:
            return None
            
        # Caută postarea pentru ora curentă
        now = datetime.now()
        today = now.strftime('%Y-%m-%d')
        hour = now.strftime('%H:00')
        
        for line in lines[1:]:  # Skip header
            parts = line.split(',')
            if len(parts) >= 3:
                date, time, content = parts[0], parts[1], parts[2]
                
                # Găsit conținut pentru acum?
                if date.strip() == today and time.strip() == hour:
                    hashtags = parts[3] if len(parts) > 3 else ''
                    image_url = parts[4] if len(parts) > 4 else ''
                    
                    return {
                        'content': content.strip().strip('"'),
                        'hashtags': hashtags.strip().strip('"'),
                        'image_url': image_url.strip().strip('"'),
                        'source': 'google_sheets'
                    }
                    
    except Exception as e:
        print(f"⚠️  Error reading Google Sheets: {e}")
    
    return None

# Opțiunea 3: Folder public Google Drive cu fișiere .txt
def check_drive_folder():
    """Verifică un folder public pentru fișiere text"""
    # Format fișier: 2026-03-17_08-00.txt
    
    folder_url = os.getenv('GOOGLE_DRIVE_FOLDER_URL')
    if not folder_url:
        return None
    
    # Pentru folder-e publice, poți folosi un serviciu third-party gratuit
    # sau direct link-uri către fișiere specifice
    
    now = datetime.now()
    filename = now.strftime('%Y-%m-%d_%H-00.txt')
    
    # Exemplu link direct către fișier
    # https://drive.google.com/uc?id=FILE_ID&export=download
    
    return None

def save_manual_content(content_data):
    """Salvează conținutul manual pentru postare"""
    output = {
        'content': content_data['content'],
        'tema': 'Manual Content',
        'timestamp': datetime.now().isoformat(),
        'platforms': ['telegram', 'discord', 'twitter', 'facebook'],
        'source': 'google_drive',
        'manual': True
    }
    
    # Adaugă hashtags dacă există
    if content_data.get('hashtags'):
        output['content'] += f"\n\n{content_data['hashtags']}"
    
    # Adaugă referință imagine dacă există
    if content_data.get('image_url'):
        output['image_url'] = content_data['image_url']
    
    with open('generated_content.json', 'w', encoding='utf-8') as f:
        json.dump(output, f, ensure_ascii=False, indent=2)
    
    # Marker că avem conținut manual
    with open('manual_content_found.flag', 'w') as f:
        f.write('true')
    
    print("✅ Conținut manual găsit și salvat!")
    print(f"📝 Preview: {output['content'][:100]}...")
    
    return True

def main():
    """Check all sources for manual content"""
    print("🔍 Verific Google Drive pentru conținut manual...")
    
    # Încearcă mai multe surse în ordine
    sources = [
        ('Google Sheets', check_google_sheets),
        ('Drive Folder', check_drive_folder),
        ('Drive API', check_google_drive_api),
    ]
    
    for source_name, check_func in sources:
        print(f"Checking {source_name}...")
        content = check_func()
        
        if content:
            print(f"✅ Conținut găsit în {source_name}!")
            save_manual_content(content)
            return 0
    
    print("ℹ️  Nu am găsit conținut manual, voi folosi AI")
    
    # Șterge flag-ul dacă există
    if os.path.exists('manual_content_found.flag'):
        os.remove('manual_content_found.flag')
    
    return 1

if __name__ == "__main__":
    exit(main())