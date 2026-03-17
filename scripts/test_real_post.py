#!/usr/bin/env python3
"""
Test real de postare - webhook gratuit pentru verificare
"""
import requests
import json

def test_with_webhook():
    """Test cu webhook.site - gratuit și instant"""
    
    # Webhook gratuit de test
    webhook_url = "https://webhook.site/unique-url"  # Înlocuiește cu URL real
    
    # Încarcă conținutul generat
    try:
        with open('generated_content.json', 'r') as f:
            data = json.load(f)
            content = data['content']
    except:
        content = "🧪 Test postare automată social media!"
    
    print(f"📝 Conținut de postat:\n{content}\n")
    
    # Simulează postare pe diferite platforme
    platforms = {
        'Discord Webhook': {
            'url': webhook_url,
            'data': {
                'content': content,
                'username': 'Dela0cuAI Bot'
            }
        },
        'Generic Webhook': {
            'url': webhook_url,
            'data': {
                'platform': 'test',
                'message': content,
                'timestamp': '2026-03-17T08:00:00Z'
            }
        }
    }
    
    print("🚀 Testez postarea...\n")
    
    for platform, config in platforms.items():
        try:
            response = requests.post(
                config['url'],
                json=config['data'],
                timeout=5
            )
            
            print(f"✅ {platform}: Status {response.status_code}")
        except Exception as e:
            print(f"ℹ️  {platform}: {str(e)}")
    
    print("\n💡 Pentru test real:")
    print("1. Creează un webhook pe https://webhook.site")
    print("2. Înlocuiește URL-ul în script")
    print("3. Rulează din nou și vezi request-urile!")

if __name__ == "__main__":
    test_with_webhook()