from data import config


class DatabaseConfig:
    """Конфигурация базы данных PostgreSQL"""
    
    def __init__(self) -> None:
        self.host: str = config.DB_HOST
        self.port: int = config.DB_PORT
        self.user: str = config.DB_USER
        self.password: str = config.DB_PASSWORD
        self.database: str = config.DB_NAME
    
    @property
    def dsn(self) -> str:
        """Возвращает DSN строку для подключения к PostgreSQL"""
        return f"postgresql://{self.user}:{self.password}@{self.host}:{self.port}/{self.database}"


# Создаем глобальный экземпляр конфигурации
db_config = DatabaseConfig()
