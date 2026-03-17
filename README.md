# 🚀 Automatizare Social Media - ZERO COST

Sistem complet gratuit pentru postare automată pe social media folosind GitHub Actions.

## ✅ Ce face:

- Postează automat la 8:00, 17:00, 20:00 (ora României)
- **NOU**: Verifică Google Drive/Sheets pentru conținutul tău manual
- Generează conținut cu AI gratuit când nu ai conținut pregătit
- Mix perfect: controlul tău + automatizare AI
- Publică simultan pe:
  - Telegram ✅
  - Discord ✅
  - Twitter/Facebook/Instagram (prin Late.dev) ✅
- Complet gratuit - rulează pe GitHub

## 🛠️ Setup (30 minute)

### 🎯 Quick Links:
- 🚀 [Create GitHub Token](https://github.com/settings/tokens/new)
- 📊 [Your Repository](https://github.com/dela0cuai-max/social-media-automation)
- 🔑 [Add Secrets](https://github.com/dela0cuai-max/social-media-automation/settings/secrets/actions/new)
- ⚡ [GitHub Actions](https://github.com/dela0cuai-max/social-media-automation/actions)

### 1. Fork acest repository

Click pe "Fork" în GitHub pentru a avea propria copie.

### 2. Configurează Secrets

În GitHub repository settings → Secrets → Actions, adaugă:

#### Obligatorii:
- `OPENROUTER_API_KEY` - De la https://openrouter.ai/keys (gratuit)

#### Pentru conținut manual (opțional):
- `GOOGLE_SHEET_ID` - ID-ul Google Sheet-ului tău (vezi docs/GOOGLE_DRIVE_SETUP.md)

#### Platforme sociale (opțional - alege ce vrei):
- `TELEGRAM_BOT_TOKEN` - De la @BotFather pe Telegram
- `TELEGRAM_CHANNEL_ID` - ID-ul canalului tău (ex: @dela0cuai)
- `DISCORD_WEBHOOK` - Din Server Settings → Integrations → Webhooks
- `LATE_API_KEY` - De la https://late.dev (free tier)

### 3. Personalizează conținutul

Editează `scripts/generate_content.py`:
- Modifică tematica postărilor
- Schimbă hashtag-urile
- Ajustează orarul

### 4. Activează Actions

Settings → Actions → General → Allow all actions

### 5. Testează

Actions → "Postare Automată Social Media" → Run workflow → Test mode ✅

## 📊 Platforme suportate

### Gratuite 100%:
- **Telegram** - API complet gratuit, unlimited
- **Discord** - Webhooks gratuite
- **Reddit** - API gratuit cu rate limits generoase
- **Mastodon** - Open source, gratuit

### Cu free tier:
- **Late.dev** - Postare pe 10+ platforme
- **Upload-Post.com** - Instagram, TikTok, YouTube
- **IFTTT** - 3 applets gratuite
- **Zapier** - 100 tasks/lună

## 🤖 AI Gratuit pentru conținut

Folosim modele OpenRouter gratuite:
- Hunter Alpha (1M context!)
- Qwen3 Coder
- Nvidia Nemotron

## 📅 Calendar implicit

| Zi | 08:00 | 17:00 | 20:00 |
|----|-------|-------|-------|
| Luni | Ce este AI? | Tool AI săptămânii | AI în viața de zi cu zi |
| Marți | Tutorial AI | Automatizare cu AI | Viitorul cu AI |
| Miercuri | AI vs Om | Etică în AI | Success Story |
| Joi | 3 Mituri AI | AI pentru business | Q&A |
| Vineri | Challenge | Resurse gratuite | Recapitulare |
| Weekend | Experimente | Community | Fun & Inspirație |

## 🔧 Comenzi utile

```bash
# Rulare manuală
# GitHub → Actions → Run workflow

# Vezi log-uri
# GitHub → Actions → Click pe ultima rulare

# Modifică orarul
# Editează .github/workflows/auto-post.yml → cron
```

## 💡 Tips & Tricks

1. **Imagini**: Adaugă `generate_image.py` pentru imagini AI gratuite
2. **Analytics**: Folosește UTM tags pentru tracking
3. **A/B Testing**: Rulează 2 variante și compară engagement
4. **Backup**: IFTTT ca fallback dacă o platformă pică

## 🆘 Troubleshooting

**"Nu postează"**
- Verifică Secrets în GitHub
- Verifică timezone în cron
- Vezi logs în Actions

**"Content repetitiv"**
- Crește temperatura AI (0.8 → 0.9)
- Adaugă mai multe template-uri

**"Rate limit"**
- Folosește mai multe modele gratuite
- Distribuie postările în timp

## 📈 Următorii pași

1. Adaugă mai multe platforme
2. Implementează analytics
3. Creează dashboard
4. A/B testing automat

## 📜 Licență

MIT - Folosește cum vrei!

---

**Făcut cu ❤️ de Dela0cuAI - Automatizare pentru toți!**