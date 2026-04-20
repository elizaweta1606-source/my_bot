import asyncio
import random
import logging
import os
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from flask import Flask, request

# Включаем логирование, чтобы видеть, что происходит на сервере
logging.basicConfig(level=logging.INFO)

# --- ВСТАВЬ СВОЙ ТОКЕН СЮДА ---
TOKEN = "8097813407:AAE2mauLKcl4cQb3rvsp3qO8P39dv8AdhC4"
# -----------------------------

bot = Bot(token=TOKEN)
dp = Dispatcher()
app = Flask(__name__) # Создаем веб-сервер

# --- ТВОЯ БАЗА ДАННЫХ (words) ---
# Здесь вставь весь свой словарь words без изменений
words = {
    "marketing": {
        "ru": "процесс продвижения товаров и услуг",
        "example": "Marketing helps businesses grow."
    },
    "seo": {
        "ru": "оптимизация сайта для поисковых систем",
        "example": "SEO improves website visibility."
    },
    "brand": {
        "ru": "образ компании или продукта",
        "example": "Apple is a strong brand."
    },
    "target": {
        "ru": "целевая аудитория или цель",
        "example": "We need to identify our target audience."
    },
    "audience": {
        "ru": "аудитория, группа людей",
        "example": "The audience liked the presentation."
    },
    "product": {
        "ru": "товар или продукт",
        "example": "This product is very popular."
    },
    "service": {
        "ru": "услуга",
        "example": "The company provides excellent service."
    },
    "advertising": {
        "ru": "реклама",
        "example": "Advertising increases sales."
    },
    "promotion": {
        "ru": "продвижение товара",
        "example": "Promotion is important for new products."
    },
    "customer": {
        "ru": "клиент, покупатель",
        "example": "Customer satisfaction is important."
    },
    "demand": {
        "ru": "спрос",
        "example": "There is high demand for this product."
    },
    "supply": {
        "ru": "предложение",
        "example": "Supply is limited."
    },
    "price": {
        "ru": "цена",
        "example": "The price is too high."
    },
    "discount": {
        "ru": "скидка",
        "example": "We offer a 10% discount."
    },
    "sale": {
        "ru": "распродажа",
        "example": "The store has a big sale."
    },
    "profit": {
        "ru": "прибыль",
        "example": "The company made a profit."
    },
    "loss": {
        "ru": "убыток",
        "example": "The business suffered a loss."
    },
    "budget": {
        "ru": "бюджет",
        "example": "We need to plan the budget."
    },
    "strategy": {
        "ru": "стратегия",
        "example": "We developed a new strategy."
    },
    "plan": {
        "ru": "план",
        "example": "The plan was successful."
    },
    "analysis": {
        "ru": "анализ",
        "example": "Market analysis is important."
    },
    "research": {
        "ru": "исследование",
        "example": "We conducted research."
    },
    "competition": {
        "ru": "конкуренция",
        "example": "Competition is strong."
    },
    "competitor": {
        "ru": "конкурент",
        "example": "Our competitor launched a new product."
    },
    "market": {
        "ru": "рынок",
        "example": "The market is growing."
    },
    "trend": {
        "ru": "тенденция",
        "example": "This trend is popular now."
    },
    "growth": {
        "ru": "рост",
        "example": "The company shows growth."
    },
    "development": {
        "ru": "развитие",
        "example": "Development takes time."
    },
    "innovation": {
        "ru": "инновация",
        "example": "Innovation drives progress."
    },
    "technology": {
        "ru": "технология",
        "example": "Technology is evolving fast."
    },
    "platform": {
        "ru": "платформа",
        "example": "This platform is user-friendly."
    },
    "content": {
        "ru": "контент",
        "example": "Content should be engaging."
    },
    "design": {
        "ru": "дизайн",
        "example": "The design looks modern."
    },
    "interface": {
        "ru": "интерфейс",
        "example": "The interface is simple."
    },
    "experience": {
        "ru": "опыт пользователя",
        "example": "User experience is important."
    },
    "feedback": {
        "ru": "обратная связь",
        "example": "We received positive feedback."
    },
    "review": {
        "ru": "отзыв",
        "example": "Customers left good reviews."
    },
    "rating": {
        "ru": "рейтинг",
        "example": "The app has a high rating."
    },
    "goal": {
        "ru": "цель",
        "example": "Our goal is to grow."
    },
    "result": {
        "ru": "результат",
        "example": "The result was impressive."
    },
    "success": {
        "ru": "успех",
        "example": "The project was a success."
    },
    "failure": {
        "ru": "провал",
        "example": "Failure is part of learning."
    },
    "team": {
        "ru": "команда",
        "example": "The team worked well."
    },
    "leader": {
        "ru": "лидер",
        "example": "He is a strong leader."
    },
    "manager": {
        "ru": "менеджер",
        "example": "The manager made a decision."
    },
    "project": {
        "ru": "проект",
        "example": "The project is finished."
    },
    "deadline": {
        "ru": "срок сдачи",
        "example": "The deadline is tomorrow."
    },
    "task": {
        "ru": "задача",
        "example": "I completed the task."
    },
    "process": {
        "ru": "процесс",
        "example": "The process takes time."
    },
    "system": {
        "ru": "система",
        "example": "The system works well."
    }
}
# -----------------------------

# --- ВСЕ ТВОИ ХЭНДЛЕРЫ (start, help, random, get_word) ---
@dp.message(Command("start"))
async def start(message: types.Message):
    await message.answer(
        "Привет! 👋\n\n"
        "Я бот-справочник 📚\n"
        "Напиши слово, и я дам его значение.\n\n"
        "/help — помощь\n"
        "/random — случайное слово"
    )

@dp.message(Command("help"))
async def help_cmd(message: types.Message):
    await message.answer("Напиши слово, и я объясню его 🙂")

@dp.message(Command("random"))
async def random_word(message: types.Message):
    word = random.choice(list(words.keys()))
    data = words[word]
    await message.answer(f"🎲 {word}\n{data['ru']}")

@dp.message()
async def get_word(message: types.Message):
    word = message.text.lower()
    if word in words:
        data = words[word]
        await message.answer(
            f"📚 {word}\n\n"
            f"{data['ru']}\n\n"
            f"💡 {data['example']}"
        )
    else:
        await message.answer("❌ Я пока не знаю это слово")
# --------------------------------------------------

# --- ЭТО ВАЖНО: Веб-сервер для Render ---
# Эта функция нужна Render, чтобы проверить, что бот жив
@app.route('/')
@app.route('/health')
def health_check():
    return "Бот работает!"

# Эта функция запускает твоего бота в фоне
async def run_bot():
    await dp.start_polling(bot)

# Здесь мы запускаем и бота, и веб-сервер
def run_flask():
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)

if __name__ == "__main__":
    loop = asyncio.get_event_loop()
    # Запускаем бота в отдельной задаче
    loop.create_task(run_bot())
    # Запускаем веб-сервер в основном потоке
    run_flask()
