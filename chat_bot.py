"""
Simple English Rule-based Chatbot
"""

import re
import random
from datetime import datetime


class SimpleBot:
    def __init__(self):
        self.rules = [
            
            (r'\b(hi|hello|hey)\b', [
                "Hello! How can I help you?",
                "Hi there! What's up?",
                "Hey! Nice to see you!"
            ]),

            
            (r'\b(bye|goodbye|see you)\b', [
                "Goodbye! Have a great day!",
                "See you later!",
                "Bye! Take care!"
            ]),

            
            (r'\b(how are you|how you doing)\b', [
                "I'm doing great! Thanks for asking. How about you?",
                "All good! Ready to help!",
                "I'm fine, thank you!"
            ]),

            
            (r'\b(your name|who are you)\b', [
                "I'm SimpleBot, a rule-based chatbot!",
                "You can call me SimpleBot."
            ]),

            
            (r'\b(help|what can you do)\b', [
                "I can: tell time/date, do simple math, tell jokes, give quotes, and chat!",
                "Try: 'time', 'date', 'joke', 'quote', or math like '2+2'"
            ]),

           
            (r'\b(time|what time)\b', [
                f"Current time: {datetime.now().strftime('%I:%M %p')}"
            ]),

            
            (r'\b(date|today|what day)\b', [
                f"Today is {datetime.now().strftime('%A, %B %d, %Y')}"
            ]),

           
            (r'\b(joke|funny|make me laugh)\b', [
                "Why don't scientists trust atoms? Because they make up everything! 😄",
                "I told my wife she was drawing her eyebrows too high. She looked surprised! 😆",
                "Why did the scarecrow win an award? He was outstanding in his field! 🌾"
            ]),

           
            (r'\b(quote|motivation|inspire)\b', [
                "\"The only way to do great work is to love what you do.\" - Steve Jobs",
                "\"Believe you can and you're halfway there.\" - Theodore Roosevelt",
                "\"Your time is limited, don't waste it living someone else's life.\" - Steve Jobs"
            ]),

            
            (r'\b(thank|thanks)\b', [
                "You're welcome! 😊",
                "Happy to help!",
                "Anytime!"
            ]),

            
            (r'.*', [
                "I didn't understand that. Try 'help' for options.",
                "Sorry, I don't know that one. Ask me something else!",
                "Not sure what you mean. Type 'help' to see what I can do."
            ])
        ]

    def get_response(self, user_input):
        user_input = user_input.strip().lower()

        
        if re.match(r'^[\d\s\+\-\*\/\(\)\.]+$', user_input):
            try:
                result = eval(user_input)
                return f"Answer: {result}"
            except:
                pass

        
        for pattern, responses in self.rules:
            if re.search(pattern, user_input, re.IGNORECASE):
                return random.choice(responses)

        return "I didn't understand. Type 'help' for options."

    def chat(self):
        print("=" * 40)
        print("SimpleBot - Rule-based Chatbot")
        print("Type 'bye' to exit")
        print("=" * 40 + "\n")

        print("Bot: Hello! How can I help you?\n")

        while True:
            user_input = input("You: ").strip()

            if not user_input:
                continue

            if user_input.lower() in ['bye', 'exit', 'quit']:
                print("\nBot: Goodbye! Have a great day! 👋")
                break

            response = self.get_response(user_input)
            print(f"Bot: {response}\n")


if __name__ == "__main__":
    SimpleBot().chat()