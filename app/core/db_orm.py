from sqlalchemy.ext.asyncio import create_async_engine,AsyncSession
from sqlalchemy.orm import sessionmaker
DATABASE_URL="postgres+asyncpg://postgres:1234@localhost:5432/somasekhar"
engine=create_async_engine(DATABASE_URL,echo=True)
AsyncSessionLocal=sessionmaker(
    engine,class_=AsyncSession,expire_on_commit=False
)