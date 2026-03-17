#!/usr/bin/env python3
"""
Test programare și timezone România
"""
import pytz
from datetime import datetime

def test_schedule():
    # Timezone România
    tz_ro = pytz.timezone('Europe/Bucharest')
    now_ro = datetime.now(tz_ro)
    
    print(f"🕐 Ora curentă România: {now_ro.strftime('%H:%M')} ({now_ro.strftime('%Y-%m-%d')})")
    print(f"📅 Ziua: {['Luni', 'Marți', 'Miercuri', 'Joi', 'Vineri', 'Sâmbătă', 'Duminică'][now_ro.weekday()]}")
    
    # Ore de postare
    post_times = ['08:00', '17:00', '20:00']
    
    print("\n📊 Program postări:")
    for time in post_times:
        hour, minute = map(int, time.split(':'))
        post_dt = now_ro.replace(hour=hour, minute=minute, second=0, microsecond=0)
        
        if post_dt > now_ro:
            delta = post_dt - now_ro
            hours = delta.seconds // 3600
            minutes = (delta.seconds % 3600) // 60
            print(f"⏳ {time} - în {hours}h {minutes}m")
        else:
            print(f"✅ {time} - a trecut azi")
    
    # UTC pentru GitHub Actions
    now_utc = datetime.now(pytz.UTC)
    print(f"\n🌍 UTC pentru GitHub: {now_utc.strftime('%H:%M')}")
    
    # Verifică cron
    print("\n⚙️ Cron times (UTC):")
    print("- 06:00 UTC → 08:00 România")
    print("- 15:00 UTC → 17:00 România") 
    print("- 18:00 UTC → 20:00 România")

if __name__ == "__main__":
    test_schedule()