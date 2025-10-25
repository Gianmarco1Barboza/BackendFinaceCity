import asyncio
from sqlalchemy.ext.asyncio import create_async_engine
from sqlalchemy import text
from app.core.config import settings

async def main():
    try:
        engine = create_async_engine(settings.database_url, future=True)
        async with engine.connect() as conn:
            val = await conn.scalar(text("SELECT 1"))
            print("DB ok:", val)
    except Exception as e:
        print("DB error:", repr(e))

asyncio.run(main())
