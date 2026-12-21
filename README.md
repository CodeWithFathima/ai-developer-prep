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