import os, sys, asyncio
from sqlalchemy.ext.asyncio import create_async_engine
from sqlalchemy import text

# añade la raiz del repo al sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app.core.config import settings

async def main():
    engine = create_async_engine(settings.database_url, future=True)
    async with engine.connect() as conn:
        rows = (await conn.execute(text(
            "SELECT table_name FROM information_schema.tables WHERE table_schema='public' ORDER BY table_name"
        ))).scalars().all()
        print("tablas:", rows)

asyncio.run(main())
