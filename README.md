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