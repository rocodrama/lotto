from datetime import datetime

from pydantic import BaseModel, Field


class LottoGame(BaseModel):
    numbers: list[int] = Field(min_length=6, max_length=6)


class PurchaseRead(BaseModel):
    round_number: int
    games: list[LottoGame]
    status: str
    purchased_at: datetime


class SettingsUpdate(BaseModel):
    lotto_user_id: str = ""
    lotto_password: str = ""
    fixed_numbers: list[int] = Field(default_factory=list)
