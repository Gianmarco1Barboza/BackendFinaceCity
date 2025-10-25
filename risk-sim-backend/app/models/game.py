import uuid
from datetime import datetime
from enum import Enum as PyEnum
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import DateTime, Enum, Numeric, JSON
from app.db.base_class import Base

class SessionStatus(str, PyEnum):
    active = "active"
    paused = "paused"
    ended = "ended"

class GameSession(Base):
    __tablename__ = "game_sessions"
    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    user_id: Mapped[uuid.UUID]
    status: Mapped[SessionStatus] = mapped_column(Enum(SessionStatus), default=SessionStatus.active)
    start_time: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    last_tick_time: Mapped[datetime | None]
    cash_balance: Mapped[float] = mapped_column(Numeric(14,2), default=0)
    global_savings_fund_balance: Mapped[float] = mapped_column(Numeric(14,2), default=0)
    risk_profile: Mapped[str] = mapped_column(default="balanced")
    region_weights: Mapped[dict | None] = mapped_column(JSON)
    settings: Mapped[dict | None] = mapped_column(JSON)
