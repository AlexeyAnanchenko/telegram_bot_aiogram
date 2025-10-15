from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import Command
from aiogram.utils.keyboard import ReplyKeyboardBuilder

from filters import IsAdmin, IsUser

user_router = Router()
user_router.message.filter(IsUser())

admin_router = Router()
admin_router.message.filter(IsAdmin())

# Тексты кнопок
CATALOG = '🛍️ Каталог'
CART = '🛒 Корзина'
DELIVERY_STATUS = '🚚 Статус заказа'

SETTINGS = '⚙️ Настройка каталога'
ORDERS = '🚚 Заказы'
QUESTIONS = '❓ Вопросы'


@admin_router.message(Command('menu'))
async def admin_menu(message: Message):
    builder = ReplyKeyboardBuilder()
    builder.button(text=SETTINGS)
    builder.button(text=QUESTIONS)
    builder.button(text=ORDERS)
    builder.adjust(1, 2)  # Первая кнопка отдельно, две другие в ряд
    
    await message.answer(
        'Меню администратора',
        reply_markup=builder.as_markup(resize_keyboard=True)
    )


@user_router.message(Command('menu'))
async def user_menu(message: Message):
    builder = ReplyKeyboardBuilder()
    builder.button(text=CATALOG)
    builder.button(text=CART)
    builder.button(text=DELIVERY_STATUS)
    builder.adjust(1, 1, 1)  # Все кнопки по одной в строке
    
    await message.answer(
        'Главное меню',
        reply_markup=builder.as_markup(resize_keyboard=True)
    )
