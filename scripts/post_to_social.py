#!/usr/bin/env python3
"""
Postează pe toate platformele sociale (gratuit)
"""
import os
import json
import requests
from datetime import datetime

def load_content():
    """Încarcă conținutul generat"""
    try:
        with open('generated_content.json', 'r', encoding='utf-8') as f:
            return json.load(f)
    except:
        return {
            'content': '🚀 Automatizare cu AI funcționează! #AI #Automation',
            'platforms': ['telegram', 'discord']
        }

def post_to_telegram(content):
    """Postează pe Telegram (100% gratuit)"""
    bot_token = os.getenv('TELEGRAM_BOT_TOKEN')
    channel_id = os.getenv('TELEGRAM_CHANNEL_ID')
    
    if not bot_token or not channel_id:
        print("⚠️  Telegram credentials missing")
        return False
    
    try:
        response = requests.post(
            f'https://api.telegram.org/bot{bot_token}/sendMessage',
            json={
                'chat_id': channel_id,
                'text': content,
                'parse_mode': 'HTML'
            }
        )
        
        if response.status_code == 200:
            print("✅ Postat pe Telegram!")
            return True
        else:
            print(f"❌ Telegram error: {response.text}")
            return False
    except Exception as e:
        print(f"❌ Telegram exception: {e}")
        return False

def post_to_discord(content):
    """Postează pe Discord (webhook gratuit)"""
    webhook_url = os.getenv('DISCORD_WEBHOOK')
    
    if not webhook_url:
        print("⚠️  Discord webhook missing")
        return False
    
    try:
        response = requests.post(
            webhook_url,
            json={
                'content': content,
                'username': 'Dela0cuAI Bot',
                'avatar_url': 'https://i.imgur.com/4M34hi2.png'
            }
        )
        
        if response.status_code == 204:
            print("✅ Postat pe Discord!")
            return True
        else:
            print(f"❌ Discord error: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Discord exception: {e}")
        return False

def post_to_late(content):
    """Postează prin Late.dev (free tier)"""
    api_key = os.getenv('LATE_API_KEY')
    
    if not api_key:
        print("⚠️  Late.dev API key missing - skipping multi-platform post")
        return False
    
    try:
        # Late.dev permite postare pe multiple platforme simultan
        response = requests.post(
            'https://api.late.dev/v1/posts',
            headers={
                'Authorization': f'Bearer {api_key}',
                'Content-Type': 'application/json'
            },
            json={
                'platforms': ['twitter', 'facebook', 'instagram'],
                'content': {
                    'text': content,
                    'media': []  # Poți adăuga imagini aici
                }
            }
        )
        
        if response.status_code in [200, 201]:
            print("✅ Postat pe Twitter, Facebook, Instagram prin Late.dev!")
            return True
        else:
            print(f"⚠️  Late.dev response: {response.text}")
            return False
    except Exception as e:
        print(f"⚠️  Late.dev exception: {e}")
        return False

def post_to_ifttt(content):
    """Backup: IFTTT webhooks (3 gratuite)"""
    # Poți configura IFTTT să posteze pe orice platformă
    # https://ifttt.com/maker_webhooks
    pass

def main():
    """Main posting function"""
    print("📱 Încep postarea pe social media...")
    
    # Test mode check
    if os.getenv('TEST_MODE', 'false') == 'true':
        print("🧪 TEST MODE - nu postez real, doar simulez")
        print("Conținut care ar fi fost postat:")
        data = load_content()
        print(data['content'])
        return
    
    # Load content
    data = load_content()
    content = data['content']
    
    # Post to each platform
    results = {
        'telegram': post_to_telegram(content),
        'discord': post_to_discord(content),
        'late': post_to_late(content)
    }
    
    # Summary
    successful = sum(1 for v in results.values() if v)
    total = len(results)
    
    print(f"\n📊 Rezumat: {successful}/{total} platforme actualizate")
    
    if successful == 0:
        print("❌ Nicio postare reușită!")
        exit(1)
    else:
        print("✅ Postare completă!")

if __name__ == "__main__":
    main()