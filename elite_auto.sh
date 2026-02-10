#!/data/data/com.termux/files/usr/bin/bash

# ===== Config =====
REPO_PATH="$HOME/EliteHustlerTracker"
TRACKER_FILE="hustler_tracker.py"
DATA_FILE="tracker_data.json"
WHATSAPP_NUMBER="254722912595"  # Replace with your WhatsApp number (no +)

# ===== Go to repo =====
cd "$REPO_PATH" || exit

# ===== Run Python tracker =====
python3 "$TRACKER_FILE"

# ===== Git add & commit =====
git add "$TRACKER_FILE" "$DATA_FILE"
git commit -m "EliteHustlerTracker auto commit $(date '+%Y-%m-%d %H:%M:%S')" 2>/dev/null

# ===== Git push =====
git push origin main

# ===== Read tracker summary =====
if [ -f "$DATA_FILE" ]; then
    SALES=$(jq -r '.daily_sales // 0' "$DATA_FILE")
    EXPENSES=$(jq -r '.daily_expenses // 0' "$DATA_FILE")
    PROFIT=$(jq -r '.daily_profit // 0' "$DATA_FILE")
else
    SALES=0
    EXPENSES=0
    PROFIT=0
fi

SUMMARY="EliteHustlerTracker Summary:%0ASales: $SALES%0AExpenses: $EXPENSES%0AProfit: $PROFIT"

# ===== Open WhatsApp via Termux =====
termux-open-url "https://wa.me/$WHATSAPP_NUMBER?text=$SUMMARY"

echo "✅ Tracker committed, pushed, and WhatsApp summary ready!"
