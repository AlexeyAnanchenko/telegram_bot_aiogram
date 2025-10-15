import os

from dotenv import load_dotenv

load_dotenv()

# токен бота
BOT_TOKEN: str = os.getenv("BOT_TOKEN", "")

# настройки базы данных
DB_HOST: str = os.getenv("DB_HOST", "localhost")
DB_PORT: int = int(os.getenv("DB_PORT", "5432"))
DB_USER: str = os.getenv("DB_USER", "postgres")
DB_PASSWORD: str = os.getenv("DB_PASSWORD", "")
DB_NAME: str = os.getenv("DB_NAME", "test_db")

# id админов
ADMINS: list[int] = []
