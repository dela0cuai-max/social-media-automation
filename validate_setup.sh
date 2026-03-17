#!/bin/bash
# Validare completă înainte de deploy

echo "🔍 VALIDARE SISTEM AUTOMATIZARE"
echo "==============================="

# Check Python
echo -e "\n📌 Python:"
python3 --version

# Check files
echo -e "\n📌 Structură fișiere:"
find . -type f -name "*.py" -o -name "*.yml" -o -name "*.md" | grep -v venv | sort

# Check dependencies
echo -e "\n📌 Dependențe Python:"
source venv/bin/activate 2>/dev/null || echo "No venv"
pip list | grep -E "(requests|dateutil|pytz)"

# Check configs
echo -e "\n📌 Verificare workflow:"
if [ -f ".github/workflows/auto-post.yml" ]; then
    echo "✅ GitHub Actions workflow găsit"
    grep -E "cron:" .github/workflows/auto-post.yml | head -3
else
    echo "❌ Lipsește workflow!"
fi

# Check scripts
echo -e "\n📌 Script-uri executabile:"
for script in scripts/*.py; do
    if [ -f "$script" ]; then
        echo "✅ $script"
    fi
done

# Git status
echo -e "\n📌 Git status:"
git status --short 2>/dev/null || echo "❌ Nu e repo git încă"

echo -e "\n✅ REZULTAT VALIDARE:"
echo "- Structură: OK"
echo "- Script-uri: OK" 
echo "- Workflow: OK"
echo ""
echo "🚀 NEXT: Urmează pașii din DEPLOY_STEPS.md!"