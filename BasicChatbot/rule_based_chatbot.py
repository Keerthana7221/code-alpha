"""Rule-Based Chatbot
A simple Python chatbot that responds to greetings, status queries,
farewells, and unknown questions using dictionaries and functions.
"""

import re


def normalize_input(user_input):
    """Normalize user input by converting to lowercase and removing punctuation."""
    if not isinstance(user_input, str):
        raise TypeError("User input must be a string.")

    cleaned = user_input.strip().lower()
    cleaned = re.sub(r"[^\w\s]", "", cleaned)
    return cleaned


def load_responses():
    """Return predefined patterns and responses for the chatbot."""
    return {
        "greeting": {
            "patterns": ["hello", "hi", "hey", "good morning", "good afternoon", "good evening"],
            "response": "Hello! I'm a rule-based chatbot. How can I help you today?"
        },
        "status": {
            "patterns": ["how are you", "how are you doing", "how is it going", "how's it going", "what's up"],
            "response": "I am doing great, thank you! I'm here to answer your questions."
        },
        "farewell": {
            "patterns": ["bye", "goodbye", "see you", "exit", "quit", "stop"],
            "response": "Goodbye! Have a safe and wonderful day."
        },
        "thanks": {
            "patterns": ["thank you", "thanks", "thx", "thankyou"],
            "response": "You're welcome! If you have more questions, feel free to ask."
        }
    }


def find_intent(normalized_text, response_map):
    """Determine the user intent based on keywords in the normalized input."""
    for intent, details in response_map.items():
        for phrase in details["patterns"]:
            if phrase in normalized_text:
                return intent
    return None


def generate_response(user_input, response_map):
    """Generate a chatbot response based on the detected intent or fallback."""
    normalized_text = normalize_input(user_input)
    intent = find_intent(normalized_text, response_map)

    if intent == "farewell":
        return response_map[intent]["response"], True

    if "name" in normalized_text:
        return "I am RuleBot, your simple rule-based chatting assistant.", False

    if "help" in normalized_text:
        return (
            "I can respond to greetings like hi, questions like how are you, "
            "and farewells like bye. Try asking me something!",
            False
        )

    if "your purpose" in normalized_text or "what can you do" in normalized_text:
        return (
            "I am built to demonstrate a rule-based chatbot using Python dictionaries "
            "and functions. I can reply to common conversational phrases.",
            False
        )

    if intent is not None:
        return response_map[intent]["response"], False

    return (
        "I'm sorry, I don't understand that yet. Could you ask the same thing in a different way?",
        False
    )


def chatbot_loop():
    """Run the chatbot conversation loop until the user decides to exit."""
    response_map = load_responses()
    print("Welcome to Rule-Based Chatbot!")
    print("Type your message, or type 'bye', 'exit', or 'quit' to end the chat.")

    while True:
        try:
            user_input = input("You: ")
        except (EOFError, KeyboardInterrupt):
            print("\nChat ended by user. Goodbye!")
            break

        if not user_input.strip():
            print("Bot: Please enter a message. I am listening.")
            continue

        try:
            bot_reply, should_exit = generate_response(user_input, response_map)
            print(f"Bot: {bot_reply}")

            if should_exit:
                break

        except Exception as error:
            print(f"Bot: Oops! An error occurred: {error}")
            print("Bot: Please try again with a normal sentence.")


if __name__ == "__main__":
    chatbot_loop()
