# check the Asyc
from typing import AsyncGenerator
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker
from workout_api.configs.settings import settings

# Cria o engine assíncrono
engine = create_async_engine(settings.DB_URL, echo=False)

# Cria a factory de sessões assíncronas
async_session = sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
    autocommit=False,
    autoflush=False,
)

# Dependência que fornece uma sessão por requisição
async def get_session() -> AsyncGenerator[AsyncSession, None]:
    async with async_session() as session:
        yield session