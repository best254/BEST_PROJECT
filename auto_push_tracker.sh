# Paste script → CTRL+O → Enter → CTRL+X#!/data/data/com.termux/files/usr/bin/bash
# EliteHustlerTracker Auto Commit & Push Script
# Fully safe, uses hidden PAT stored in ~/.git-credentials

# Change to repo folder
cd ~/EliteHustlerTracker

# Optional: run tracker to ensure latest data is saved
python3 hustler_tracker.py

# Stage all changes
git add .

# Commit with timestamp
git commit -m "Auto-update: $(date +'%Y-%m-%d %H:%M:%S')"

# Push changes to GitHub using stored PAT
git push origin main
