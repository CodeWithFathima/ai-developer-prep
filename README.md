# AI Developer Prep

Daily practice towards an AI Developer role (Python, LLM APIs, RAG).

## Day 1: DocumentLoader
A Python class that reads .txt and .pdf files from a folder and returns their text.

How to run:
1. pip install pypdf
2. Put your .txt and .pdf files in day1/data/
3. cd day1 and run: python main.py


## Day 2: Error handling, logging and API keys
- Added error handling to DocumentLoader: a clear error if the folder is missing, and a bad file is skipped instead of crashing the program.
- Added logging (INFO and ERROR messages with time) instead of print statements.
- Set up a virtual environment and a .env file to keep API keys out of the code (.env is in .gitignore).


## Day 3: HTTP and REST with the requests library
- Learned how programs talk to servers: GET reads data, POST sends data, and status codes show the result (200 = OK, 201 = created, 404 = not found).
- Wrote `fetch_json(url)` in `day3/api_client.py`. It uses a timeout, checks for errors, logs success or failure, and returns the JSON or `None`.
- Used it to read my GitHub profile (login, public repos, followers) and tested a bad URL, which logs an error without crashing.


## Day 4: Calling the Groq LLM API
- Called the Groq API from Python using the `groq` library, with the API key loaded from a `.env` file.
- Wrote `ask_llm(question, temperature, system_prompt)` in `day4/llm_client.py`. It sends a question to the model, logs the result, and returns the answer text or `None` if the call fails.
- Compared temperature 0 (same answer every time) with temperature 1 (different answers), and used a system prompt to change how the model answers.


## Day 5: Prompt engineering with system prompts
- Wrote 5 system prompts for a bookshop support bot (vague, role only, role + rules, role + rules + tone, full with a strict format) and ran them on the same question with `temperature=0`, so the differences came from the prompt and not from randomness.
- The vague and role-only prompts invented details like phone numbers and emails (hallucination). Adding rules such as "never invent contact details" and "if you don't know, say so" stopped this, and adding a format made the answers short and ended with one question.
- In a trap test ("What is the capital of France?"), the bot refused politely and asked how it could help with the order. A good system prompt has four parts: role, rules, tone and output format.


## Day 6: Few-shot prompting, JSON output and Pydantic validation
- **Few-shot prompting:** I put examples in the system prompt so the model copies the pattern. For an easy task the answer was the same without examples, but examples help more when the output format must be exact.
- **JSON output:** I made the model return only JSON and read it with `json.loads` (text to Python dictionary). If the model adds extra words, `json.loads` fails, so I catch the error with `try/except`, log it, and keep the program running.
- **Pydantic validation:** I created a `Ticket` model in `models.py` with `category` (only "order", "refund" or "other", using `Literal`) and `urgent` (true or false). Missing fields, wrong types and unknown labels like "shipping" are rejected with clear errors.
- **Retries:** `classify_message` in `classifier.py` calls the model, parses the JSON and validates it. If that fails, it tries again, up to 3 times, and returns `None` if all attempts fail.


## Day 8: FastAPI basics
- Built my first web API with FastAPI and ran it with uvicorn. Routes: `/` (hello message), `/hello/{name}` (a value from the URL) and `/ask` (POST).
- The `/ask` endpoint takes a question, calls my `ask_llm` function with a system prompt (max 3 sentences, simple English) and returns the answer. Pydantic models describe the request (`AskRequest`, question must be 3 to 500 characters) and the response (`AskResponse`).
- Errors are handled: a missing or too short question gives `422` (FastAPI checks it before my code runs), and if the model call fails the API returns `503` with a clear message instead of crashing. I tested everything on the automatic `/docs` page.