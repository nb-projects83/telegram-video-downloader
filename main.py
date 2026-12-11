import os
from telegram import Update
from telegram.ext import Application, MessageHandler, ContextTypes, filters

BOT_TOKEN = os.getenv("BOT_TOKEN")


async def handle_video(update: Update, context: ContextTypes.DEFAULT_TYPE):
    video = update.message.video

    if not video:
        await update.message.reply_text(
            "שלח לי סרטון."
        )
        return

    await update.message.reply_text(
        "קיבלתי את הסרטון, שולח אותו בחזרה..."
    )

    file = await context.bot.get_file(video.file_id)

    path = f"{video.file_unique_id}.mp4"

    await file.download_to_drive(path)

    with open(path, "rb") as f:
        await update.message.reply_video(video=f)

    os.remove(path)


def main():
    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(
        MessageHandler(filters.VIDEO, handle_video)
    )

    print("Bot Started")

    app.run_polling()


if __name__ == "__main__":
    main()
