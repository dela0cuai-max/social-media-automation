#!/bin/bash
# Test local înainte de push pe GitHub

echo "🧪 Test automatizare locală..."

# Activează virtual environment dacă există
if [ -d "venv" ]; then
    source venv/bin/activate
fi

# Setează variabile de test
export TEST_MODE="true"
export OPENROUTER_API_KEY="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"

# Curăță fișiere vechi
rm -f generated_content.json manual_content_found.flag

# Rulează scripturi
echo "0️⃣ Verifică Google Drive (va eșua - e normal)..."
python3 scripts/check_google_drive.py || echo "✅ Normal - nu avem Google Drive configurat"

echo -e "\n1️⃣ Generez conținut cu AI..."
python3 scripts/generate_content.py

echo -e "\n2️⃣ Generez imagine..."
python3 scripts/generate_image.py

echo -e "\n3️⃣ Simulez postare..."
python3 scripts/post_to_social.py

echo -e "\n📄 Conținut generat:"
cat generated_content.json 2>/dev/null | python3 -m json.tool

echo -e "\n✅ Test complet! Verifică output-ul de mai sus."
echo "Dacă totul e OK, urmează instrucțiunile din README.md"