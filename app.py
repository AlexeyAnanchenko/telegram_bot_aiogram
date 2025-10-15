import logging

from loader import dp, db, bot
from handlers.start import router as start_router
from handlers.user import admin_router, user_router
from utils.db import DatabaseManager


async def on_startup(database_obj: DatabaseManager) -> None:
    database_obj.create_tables()
    logging.info("Таблицы созданы")


async def main() -> None:
    
    # Регистрируем роутеры
    routers = [start_router, admin_router, user_router]
    for router in routers:
        dp.include_router(router)
    
    # можно и без await, но если потом добавить параллельные задачи, то можем забыть добавить
    await on_startup(db)

    # запуск работы бота
    logging.info("Запускем бота...")
    await dp.start_polling(bot)


if __name__ == '__main__':
    import asyncio

    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())