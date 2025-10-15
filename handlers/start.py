from aiogram import Router, types, F
from aiogram.types import ReplyKeyboardMarkup, ReplyKeyboardRemove
from aiogram.filters import Command
from data.config import ADMINS

router = Router()

user_message = 'Пользователь'
admin_message = 'Админ'


@router.message(Command("start"))
async def cmd_start(message: types.Message) -> None:
    markup = ReplyKeyboardMarkup(
        keyboard=[
            [types.KeyboardButton(text=user_message), 
             types.KeyboardButton(text=admin_message)]
        ],
        resize_keyboard=True
    )

    text: str = (
        "Привет! 👋\n\n"
        "🤖 Я бот-магазин по продаже товаров любой категории.\n\n"
        "🛍️ Чтобы перейти в каталог и выбрать приглянувшиеся "
        "товары воспользуйтесь командой /menu.\n\n"
        "❓ Возникли вопросы? Не проблема! Команда /sos поможет "
        "связаться с админами, которые постараются как можно быстрее откликнуться."
    )
    
    await message.answer(text, reply_markup=markup)


@router.message(F.text == admin_message)
async def admin_mode(message: types.Message) -> None:
    cid: int = message.chat.id
    if cid not in ADMINS:
        ADMINS.append(cid)

    await message.answer('Включен админский режим.',
                         reply_markup=ReplyKeyboardRemove())


@router.message(F.text == user_message)
async def user_mode(message: types.Message) -> None:
    cid: int = message.chat.id
    if cid in ADMINS:
        ADMINS.remove(cid)

    await message.answer('Включен пользовательский режим.',
                         reply_markup=ReplyKeyboardRemove())