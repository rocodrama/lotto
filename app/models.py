from datetime import datetime

from sqlalchemy import DateTime, Integer, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column

from app.db import Base


class Purchase(Base):
    __tablename__ = "purchases"
    __table_args__ = (UniqueConstraint("round_number", name="uq_purchase_round_number"),)

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    round_number: Mapped[int] = mapped_column(Integer, nullable=False, index=True)
    numbers_json: Mapped[str] = mapped_column(String, nullable=False)
    status: Mapped[str] = mapped_column(String, nullable=False, default="pending")
    purchased_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)


class UserSetting(Base):
    __tablename__ = "user_settings"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    lotto_user_id: Mapped[str] = mapped_column(String, default="")
    encrypted_password: Mapped[str] = mapped_column(String, default="")
    fixed_numbers_json: Mapped[str] = mapped_column(String, default="[]")
