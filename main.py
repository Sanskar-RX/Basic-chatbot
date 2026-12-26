"""
TASK 4: Basic Chatbot
A simple rule-based chatbot using predefined replies.

Concepts used: if-elif-else, functions, loops, input/output.
No external packages are required.
"""


def get_reply(user_message):
    """Return a predefined response based on the user's message."""
    message = user_message.lower().strip()

    if message in ("hello", "hi", "hey"):
        return "Hi! Nice to meet you."

    elif message in ("how are you", "how are you?"):
        return "I'm fine, thanks! How can I help you?"

    elif message in ("what is your name", "what is your name?"):
        return "I'm PyBot, a simple Python chatbot."

    elif message in ("what can you do", "help"):
        return "I can reply to greetings, answer how I am, and say goodbye."

    elif message in ("bye", "goodbye", "exit", "quit"):
        return "Goodbye! Have a great day."

    else:
        return "Sorry, I don't understand that. Try saying hello, how are you, or bye."


def main():
    print("=" * 45)
    print("             PYBOT - BASIC CHATBOT")
    print("=" * 45)
    print("Chat with me! Type 'bye' to end the conversation.\n")

    while True:
        user_message = input("You: ").strip()

        if not user_message:
            print("PyBot: Please type something.\n")
            continue

        reply = get_reply(user_message)
        print(f"PyBot: {reply}\n")

        # Stop the loop when the user says goodbye.
        if user_message.lower().strip() in ("bye", "goodbye", "exit", "quit"):
            break


if __name__ == "__main__":
    main()
