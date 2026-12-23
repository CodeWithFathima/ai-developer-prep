import logging
from llm_client import ask_llm
from prompts import VAGUE, ROLE_ONLY, ROLE_RULES, ROLE_RULES_TONE, FULL

logging.basicConfig(level=logging.WARNING)

question = "My order has not arrived yet. What should I do?"

prompts = {
    "vague": VAGUE,
    "role only": ROLE_ONLY,
    "role + rules": ROLE_RULES,
    "role + rules + tone": ROLE_RULES_TONE,
    "full": FULL,
}

for name, system_prompt in prompts.items():
    print(f"--- {name} ---")
    print(ask_llm(question, temperature=0, system_prompt=system_prompt))
    print()

print("=== trap test ===")
print(ask_llm("What is the capital of France?", temperature=0, system_prompt=FULL)) 