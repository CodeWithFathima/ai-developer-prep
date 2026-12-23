from llm_client import ask_llm

system_prompt = """Return only valid JSON with the keys "category" and "urgent".
"category" must be one of: order, refund, other.
"urgent" must be true or false.
No other text. No markdown.

Message: Where is my package? I need it tomorrow!
Answer: {"category": "order", "urgent": true}

Message: Do you sell gift cards?
Answer: {"category": "other", "urgent": false}
"""

message = "do you sell bookmarks"
print(ask_llm(message, temperature=0, system_prompt=system_prompt))