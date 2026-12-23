import json
import logging
from llm_client import ask_llm

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger(__name__)

system_prompt = """Return only valid JSON with the keys "category" and "urgent".
"category" must be one of: order, refund, other.
"urgent" must be true or false.


Message: Where is my package? I need it tomorrow!
Answer: {"category": "order", "urgent": true}

Message: Do you sell gift cards?
Answer: {"category": "other", "urgent": false}
"""

message = "My order is 2 weeks late and I need it tomorrow!"

raw = ask_llm(message, temperature=0, system_prompt=system_prompt)

try:
    data = json.loads(raw)
    print(data["category"])
    print(data["urgent"])
except json.JSONDecodeError as e:
    logger.error(f"Model did not return valid JSON: {e}")
    print("Bad output:", raw)