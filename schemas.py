import datetime
from typing import Literal

from pydantic import BaseModel, Field


# client-in gonderdiyi data (id yoxdur)
class RecordCreate(BaseModel):
    title: str = Field(min_length=3, max_length=100)
    amount: float = Field(gt=0)
    type: Literal["income", "expense"]
    date: datetime.date
    category: str = Field(min_length=1)


# serverin qaytardigi data (id de var)
class RecordResponse(RecordCreate):
    id: int
