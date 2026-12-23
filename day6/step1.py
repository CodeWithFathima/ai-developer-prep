from llm_client import ask_llm

system_prompt = """Classify the customer message as one word: order, refund, or other.

Message: Where is my package?
Answer: order

Message: I want my money back.
Answer: refund

Message: Do you sell gift cards?
Answer: other
"""

print(ask_llm("My parcel is late.", temperature=0, system_prompt=system_prompt))