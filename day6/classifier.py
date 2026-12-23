import json
import logging
from pydantic import ValidationError
from llm_client import ask_llm
from models import Ticket

logger = logging.getLogger(__name__)

SYSTEM_PROMPT = """Return only valid JSON with the keys "category" and "urgent".
"category" must be one of: order, refund, other.
"urgent" must be true or false.
No other text. No markdown.


Message: Where is my package? I need it tomorrow!
Answer: {"category": "order", "urgent": true}

Message: Do you sell gift cards?
Answer: {"category": "other", "urgent": false}
"""   


def classify_message(message):
    for attempt in range(1, 4):
        raw = ask_llm(message, temperature=0, system_prompt=SYSTEM_PROMPT)
        if raw is None:
            logger.warning(f"Attempt {attempt}: no answer from the model")
            continue
        try:
            data = json.loads(raw)
            ticket = Ticket(**data)
            return ticket   # return the valid ticket
        except (json.JSONDecodeError, ValidationError) as e:
            logger.warning(f"Attempt {attempt} failed: {e}")
    logger.error("All 3 attempts failed")
    return None   # what do we return after 3 failures?