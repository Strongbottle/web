from sqlalchemy.orm import Mapped, mapped_column
from datasource.database import Base

class UserData(Base):
    __tablename__ = "users"

    uuid: Mapped[str] = mapped_column(primary_key=True)
    login: Mapped[str] = mapped_column()
    password: Mapped[str] = mapped_column()