import os
import logging
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
logger = logging.getLogger(__name__)

client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def ask_llm(question, temperature=0.3, system_prompt=None):
    messages = []
    if system_prompt:
        messages.append({"role": "system", "content": system_prompt})
    messages.append({"role": "user", "content": question})

    try:
        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=messages,
            temperature=temperature,
        )
        answer = response.choices[0].message.content
        logger.info("Got an answer from the LLM")
        return answer
    except Exception as e:
        logger.error(f"LLM call failed: {e}")
        return None


    