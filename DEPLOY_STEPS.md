# 🚀 PAȘI PENTRU DEPLOY PE GITHUB

## 1. Creează repository pe GitHub

1. Mergi la: https://github.com/new
2. Repository name: `social-media-automation`
3. **IMPORTANT**: Alege "Public" (pentru Actions gratuite!)
4. NU adăuga README/license (le avem deja)

## 2. Push codul local

```bash
cd /Users/iancstefan/Desktop/Atom_creations/social-media-automation

# Inițializează git
git init

# Adaugă toate fișierele
git add .

# Commit inițial
git commit -m "🚀 Sistem automatizare social media - zero cost"

# Adaugă remote (înlocuiește USERNAME cu al tău)
git remote add origin https://github.com/USERNAME/social-media-automation.git

# Push
git push -u origin main
```

## 3. Configurează Secrets în GitHub

Mergi la: Settings → Secrets and variables → Actions → New repository secret

**Obligatoriu:**
- Name: `OPENROUTER_API_KEY`
- Value: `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`

**Opțional pentru Telegram:**
- `TELEGRAM_BOT_TOKEN` - de la @BotFather
- `TELEGRAM_CHANNEL_ID` - ex: -1001234567890 sau @channelname

**Opțional pentru Discord:**
- `DISCORD_WEBHOOK` - din Server Settings → Integrations

**Opțional pentru Google Sheets:**
- `GOOGLE_SHEET_ID` - din URL-ul sheet-ului

## 4. Activează GitHub Actions

1. Mergi la: Actions tab
2. Click pe "I understand my workflows, go ahead and enable them"

## 5. Test manual

1. Actions → "🚀 Postare Automată Social Media"
2. Click "Run workflow"
3. Bifează "Rulează în mod test"
4. Click "Run workflow" (verde)
5. Așteaptă să termine și verifică logs

## 6. Prima postare reală

Sistemul va posta automat la:
- 08:00 (6:00 UTC)
- 17:00 (15:00 UTC)
- 20:00 (18:00 UTC)

Ora României (ajustează cron pentru iarnă/vară)

## 🎯 Checklist final:

- [ ] Repository creat pe GitHub
- [ ] Cod push-uit
- [ ] Secrets configurate
- [ ] Actions activate
- [ ] Test workflow rulat cu succes
- [ ] (Opțional) Google Sheet creat și ID adăugat

## 🔥 Tips:

1. **Primul test** - Modifică cron să ruleze în 5 minute:
   ```yaml
   - cron: '*/5 * * * *'  # La fiecare 5 minute pentru test
   ```

2. **Debug** - Dacă ceva nu merge, verifică:
   - Actions → ultima rulare → logs
   - Secrets sunt corecte
   - Token-urile nu au spații extra

3. **Monitorizare** - GitHub îți trimite email când un workflow eșuează

## 🎉 FELICITĂRI!

Ai creat un sistem de automatizare social media:
- ✅ Zero costuri
- ✅ Postare automată
- ✅ AI pentru conținut
- ✅ Control manual când vrei
- ✅ Scalabil și customizabil

Împărtășește cu comunitatea! 🚀