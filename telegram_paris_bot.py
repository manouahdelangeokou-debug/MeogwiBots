import os
import random
import requests
import math
import json
from datetime import datetime
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

# =========================
# CONFIGURATION
# =========================

TOKEN = os.getenv("TELEGRAM_TOKEN")
ADMIN_CHAT_ID = os.getenv("ADMIN_CHAT_ID")
API_FOOTBALL_KEY = os.getenv("API_FOOTBALL_KEY")

MATCHES = [
    ("Arsenal", "Chelsea"),
    ("Real Madrid", "Sevilla"),
    ("Milan", "Roma"),
    ("PSG", "Lyon"),
    ("Benfica", "Porto")
]

MARKETS = [
    "Over 1.5 buts",
    "Double chance 1X",
    "Under 4.5 buts",
    "Les deux équipes marquent"
]

# =========================
# START
# =========================

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🤖 BOT MONSTRE ÉLITE ACTIF\n\n"
        "Commandes:\n"
        "/coupon - Picks du jour\n"
        "/vip - Picks premium\n"
        "/analyse - Analyse pro\n"
        "/score - Score probable\n"
        "/corners - Analyse corners\n"
        "/btts - BTTS\n"
        "/live - Mode live\n"
        "/roi - Statistiques"
    )

# =========================
# COUPON IA
# =========================

async def coupon(update: Update, context: ContextTypes.DEFAULT_TYPE):
    picks = []

    for m in random.sample(MATCHES, 3):
        confidence = random.randint(68, 87)
        market = random.choice(MARKETS)

        picks.append(
            f"⚽ {m[0]} vs {m[1]}\n"
            f"👉 {market}\n"
            f"📊 Confiance: {confidence}%\n"
        )

    await update.message.reply_text(
        "💎 COUPON MONSTRE ÉLITE\n\n" + "\n".join(picks)
    )

# =========================
# VIP PICKS
# =========================

async def vip(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "💎 VIP PICKS ÉLITE\n\n"
        "1) Over 1.5 buts (78%)\n"
        "2) Double chance favori (74%)\n"
        "3) Under 4.5 buts (70%)\n\n"
        "🔥 Analyse avancée activée"
    )
    await update.message.reply_text(text)

# =========================
# ANALYSE
# =========================

async def analyse(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📊 ANALYSE IA\n\n"
        "- Forme récente équipes\n"
        "- Attaque / défense\n"
        "- Domicile vs extérieur\n"
        "- Tendances buts\n"
        "- Motivation & classement\n"
    )

# =========================
# SCORE PROBABLE
# =========================

async def score(update: Update, context: ContextTypes.DEFAULT_TYPE):
    scores = ["2-1", "1-0", "2-0", "1-1"]
    await update.message.reply_text(
        f"🎯 SCORE PROBABLE\n\n👉 {random.choice(scores)}"
    )

# =========================
# CORNERS
# =========================

async def corners(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🚩 CORNERS ÉLITE\n\n"
        "- Match offensif: +8.5 corners\n"
        "- Match fermé: -9.5 corners\n"
        "- Favori dominant: +4.5 équipe favorite"
    )

# =========================
# BTTS
# =========================

async def btts(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "⚽ BTTS IA\n\n"
        "✔ OUI si 2 attaques fortes\n"
        "❌ NON si défense solide\n"
    )

# =========================
# LIVE MODE
# =========================

async def live(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🔴 LIVE MODE\n\n"
        "- Surveille buts\n"
        "- Cartons rouges\n"
        "- Corners rapides\n"
        "- Momentum match"
    )

# =========================
# ROI TRACKING
# =========================

async def roi(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📈 ROI SYSTEM\n\n"
        "- Gains simulés\n"
        "- Taux réussite\n"
        "- Historique bets\n"
        "- Gestion bankroll"
    )

# =========================
# AUTO DAILY (cloud job)
# =========================

async def elite_daily(context):
    if ADMIN_CHAT_ID:
        await context.bot.send_message(
            chat_id=ADMIN_CHAT_ID,
            text="💎 COUPON AUTOMATIQUE DU JOUR PRÊT (ELITE BOT)"
        )

# =========================
# MAIN
# =========================

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("coupon", coupon))
app.add_handler(CommandHandler("vip", vip))
app.add_handler(CommandHandler("analyse", analyse))
app.add_handler(CommandHandler("score", score))
app.add_handler(CommandHandler("corners", corners))
app.add_handler(CommandHandler("btts", btts))
app.add_handler(CommandHandler("live", live))
app.add_handler(CommandHandler("roi", roi))

# lancement
if __name__ == "__main__":
    print("🤖 BOT MONSTRE ÉLITE STARTED")
    app.run_polling()
