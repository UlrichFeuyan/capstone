from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker, declarative_base
from app.config import settings

# Création du moteur asynchrone
engine = create_async_engine(
    settings.DATABASE_URL,
    future=True,
    echo=True,
    pool_size=20,
    max_overflow=10
)

# Session factory asynchrone
AsyncSessionLocal = sessionmaker(
    engine, 
    expire_on_commit=False,
    class_=AsyncSession
)

Base = declarative_base()

# Fonction pour obtenir une session DB (AJOUT IMPORTANT)
async def get_db():
    async with AsyncSessionLocal() as session:
        yield session