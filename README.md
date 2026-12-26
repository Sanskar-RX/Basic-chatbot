# Task 4: Basic Chatbot

A simple rule-based chatbot built with Python. It reads messages from the user
and responds with predefined replies.

## Features
- Responds to greetings such as `hello`, `hi`, and `hey`.
- Replies to `how are you`.
- Can tell the user its name and basic capabilities.
- Ends the conversation when the user types `bye`, `goodbye`, `exit`, or `quit`.
- Gives a fallback reply when it does not recognize a message.

## Requirements
- Python 3.8 or newer
- No external libraries required

## How to run
1. Download or clone this repository.
2. Open a terminal in the project folder.
3. Run:

   ```bash
   python main.py
   ```

4. Type a message and press Enter.
5. Type `bye` to end the chat.

## Example conversation

```text
You: hello
PyBot: Hi! Nice to meet you.

You: how are you?
PyBot: I'm fine, thanks! How can I help you?

You: bye
PyBot: Goodbye! Have a great day.
```

## Concepts used
- `if`, `elif`, and `else`
- Functions
- `while` loop
- `input()` and `print()`
- String methods: `lower()` and `strip()`

## How it works
The `get_reply()` function compares the user's message with known phrases and
returns the matching predefined response. The `main()` function keeps the
conversation running until the user says goodbye.

## Note
This is a rule-based chatbot, not an AI chatbot. It does not learn or generate
new responses; it uses predefined rules.
