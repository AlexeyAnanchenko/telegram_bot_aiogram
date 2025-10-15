from aiogram.filters import Filter
from aiogram.types import Message
from data.config import ADMINS


class IsUser(Filter):

    # __call__ позволяет объекту вести себя как функция!
    async def __call__(self, message: Message) -> bool:
        return bool(message.from_user and message.from_user.id not in ADMINS)