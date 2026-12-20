from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from sqlalchemy.orm import sessionmaker

from app.config import settings


HISTORY_DATABASE_URL = URL.create(
    drivername="mysql+pymysql",
    username=settings.HISTORY_DB_USER,
    password=settings.HISTORY_DB_PASSWORD,
    host=settings.HISTORY_DB_HOST,
    port=settings.HISTORY_DB_PORT,
    database=settings.DB_NAME
)


history_engine = create_engine(
    HISTORY_DATABASE_URL,
    pool_pre_ping=True,
    echo=True
)


HistorySessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=history_engine
)