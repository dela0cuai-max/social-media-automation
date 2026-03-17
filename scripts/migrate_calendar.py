#!/usr/bin/env python3
"""
Migrează calendar_postari_saptamana_1.md într-un Google Sheet
"""
import csv
import re
from datetime import datetime, timedelta

def parse_calendar_md():
    """Parsează fișierul markdown existent"""
    # Aici ai putea citi /Users/iancstefan/.openclaw/workspace/calendar_postari_saptamana_1.md
    # și converti în format CSV pentru Google Sheets
    
    print("📋 Exemplu de output pentru Google Sheets:")
    print("Data,Ora,Conținut,Hashtags,Link Imagine")
    
    # Exemplu pentru săptămâna curentă
    base_date = datetime(2026, 3, 17)  # Luni
    
    example_posts = [
        (0, "08:00", "Ce este AI?", "#AI #Tehnologie #Educație"),
        (0, "17:00", "Success Story", "#Poveste #Succes #AI"),
        (1, "08:00", "Primul Tool AI", "#Tools #Începători"),
        (1, "17:00", "Tutorial practic", "#Tutorial #Learn"),
    ]
    
    for day_offset, time, content, tags in example_posts:
        date = base_date + timedelta(days=day_offset)
        print(f'{date.strftime("%Y-%m-%d")},{time},"{content}","{tags}",')

if __name__ == "__main__":
    parse_calendar_md()