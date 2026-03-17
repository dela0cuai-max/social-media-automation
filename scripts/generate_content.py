#!/usr/bin/env python3
"""
Generează conținut pentru social media folosind AI gratuit
"""
import os
import json
import requests
from datetime import datetime
import pytz

# Calendar postări
CALENDAR = {
    "luni": {
        "08:00": {"tema": "Ce este AI?", "hashtags": ["AI", "Inteligenta", "Tech"]},
        "17:00": {"tema": "Tool AI săptămânii", "hashtags": ["AITools", "Productivitate"]},
        "20:00": {"tema": "AI în viața de zi cu zi", "hashtags": ["AIDaily", "Innovation"]}
    },
    "marți": {
        "08:00": {"tema": "Tutorial AI", "hashtags": ["Tutorial", "LearnAI"]},
        "17:00": {"tema": "Automatizare cu AI", "hashtags": ["Automation", "AIWork"]},
        "20:00": {"tema": "Viitorul cu AI", "hashtags": ["Future", "AITrends"]}
    },
    "miercuri": {
        "08:00": {"tema": "AI vs Om", "hashtags": ["AIvsHuman", "Tech"]},
        "17:00": {"tema": "Etică în AI", "hashtags": ["AIEthics", "Responsible"]},
        "20:00": {"tema": "Success Story AI", "hashtags": ["Success", "AIStory"]}
    },
    "joi": {
        "08:00": {"tema": "3 Mituri despre AI", "hashtags": ["Myths", "AIFacts"]},
        "17:00": {"tema": "AI pentru business", "hashtags": ["Business", "AIStrategy"]},
        "20:00": {"tema": "Q&A despre AI", "hashtags": ["QA", "AskAI"]}
    },
    "vineri": {
        "08:00": {"tema": "Weekend Challenge AI", "hashtags": ["Challenge", "WeekendAI"]},
        "17:00": {"tema": "Resurse AI gratuite", "hashtags": ["FreeAI", "Resources"]},
        "20:00": {"tema": "Recapitulare săptămână", "hashtags": ["WeeklyAI", "Recap"]}
    },
    "sâmbătă": {
        "08:00": {"tema": "Experiment AI", "hashtags": ["Experiment", "TryAI"]},
        "17:00": {"tema": "Community AI", "hashtags": ["Community", "AITogether"]},
        "20:00": {"tema": "Fun cu AI", "hashtags": ["Fun", "AICreative"]}
    },
    "duminică": {
        "08:00": {"tema": "Inspirație AI", "hashtags": ["Inspiration", "Sunday"]},
        "17:00": {"tema": "Planuri săptămâna viitoare", "hashtags": ["Planning", "NextWeek"]},
        "20:00": {"tema": "Reflecții AI", "hashtags": ["Thoughts", "AIReflection"]}
    }
}

def get_current_content():
    """Obține conținutul pentru ora curentă"""
    # Timezone România
    tz = pytz.timezone('Europe/Bucharest')
    now = datetime.now(tz)
    
    day_name = ['luni', 'marți', 'miercuri', 'joi', 'vineri', 'sâmbătă', 'duminică'][now.weekday()]
    hour = now.strftime("%H:00")
    
    # Pentru teste, folosește prima postare disponibilă
    if os.getenv('TEST_MODE', 'false') == 'true':
        day_name = 'luni'
        hour = '08:00'
    
    if day_name in CALENDAR and hour in CALENDAR[day_name]:
        return CALENDAR[day_name][hour]
    
    # Fallback
    return {
        "tema": "Descoperă lumea AI",
        "hashtags": ["AI", "Technology", "Innovation"]
    }

def generate_with_ai(tema, hashtags):
    """Generează conținut folosind OpenRouter AI gratuit"""
    api_key = os.getenv('OPENROUTER_API_KEY')
    if not api_key:
        print("⚠️  Nu am OPENROUTER_API_KEY, folosesc conținut predefinit")
        return generate_fallback_content(tema, hashtags)
    
    prompt = f"""Creează o postare pentru social media despre: {tema}
    
Cerințe:
- Maxim 280 caractere (pentru Twitter)
- Ton prietenos și educativ
- Include emoji-uri relevante
- NU include hashtag-uri (le adaug separat)
- Limba: Română
- Fii concis și captivant"""
    
    try:
        response = requests.post(
            'https://api.openrouter.ai/v1/chat/completions',
            headers={
                'Authorization': f'Bearer {api_key}',
                'Content-Type': 'application/json',
                'HTTP-Referer': 'https://github.com/dela0cuai/social-automation'
            },
            json={
                'model': 'openrouter/hunter-alpha:free',
                'messages': [
                    {'role': 'system', 'content': 'Ești un expert în social media care creează conținut captivant despre AI în limba română.'},
                    {'role': 'user', 'content': prompt}
                ],
                'max_tokens': 150,
                'temperature': 0.8
            }
        )
        
        if response.status_code == 200:
            content = response.json()['choices'][0]['message']['content'].strip()
            # Adaugă hashtag-uri
            hashtag_str = ' '.join([f'#{tag}' for tag in hashtags])
            return f"{content}\n\n{hashtag_str}\n\n#Dela0cuAI #Romania"
        else:
            print(f"⚠️  AI Error: {response.status_code}")
            return generate_fallback_content(tema, hashtags)
            
    except Exception as e:
        print(f"⚠️  Exception: {e}")
        return generate_fallback_content(tema, hashtags)

def generate_fallback_content(tema, hashtags):
    """Conținut predefinit în caz că AI nu funcționează"""
    templates = {
        "Ce este AI?": "🤖 Inteligența Artificială nu e science fiction - e realitatea de azi! Învață cum AI îți poate transforma viața și munca.",
        "Tool AI săptămânii": "🛠️ Descoperă tool-ul AI care îți salvează 2 ore pe zi! Automatizare simplă pentru toți.",
        "Tutorial AI": "📚 Pas cu pas: Cum să folosești AI fără să fii programator. Tutorial simplu pentru începători!",
        "3 Mituri despre AI": "🎭 Mituri despre AI demontate: 1) Nu fură joburi - creează altele noi 2) Nu e doar pentru tech 3) Nu e complicat!",
        "Weekend Challenge AI": "🎯 Challenge de weekend: Creează prima ta imagine cu AI! Cine se alătură?",
        "Success Story AI": "🌟 Poveste reală: Cum am automatizat 80% din task-uri cu AI și am câștigat 4 ore pe zi!"
    }
    
    content = templates.get(tema, f"🚀 {tema} - Descoperă cum AI schimbă lumea!")
    hashtag_str = ' '.join([f'#{tag}' for tag in hashtags])
    
    return f"{content}\n\n{hashtag_str}\n\n#Dela0cuAI #Romania #Automatizare"

def main():
    """Main function"""
    # Verifică dacă avem deja conținut manual
    if os.path.exists('manual_content_found.flag'):
        print("ℹ️  Folosesc conținutul manual din Google Drive")
        return
    
    print("🤖 Generez conținut pentru social media...")
    
    content_data = get_current_content()
    content = generate_with_ai(content_data['tema'], content_data['hashtags'])
    
    # Salvează pentru următorul script
    output = {
        'content': content,
        'tema': content_data['tema'],
        'timestamp': datetime.now().isoformat(),
        'platforms': ['telegram', 'discord', 'twitter', 'facebook']
    }
    
    with open('generated_content.json', 'w', encoding='utf-8') as f:
        json.dump(output, f, ensure_ascii=False, indent=2)
    
    print("✅ Conținut generat și salvat!")
    print(f"📝 Preview: {content[:100]}...")

if __name__ == "__main__":
    main()