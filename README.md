# Rule-Based Chatbot (`SimpleBot`)

A simple Python command-line chatbot demonstrating regex pattern matching and conditional response logic.

## Features

- **Rule-based intent matching** using regular expressions (`re`)
- **Built-in utilities:** current time, current date, random jokes, and motivational quotes
- **Basic arithmetic evaluation** (e.g., `2+2`, `10 * 5`)
- **Interactive CLI loop** with clean fallback responses and `help` / `bye` commands

## Usage

Run the chatbot in your terminal (uses only Python's standard library):

```bash
git clone https://github.com/abhanshgg/Rule-Base_Chat-BOT.git
cd Rule-Base_Chat-BOT
python chat_bot.py
```

Example prompts to try:
- `hello`
- `help`
- `time` / `date`
- `2 + 2`
- `joke` / `quote`
- `bye`

## Running Tests

```bash
pip install pytest
pytest -v
```
