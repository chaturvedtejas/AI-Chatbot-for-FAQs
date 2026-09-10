import sys

# Simple FAQ database (question: answer)
FAQS = {
    "what is your name?": "I am an AI FAQ Chatbot.",
    "how are you?": "I'm just code, but I'm here to help!",
    "what can you do?": "I can answer frequently asked questions.",
    "who created you?": "I was created as a project demo.",
    "exit": "Goodbye!"
}

def rule_based_chatbot(user_input):
    # Normalize input
    question = user_input.strip().lower()
    # Exact match
    if question in FAQS:
        return FAQS[question]
    # Fallback: try to find a similar question
    for q in FAQS:
        if question in q or q in question:
            return FAQS[q]
    return "Sorry, I don't know the answer to that."

def main():
    print("Welcome to the AI FAQ Chatbot! Type 'exit' to quit.")
    while True:
        user_input = input("You: ")
        response = rule_based_chatbot(user_input)
        print("Bot:", response)
        if user_input.strip().lower() == "exit":
            break

if __name__ == "__main__":
    main() 