from typing import Literal
from pydantic import BaseModel


class Ticket(BaseModel):
    category: Literal["order", "refund", "other"]
    urgent: bool