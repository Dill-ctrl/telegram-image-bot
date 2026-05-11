import os
import urllib.parse
import requests
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

BOT_TOKEN = os.environ.get("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🎨 Halo! Saya bot generate gambar!\n\n"
        "Cara pakai:\n"
        "Ketik /gambar lalu deskripsi\n\n"
        "Contoh:\n"
        "/gambar kucing lucu memakai topi"
    )

async def gambar(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text("❌ Tulis deskripsi gambarnya!\nContoh: /gambar pemandangan gunung")
        return

    prompt = " ".join(context.args)
    await update.message.reply_text(f"⏳ Sedang membuat gambar...\nTunggu sebentar...")

    encoded = urllib.parse.quote(prompt)
    url = f"https://image.pollinations.ai/prompt/{encoded}?width=512&height=512&nologo=true"

    try:
        response = requests.get(url, timeout=60)
        if response.status_code == 200:
            await update.message.reply_photo(
                photo=url,
                caption=f"✅ Gambar untuk: {prompt}"
            )
        else:
            await update.message.reply_text("❌ Gagal generate gambar, coba lagi.")
    except Exception as e:
        await update.message.reply_text(f"❌ Error: {str(e)}")

async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "💡 Gunakan perintah /gambar diikuti deskripsi\n"
        "Contoh: /gambar sunset di pantai bali"
    )

def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("gambar", gambar))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text))
    app.run_polling()

if __name__ == "__main__":
    main()
