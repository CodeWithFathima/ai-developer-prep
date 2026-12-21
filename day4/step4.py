import logging
from llm_client import ask_llm

logging.basicConfig(level=logging.WARNING)

q = "My order has not arrived yet. What should I do?"

print("--- polite support agent ---")
print(ask_llm(q, system_prompt="You are a polite customer support agent."))

print("--- one short line ---")
print(ask_llm(q, system_prompt="You answer in one short line only."))