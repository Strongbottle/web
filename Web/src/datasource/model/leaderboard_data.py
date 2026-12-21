from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import Float, String
from datasource.database import Base

class LeaderboardData(Base):
    __tablename__ = "leaderboard"

    user_uuid: Mapped[str] = mapped_column(String(36), primary_key=True)
    win_ratio: Mapped[float] = mapped_column(default=0.0)