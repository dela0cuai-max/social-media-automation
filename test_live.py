#!/usr/bin/env python3
"""
Test LIVE cu webhook real
"""
import requests
import json
from datetime import datetime

WEBHOOK_URL = "https://webhook.site/03b81703-c75c-4e9a-b885-fa74e5be366c"

def test_live():
    # Încarcă conținutul generat
    with open('generated_content.json', 'r') as f:
        content_data = json.load(f)
    
    # Test 1: Discord format
    print("🔵 Test format Discord...")
    discord_response = requests.post(WEBHOOK_URL, json={
        'username': 'Dela0cuAI Bot',
        'content': content_data['content'],
        'timestamp': datetime.now().isoformat()
    })
    print(f"✅ Discord: {discord_response.status_code}")
    
    # Test 2: Generic social media
    print("\n📱 Test format generic...")
    generic_response = requests.post(WEBHOOK_URL, json={
        'platform': 'multi',
        'message': content_data['content'],
        'platforms': content_data['platforms'],
        'metadata': {
            'tema': content_data['tema'],
            'generated_at': content_data['timestamp']
        }
    })
    print(f"✅ Generic: {generic_response.status_code}")
    
    # Test 3: Late.dev format
    print("\n🚀 Test format Late.dev...")
    late_response = requests.post(WEBHOOK_URL, json={
        'platforms': ['twitter', 'facebook', 'instagram'],
        'content': {
            'text': content_data['content'],
            'media': []
        }
    })
    print(f"✅ Late.dev: {late_response.status_code}")
    
    print(f"\n👀 Vezi request-urile LIVE la:")
    print(f"🔗 https://webhook.site/#!/view/{WEBHOOK_URL.split('/')[-1]}")

if __name__ == "__main__":
    test_live()