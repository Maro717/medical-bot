from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import Application, CallbackQueryHandler, CommandHandler, ContextTypes
import os

# بيانات المواد والمحاضرات مع روابط التحميل
SUBJECTS = {
    "Biochemistry and nutrition": {
        "Lecture 1 -": "https://drive.google.com/file/d/your_file_id_1/view",
        "Lecture 2 -": "https://drive.google.com/file/d/your_file_id_2/view",
        "Lecture 3 -": "https://drive.google.com/file/d/your_file_id_3/view",
        "Lecture 4 -Lipids and Metabolism": "https://drive.google.com/file/d/your_file_id_4/view"
    },
    "Anatomy": {
        "Lecture 1 -": "https://drive.google.com/file/d/your_file_id_5/view",
        "Lecture 2 -": "https://drive.google.com/file/d/your_file_id_6/view",
        "Lecture 3 -": "https://drive.google.com/file/d/your_file_id_7/view",
        "Lecture 4 -": "https://drive.google.com/file/d/your_file_id_8/view"
    },
    "Physiology": {
        "Lecture 1 -": "https://drive.google.com/file/d/your_file_id_9/view",
        "Lecture 2 -": "https://drive.google.com/file/d/your_file_id_10/view",
        "Lecture 3 -": "https://drive.google.com/file/d/your_file_id_11/view",
        "Lecture 4 -": "https://drive.google.com/file/d/your_file_id_12/view"
    },
    "Microbiology": {
        "Lecture 1 -": "https://drive.google.com/file/d/your_file_id_13/view",
        "Lecture 2 -": "https://drive.google.com/file/d/your_file_id_14/view",
        "Lecture 3 -": "https://drive.google.com/file/d/your_file_id_15/view",
        "Lecture 4 -": "https://drive.google.com/file/d/your_file_id_16/view"
    },
    "Statistics": {
        "Lecture 1 -": "https://drive.google.com/file/d/your_file_id_17/view",
        "Lecture 2 -": "https://drive.google.com/file/d/your_file_id_18/view",
        "Lecture 3 -": "https://drive.google.com/file/d/your_file_id_19/view",
        "Lecture 4 -": "https://drive.google.com/file/d/your_file_id_20/view"
    },
    "Terminology": {
        "Lecture 1 -": "https://drive.google.com/file/d/your_file_id_21/view",
        "Lecture 2 -": "https://drive.google.com/file/d/your_file_id_22/view",
        "Lecture 3 -": "https://drive.google.com/file/d/your_file_id_23/view",
        "Lecture 4 -": "https://drive.google.com/file/d/your_file_id_24/view"
    },
    "English": {
        "Lecture 1 -": "https://drive.google.com/file/d/your_file_id_25/view",
        "Lecture 2 -": "https://drive.google.com/file/d/your_file_id_26/view",
        "Lecture 3 -": "https://drive.google.com/file/d/your_file_id_27/view",
        "Lecture 4 -": "https://drive.google.com/file/d/your_file_id_28/view"
    }
}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    keyboard = [
        [InlineKeyboardButton("🧪 Biochemistry and nutrition", callback_data="subject_Biochemistry and nutrition")],
        [InlineKeyboardButton("🦴 Anatomy", callback_data="subject_Anatomy")],
        [InlineKeyboardButton("❤️ Physiology", callback_data="subject_Physiology")],
        [InlineKeyboardButton("🔬 Microbiology", callback_data="subject_Microbiology")],
        [InlineKeyboardButton("📊 Statistics", callback_data="subject_Statistics")],
        [InlineKeyboardButton("📝 Terminology", callback_data="subject_Terminology")],
        [InlineKeyboardButton("🔤 English", callback_data="subject_English")]
    ]
    
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(
        "🎓 **Welcome to Medical Lectures Bot!**\n\n"
        "Choose the subject you want:",
        reply_markup=reply_markup
    )

async def button(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    await query.answer()
    
    data = query.data
    
    if data.startswith("subject_"):
        subject = data.split("_", 1)[1]
        context.user_data['selected_subject'] = subject
        
        keyboard = []
        for lecture in SUBJECTS[subject].keys():
            keyboard.append([InlineKeyboardButton(f"📚 {lecture}", callback_data=f"lecture_{lecture}")])
        
        keyboard.append([InlineKeyboardButton("🔙 Back to Subjects", callback_data="back_to_subjects")])
        
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text(
            f"📖 **Subject: {subject}**\n\n"
            "Choose the lecture you want to download:",
            reply_markup=reply_markup
        )
    
    elif data.startswith("lecture_"):
        lecture = data.split("_", 1)[1]
        subject = context.user_data.get('selected_subject')
        file_url = SUBJECTS[subject][lecture]
        
        await query.message.reply_text(
            f"📚 **{subject}**\n"
            f"🎯 **{lecture}**\n\n"
            f"📎 Download Link:\n{file_url}\n\n"
            "✅ Click the link above to download the lecture"
        )
    
    elif data == "back_to_subjects":
        keyboard = [
            [InlineKeyboardButton("🧪 Biochemistry and nutrition", callback_data="subject_Biochemistry and nutrition")],
            [InlineKeyboardButton("🦴 Anatomy", callback_data="subject_Anatomy")],
            [InlineKeyboardButton("❤️ Physiology", callback_data="subject_Physiology")],
            [InlineKeyboardButton("🔬 Microbiology", callback_data="subject_Microbiology")],
            [InlineKeyboardButton("📊 Statistics", callback_data="subject_Statistics")],
            [InlineKeyboardButton("📝 Terminology", callback_data="subject_Terminology")],
            [InlineKeyboardButton("🔤 English", callback_data="subject_English")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text(
            "🎓 **Choose the subject you want:**",
            reply_markup=reply_markup
        )

def main() -> None:
    # 🔄 استبدل التوكن بالتوكن الحقيقي من BotFather
    application = Application.builder().token("8452606802:AAEKI5vLu-9T7ioF8actSJn9qHEhpf2cfms").build()
    
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CallbackQueryHandler(button))
    
    print("✅ Bot is running! Press Ctrl+C to stop")
    application.run_polling()

if __name__ == "__main__":
    main()