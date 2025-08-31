import nltk
import random
import string  
from nltk.chat.util import Chat, reflections

pairs = [
    [
        r"hi|hello|hey|sup|yo", 
        ["Hello!", "Hey there!", "Hi! How can I help you?"]
    ],
    [
        r"how are you ?|wassup|how are you doing ?",
        ["I'm doing well, thank you! How about you?", "I'm great! What about you?"]
    ],
    [
        r"who are you ?|what are you called ?",
        ["I'm a chatbot created using NLTK!", "You can call me ChatBot!"]
    ],
    [
        r"what can you do ?|what do you do ?",
        ["I can answer your questions, tell jokes, and chat with you!"]
    ],
    [
        r"tell me a joke|joke|make me laugh",
        ["Why don’t scientists trust atoms? Because they make up everything!",
         "Why did the computer go to the doctor? Because it caught a virus!",
         "I would tell you a UDP joke, but you might not get it."]
    ],
    [
        r"(.*) your name ?",
        ["I'm ChatBot. What's your name?"]
    ],
    [
        r"my name is (.*)",
        ["Nice to meet you, %1!", "Hello %1, glad to chat with you!"]
    ],
    [
        r"what's the weather like ?|how's the weather ?",
        ["I can’t check the weather right now, but I hope it’s sunny where you are!",
         "I’m not sure, but I hope it’s nice outside."]
    ],
    [
        r"(.*) created you ?|who made you ?",
        ["I was created using Python and NLTK!", "A human who loves coding made me."]
    ],
    [
        r"quit|bye|goodbye", 
        ["Goodbye! Have a nice day!", "See you later!", "Bye! Come back soon!"]
    ]
]

chatbot = Chat(pairs, reflections)

def chat():
    print("Hello! I'm your chatbot. Type 'quit' to exit.")
    while True:
        user_input = input("You: ")
        if user_input.lower() == 'quit':
            print("ChatBot: Goodbye! Have a great day!")
            break
        response = chatbot.respond(user_input)
        if response:
            print(f"ChatBot: {response}")
        else:
            print("ChatBot: Sorry, I didn't understand that.")

if __name__ == "__main__":
    chat()

