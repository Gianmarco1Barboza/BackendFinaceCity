from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.user import User

async def get_by_email(db: AsyncSession, email: str) -> User | None:
    res = await db.execute(select(User).where(User.email == email))
    return res.scalar_one_or_none()

async def get_by_username(db: AsyncSession, username: str) -> User | None:
    res = await db.execute(select(User).where(User.username == username))
    return res.scalar_one_or_none()

async def create(db: AsyncSession, *, email: str, username: str, password_hash: str) -> User:
    obj = User(email=email, username=username, password_hash=password_hash)
    db.add(obj)
    await db.commit()
    await db.refresh(obj)
    return obj
