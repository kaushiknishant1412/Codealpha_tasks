import random

def chatbot_response(user_input):
    text = user_input.lower().strip()

    # Greetings
    if any(word in text for word in ("hello", "hi", "hey", "good morning", "good afternoon", "good evening")):
        return "Hello! How can I help you today?"

    # Small talk / wellbeing
    if "how are you" in text or "how r you" in text:
        return "I'm fine, thank you! How about you?"

    if any(phrase in text for phrase in ("i am fine", "i'm fine", "i am good", "i'm good", "i feel good")):
        return "Nice to hear that!"

    if "what's up" in text or "whats up" in text or "sup" in text:
        return "Not much — just chatting with you. What about you?"

    # Name / identity
    if "your name" in text or "who are you" in text:
        return "I am a simple rule-based chatbot."

    if "who made you" in text or "who created you" in text:
        return "I was created by a programmer to demonstrate a basic chatbot."

    # Age / time-related
    if "how old are you" in text or "your age" in text:
        return "I don't have an age. I'm code and always ready to chat!"

    # Help / capabilities
    if "help" in text or "what can you do" in text or "capabilities" in text:
        return "I can reply to greetings, answer simple questions, tell jokes, and say goodbye."

    # Thanks
    if any(word in text for word in ("thanks", "thank you", "thx")):
        return "You're welcome!"

    # Goodbye
    if any(word in text for word in ("bye", "goodbye", "see you", "see ya")):
        return "Goodbye! Have a great day!"

    # Jokes (random)
    if "joke" in text or "tell me a joke" in text:
        jokes = [
            "Why did the computer show up at work late? It had a hard drive.",
            "Why do programmers prefer dark mode? Because light attracts bugs.",
            "Why was the math book sad? Because it had too many problems."
        ]
        return random.choice(jokes)

    # Favorite / fun questions
    if "favorite" in text and "color" in text:
        return "I like simple colors. Blue would be nice."

    if "song" in text or "music" in text:
        return "I don't listen to music, but I can suggest listening to something you like."

    # Fallback / unknown
    return "Sorry, I didn't understand that. Can you try saying it differently?"

def main():
    print("Chatbot: Hello! (type 'bye' to exit)")
    while True:
        try:
            user = input("You: ")
        except (EOFError, KeyboardInterrupt):
            print("\nChatbot: Goodbye!")
            break

        reply = chatbot_response(user)
        print("Chatbot:", reply)

        if any(w in user.lower() for w in ("bye", "goodbye", "see you", "see ya")):
            break

if __name__ == "__main__":
    main()
