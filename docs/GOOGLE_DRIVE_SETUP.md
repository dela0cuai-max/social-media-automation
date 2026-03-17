# 📄 Setup Google Drive/Sheets pentru conținut manual

## Opțiunea 1: Google Sheets (RECOMANDAT - Cel mai simplu!)

### 1. Creează un Google Sheet nou

1. Mergi la https://sheets.google.com
2. Creează un spreadsheet nou
3. Copiază structura din `templates/google_sheets_template.csv`

### 2. Format corect:

| Data | Ora | Conținut | Hashtags | Link Imagine |
|------|-----|----------|----------|--------------|
| 2026-03-17 | 08:00 | Textul tău aici | #AI #Tech | https://... |
| 2026-03-17 | 17:00 | Alt text | #Innovation | |

### 3. Fă sheet-ul public:

1. Click pe "Share" (Partajare)
2. "Get link" → Change to "Anyone with the link"
3. Asigură-te că e pe "Viewer" (nu Editor)

### 4. Obține ID-ul:

Din URL: `https://docs.google.com/spreadsheets/d/ACESTA_E_ID_UL/edit`

### 5. Adaugă în GitHub Secrets:

`GOOGLE_SHEET_ID` = ID-ul de mai sus

## Opțiunea 2: Folder Google Drive cu fișiere .txt

### Format nume fișier:
```
2026-03-17_08-00.txt
2026-03-17_17-00.txt
2026-03-17_20-00.txt
```

### Conținut fișier:
```
🚀 Textul tău pentru postare aici!

Poate fi pe mai multe linii.

#Hashtag1 #Hashtag2 #Hashtag3
```

## Opțiunea 3: Google Drive API (avansat)

Pentru control complet, poți folosi Google Drive API cu Service Account.
Vezi documentația Google pentru detalii.

## 🎯 Cum funcționează:

1. La fiecare rulare, sistemul verifică mai întâi Google Drive
2. Dacă găsește conținut pentru ora curentă, îl folosește
3. Dacă nu, generează automat cu AI
4. Tu ai control total - poți pregăti conținut pentru o săptămână înainte!

## 💡 Tips:

- **Programează înainte**: Pregătește conținut pentru toată săptămâna
- **Mix manual + AI**: Lasă unele ore goale pentru AI
- **Imagini**: Adaugă link-uri către imagini în ultima coloană
- **Emoji**: Folosește emoji pentru engagement mai bun
- **Preview**: Verifică în sheet cum va arăta postarea

## 📊 Exemplu de planning:

| Luni-Vineri | Weekend |
|-------------|---------|
| 08:00 - Manual (anunțuri importante) | AI (inspirație) |
| 17:00 - AI (conținut educativ) | Manual (community) |
| 20:00 - Mix | AI (fun content) |

## 🔐 Securitate:

- Sheet-ul e read-only pentru public
- Nimeni nu poate modifica conținutul
- GitHub Actions doar citește, nu scrie
- Poți revoca accesul oricând

## 🚀 Avantaje:

1. **Control total** - modifici conținutul oricând
2. **Preview vizual** - vezi toate postările într-un loc
3. **Colaborare** - poți împărtăși cu echipa
4. **Backup** - Google Drive salvează automat
5. **Zero cod** - editezi direct în browser

---

**Acum poți mixa conținut manual cu AI pentru rezultate perfecte!** 🎉