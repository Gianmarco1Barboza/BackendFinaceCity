from app.db.base_class import Base
# Importa modelos para que Alembic y metadata conozcan las tablas
from app.models.user import User  # noqa
from app.models.game import GameSession  # noqa
