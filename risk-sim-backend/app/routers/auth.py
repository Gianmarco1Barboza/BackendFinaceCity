from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_session
from app.schemas.auth import UserCreate, UserOut, Token
from app.services.auth_service import register_user, authenticate
from app.core.security import decode_token
from app.repositories.user_repo import get_by_id
import uuid

router = APIRouter(prefix="/auth", tags=["auth"])
bearer = HTTPBearer(auto_error=False)

@router.post("/register", response_model=UserOut, status_code=201)
async def register(payload: UserCreate, db: AsyncSession = Depends(get_session)):
    try:
        user = await register_user(db, email=payload.email, username=payload.username, password=payload.password)
        return {"id": str(user.id), "email": user.email, "username": user.username}
    except ValueError:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="email_or_username_taken")

@router.post("/login", response_model=Token)
async def login(login: str, password: str, db: AsyncSession = Depends(get_session)):
    token = await authenticate(db, login=login, password=password)
    if not token:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="invalid_credentials")
    return {"access_token": token, "token_type": "bearer"}

async def get_current_user(
    creds: HTTPAuthorizationCredentials = Depends(bearer),
    db: AsyncSession = Depends(get_session),
):
    if not creds or creds.scheme.lower() != "bearer":
        raise HTTPException(status_code=401, detail="not_authenticated")
    try:
        payload = decode_token(creds.credentials)
        user_id = uuid.UUID(payload["sub"])
    except Exception:
        raise HTTPException(status_code=401, detail="invalid_token")
    user = await get_by_id(db, user_id)
    if not user:
        raise HTTPException(status_code=401, detail="user_not_found")
    return user

@router.get("/whoami", response_model=UserOut)
async def whoami(user = Depends(get_current_user)):
    return {"id": str(user.id), "email": user.email, "username": user.username}
