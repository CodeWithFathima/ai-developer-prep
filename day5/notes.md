# Day 5 Notes: System prompt experiments

- Best prompt: The full prompt (prompt 5) was best for a chat bot, because the answer was short, had no made-up details, and ended with one question. Prompt 4 is better when the customer needs more steps, because it includes more of the required information, but it is longer.
- Rules changed: Prompt 2 (role only) gave every detail, including contact information that was invented. Prompt 3 added rules, so the bot stopped inventing contacts and sent the customer to the website instead.
- Format changed: Prompt 4 was longer than prompt 5. Prompt 5 followed the format rules and ended with a question.
- Made-up facts: The vague prompt and the role-only prompt invented details. The prompts with rules controlled this best. The model still guessed that a website exists, so real details should come from documents (RAG).
- Trap test: When I asked "What is the capital of France?", the bot refused politely and asked "How can I assist you with your order?"
- Lesson: A vague prompt gives long answers with made-up details. Clear rules and a format make answers short and safer.