from sqlalchemy.ext.asyncio import AsyncSession
from app.repositories import user_repo
from app.core.security import hash_password, verify_password, create_access_token
from app.models.user import User

async def register_user(db: AsyncSession, *, email: str, username: str, password: str) -> User:
    if await user_repo.get_by_email(db, email) or await user_repo.get_by_username(db, username):
        raise ValueError("email_or_username_taken")
    h = hash_password(password)
    return await user_repo.create(db, email=email, username=username, password_hash=h)

async def authenticate(db: AsyncSession, *, login: str, password: str) -> str | None:
    user = await user_repo.get_by_email(db, login) or await user_repo.get_by_username(db, login)
    if not user or not verify_password(password, user.password_hash):
        return None
    return create_access_token(str(user.id))
