import random


responses = {
    ("hi", "hello", "hey"): "Hey there! How's it going?",
    ("how are you", "how r u"): "I'm running smoothly, thanks for asking! You?",
    ("your name", "who are you"): "I'm a simple rule-based chatbot, built with pure logic — no AI magic here!",
    ("help", "assist"): "Sure, what do you need help with?",
    ("thanks", "thank you"): "You're always welcome!",
    ("what can you do",): "I can chat with you using predefined rules — greetings, small talk, and more.",
    ("bye", "goodbye"): "Talk to you soon!",
}

fallback_responses = [
    "Hmm, I didn't quite catch that. Could you rephrase?",
    "I'm not sure I understand — try asking differently.",
    "That's outside my rule set for now!"
]

exit_commands = ("exit", "quit", "bye", "goodbye")

def clean_input(text):
    return text.lower().strip().strip("?!.,")

def get_response(user_input):
    for keywords, reply in responses.items():
        if user_input in keywords:
            return reply

        if any(keyword in user_input for keyword in keywords):
            return reply
    return random.choice(fallback_responses)

def main():
    print("Chatbot online! Type 'exit' to quit.\n")
    message_count = 0

    while True:
        user_input = clean_input(input("You: "))

        if user_input in exit_commands:
            print("Bot: Goodbye! Had a great time chatting")
            break

        reply = get_response(user_input)
        message_count += 1
        print(f"Bot: {reply}")

    print(f"\nSession ended. Total messages exchanged: {message_count}")


main()