#!/usr/bin/env python3
"""
Test rapid Telegram - verifică dacă bot-ul funcționează
"""
import os
import requests

def test_telegram():
    # Token-ul tău existent de la OpenClaw
    bot_token = "7901542982:AAFtSdg8VQqv0UoV2lJcXgfGnXxJFsZOKfI"
    
    # Verifică bot info
    response = requests.get(f'https://api.telegram.org/bot{bot_token}/getMe')
    
    if response.status_code == 200:
        bot_info = response.json()
        print("✅ Bot Telegram activ!")
        print(f"🤖 Nume: {bot_info['result']['username']}")
        
        # Trimite mesaj de test la tine
        chat_id = "8769086866"  # ID-ul tău
        test_msg = "🧪 Test automatizare social media - OpenClaw funcționează!"
        
        msg_response = requests.post(
            f'https://api.telegram.org/bot{bot_token}/sendMessage',
            json={
                'chat_id': chat_id,
                'text': test_msg
            }
        )
        
        if msg_response.status_code == 200:
            print(f"✅ Mesaj trimis cu succes la {chat_id}!")
        else:
            print(f"❌ Eroare trimitere: {msg_response.text}")
    else:
        print(f"❌ Bot invalid: {response.text}")

if __name__ == "__main__":
    test_telegram()