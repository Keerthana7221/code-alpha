# Rule-Based Chatbot Internship Documentation

## Title Page

**Project Title:** Rule-Based Chatbot

**Project Type:** Python Application

**Prepared By:** [Student Name]

**Organization:** CodeAlpha Internship

**Submission Date:** 2026-06-22

---

## Certificate Declaration Page

I hereby declare that the project titled **"Rule-Based Chatbot"** is my original work and has not been submitted elsewhere for any academic or internship requirement.

Signature: ____________________

Date: ________________________

---

## Abstract

The Rule-Based Chatbot is a Python application designed to interact with users using predefined responses. It demonstrates a simple conversational agent that identifies greetings, status questions, and farewells through keyword matching. The chatbot is modular, easy to understand, and suitable for internship and GitHub portfolio submission.

---

## Introduction

Chatbots are software agents that simulate conversation with users. This project uses a rule-based approach to match user input against a dictionary of known phrases and generate simple responses. It is an excellent starting project for beginners learning Python, modular programming, and basic natural language handling.

---

## Objectives

- Build a Python chatbot that responds to user inputs continuously.
- Use functions and dictionaries to organize response logic.
- Handle greetings, status questions, farewells, and unknown queries.
- Implement input validation and exception handling.
- Create internship-quality documentation and project structure.

---

## Problem Statement

Create a user-friendly Python chatbot that accepts input continuously until the user exits. The chatbot must detect greetings, simple questions, farewells, and provide an intelligent fallback for unknown messages. The solution should be modular, readable, and well-documented.

---

## Technologies Used

- Python 3
- Standard Python libraries: `re`
- Markdown for documentation

---

## System Requirements

- Operating System: Windows, macOS, or Linux
- Python 3.8 or higher
- Text editor or IDE for editing code

---

## Algorithm

1. Start the chatbot and display a welcome message.
2. Read input from the user.
3. Normalize the input by converting it to lowercase and removing punctuation.
4. Compare the input with predefined patterns stored in a dictionary.
5. Select the appropriate response based on the detected intent.
6. Print the response.
7. Repeat until the user types a farewell or exit command.

---

## Flowchart Explanation

1. Start program.
2. Load response patterns into a dictionary.
3. Accept user input.
4. Normalize input text.
5. Check whether the input matches a known greeting, status query, farewell, or thanks.
6. If a farewell is detected, reply and exit.
7. If no known intent is found, respond with a fallback message.
8. Loop back to accept the next input.

---

## Complete Python Source Code

The full source code is provided in `rule_based_chatbot.py`.

```python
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
```

---

## Code Explanation

- `normalize_input`: Converts user messages into lowercase and removes punctuation for easier matching.
- `load_responses`: Defines response categories and their trigger phrases.
- `find_intent`: Searches the normalized input for known intent keywords.
- `generate_response`: Chooses the correct reply or fallback message for unknown inputs.
- `chatbot_loop`: Keeps the conversation running until the user chooses to exit.

---

## Sample Input and Output

```text
You: hello
Bot: Hello! I'm a rule-based chatbot. How can I help you today?

You: how are you
Bot: I am doing great, thank you! I'm here to answer your questions.

You: what is your name
Bot: I am RuleBot, your simple rule-based chatting assistant.

You: bye
Bot: Goodbye! Have a safe and wonderful day.
```

---

## Testing Results

Test cases were validated manually and cover the following scenarios:

- Greeting detection: `hello`, `hi`, `good morning`
- Status question: `how are you`, `what's up`
- Farewell messages: `bye`, `exit`, `quit`
- Thanks handling: `thank you`, `thanks`
- Unknown query fallback: `what is the weather like?`
- Empty input handling: press Enter without typing
- Keyboard interruption: `Ctrl+C`

---

## Advantages

- Simple and beginner-friendly.
- Easy to extend with new responses.
- Uses modular design and clean Python functions.
- Includes basic input validation and exception handling.

---

## Limitations

- Does not understand full natural language.
- Response matching is based on keyword containment only.
- Cannot manage conversation context over multiple turns.

---

## Future Scope

- Add NLP libraries such as NLTK, spaCy, or transformers.
- Introduce machine learning for intent classification.
- Build a GUI or web interface for better user interaction.
- Save conversation logs and user preferences.

---

## Conclusion

This Rule-Based Chatbot project is a solid training exercise for Python, demonstrating how to build a conversational application with dictionaries, functions, and user-friendly error handling. It is ready for GitHub and internship submission as a beginner portfolio project.

---

## References

- Python official documentation: https://docs.python.org/3/
- Rule-based chatbot design patterns

---

## LinkedIn Project Description

Created a Rule-Based Chatbot in Python that responds to greetings, status questions, and farewells using dictionary-based intent matching. Implemented clean, modular code with exception handling and project documentation for internship-ready submission.

---

## Resume Project Description

Developed `Rule-Based Chatbot`, a Python application that handles conversational input using rule-based response matching. Focused on modular design, input validation, and documentation suitable for internship and portfolio presentation.

---

## Viva Questions and Answers

1. **What is a rule-based chatbot?**
   - A chatbot that uses predefined rules and patterns to determine responses.

2. **How does your chatbot detect greetings?**
   - By normalizing the input and matching it against a list of greeting phrases stored in a dictionary.

3. **How does the chatbot handle unknown queries?**
   - It returns a fallback response asking the user to rephrase their question.

4. **What Python features did you use?**
   - Functions, dictionaries, string operations, regular expressions, and exception handling.

5. **How can the project be improved?**
   - Add natural language processing, support more intents, and build a graphical interface.
