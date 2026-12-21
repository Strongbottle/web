from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import JSON, String, DateTime
from datasource.database import Base
from datetime import datetime

class GameData(Base):
    __tablename__ = "games"

    uuid: Mapped[str] = mapped_column(String(36), primary_key=True)
    field: Mapped[list] = mapped_column(JSON)
    status: Mapped[str] = mapped_column(default="waiting")
    player_x: Mapped[str | None] = mapped_column(nullable=True)
    player_o: Mapped[str | None] = mapped_column(nullable=True)
    date_time: Mapped[datetime] = mapped_column(DateTime, default=datetime.now)
