import logging
from llm_client import ask_llm

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")

print(ask_llm("What is an API? Answer in one sentence."))
print(ask_llm("What is a virtual environment in Python? Answer in one sentence."))