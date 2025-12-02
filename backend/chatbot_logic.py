def get_bot_response(message):
    message = message.lower()
    if "hello" in message or "hi" in message:
        return "Hello! How can I assist you today?"
    elif "problem" in message or "issue" in message:
        return "I'm here to help. Could you please describe your issue?"
    elif "bye" in message:
        return "Goodbye! Feel free to reach out if you need help again."
    else:
        return "Sorry, I didn't understand that. Can you rephrase?"
