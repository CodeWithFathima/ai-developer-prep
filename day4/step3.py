import logging
from llm_client import ask_llm

logging.basicConfig(level=logging.WARNING)

question = "Write a one-line slogan for a bookshop."

print("--- temperature 0 ---")
for i in range(3):
    print(ask_llm(question, temperature=0))

print("--- temperature 1 ---")
for i in range(3):
    print(ask_llm(question, temperature=1))