from pydantic import ValidationError
from models import Ticket
from typing import Literal

category: Literal["order", "refund", "other"]

good = {"category": "order", "urgent": True}
ticket = Ticket(**good)
print(ticket)
print(ticket.category)

bad_examples = [
    {"category": "order"},                          # missing key
    {"category": "order", "urgent": "maybe"},       # wrong type
    {"urgent": True},                               # missing category
    {"category": "shipping", "urgent": True},       # label not allowed
]

for item in bad_examples:
    try:
        Ticket(**item)
    except ValidationError as e:
        print("Invalid:", item)
        print(e)
        print()