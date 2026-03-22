import logging
import random
import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton
from aiogram.filters import Command

API_TOKEN = "8613481110:AAHqzLt3z-ITFcaspjWHv0406igxBj-rAbw"

logging.basicConfig(level=logging.INFO)

bot = Bot(token=API_TOKEN)
dp = Dispatcher()

user_games = {}


menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🎯 Guess Number")],
        [KeyboardButton(text="✊✋✌️ RPS")],
        [KeyboardButton(text="❓Quiz")]
    ], resize_keyboard=True
)

@dp.message(Command("start"))
async def start(message: Message):
    await message.answer("👋 O'yinlar botiga xush kelibsiz!", reply_markup=menu)

@dp.message(lambda m: m.text == "🎯 Guess Number")
async def guess_start(message: Message):
    number = random.randint(1, 10)
    user_games[message.from_user.id] = {"game": "guess", "number": number}
    
    await message.answer("🎯 1 dan 10 gacha son o'yladim. Toping!")


@dp.message()
async def handle_games(message: Message):
    user_id = message.from_user.id
    if user_id not in user_games:
        return
    game = user_games[user_id]["game"]
    if game == "guess":
        try:
            guess = int(message.text)
            number = user_games[user_id]["number"]
            
            if guess == number:
                await message.answer("🎉 To'g'ri topdingiz!")
                del user_games[user_id]
            elif guess < number:
                await message.answer("📉 Kattaroq son!")
            else:
                await message.answer("📈 Kichikroq son!")
        except:
            await message.answer("❗ Son kiriting")

@dp.message(lambda m: m.text == "✊✋✌️ RPS")
async def rps_start(message: Message):
    kb = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="✊"), KeyboardButton(text="✋"), KeyboardButton(text="✌️")]
        ], resize_keyboard=True
    )
    user_games[message.from_user.id] = {"game": "rps"}
    await message.answer("Tanlang:", reply_markup=kb)

@dp.message(lambda m: m.text in ["✊", "✋", "✌️"])
async def play_rps(message: Message):
    user_id = message.from_user.id
    
    if user_id not in user_games or user_games[user_id]["game"] != "rps":
        return
    
    choices = ["✊", "✋", "✌️"]
    bot_choice = random.choice(choices)
    
    user_choice = message.text
    
    if user_choice == bot_choice:
        result = "🤝 Durrang"
    elif (user_choice == "✊" and bot_choice == "✌️") or \
         (user_choice == "✋" and bot_choice == "✊") or \
         (user_choice == "✌️" and bot_choice == "✋"):
        result = "🎉 Siz yutdingiz!"
    else:
        result = "😢 Bot yutdi!"
    
    await message.answer(f"Bot: {bot_choice}\n{result}", reply_markup=menu)
    del user_games[user_id]

quiz_questions = [
    {
        "q": "Python qaysi turga kiradi?",
        "options": ["Til", "O'yin", "Telefon"],
        "answer": 0
    },
    {
        "q": "2 + 2 nechchi?",
        "options": ["3", "4", "5"],
        "answer": 1
    }
]

@dp.message(lambda m: m.text == "❓ Quiz")
async def quiz_start(message: Message):
    q = random.choice(quiz_questions)
    user_games[message.from_user.id] = {"game": "quiz", "q": q}
    
    text = f"{q['q']}\n"
    for i, opt in enumerate(q["options"]):
        text += f"{i+1}. {opt}\n"
    
    await message.answer(text)

@dp.message()
async def quiz_answer(message: Message):
    user_id = message.from_user.id
    
    if user_id not in user_games:
        return
    
    if user_games[user_id]["game"] != "quiz":
        return
    
    try:
        answer = int(message.text) - 1
        correct = user_games[user_id]["q"]["answer"]
        
        if answer == correct:
            await message.answer("🎉 To'g'ri!", reply_markup=menu)
        else:
            await message.answer("❌ Noto'g'ri!", reply_markup=menu)
        
        del user_games[user_id]
    except:
        await message.answer("1, 2 yoki 3 ni tanlang")


async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())