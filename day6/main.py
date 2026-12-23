import logging
from classifier import classify_message

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")

messages = [
    "My order is 2 weeks late and I need it tomorrow!",
    "I want my money back for this damaged book.",
    "Do you sell gift cards?",
]

for m in messages:
    result = classify_message(m)
    print(m, "->", result)