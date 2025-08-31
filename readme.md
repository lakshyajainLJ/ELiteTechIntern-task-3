# NLTK Chatbot

A simple **Python-based chatbot** using NLTK that can engage in basic conversations, tell jokes, and respond to user input using pattern matching.  

This project is a great introduction to **Natural Language Processing (NLP)** and building rule-based chatbots.

---

## Features

- Greet users and respond to common phrases
- Answer questions like "Who are you?" or "What can you do?"
- Tell jokes and small talk about weather or hobbies
- Ask for and remember the user's name
- Simple exit using `quit`, `bye`, or `goodbye`

---

## Requirements

- Python 3.x  
- NLTK library  

Install NLTK using pip:

```bash
pip install nltk
Usage
Clone the repository:


git clone https://github.com/your-username/NLTK-Chatbot.git
cd NLTK-Chatbot
Run the chatbot:


python NLTK_AI_Chatbot.py
Start chatting! Example:

vbnet
Copy code
Hello! I'm your chatbot. Type 'quit' to exit.
You: hi
ChatBot: Hello!
You: tell me a joke
ChatBot: Why don’t scientists trust atoms? Because they make up everything!
You: quit
ChatBot: Goodbye! Have a great day!
Example Code Snippet
python
Copy code
from nltk.chat.util import Chat, reflections

pairs = [
    [r"hi|hello|hey", ["Hello!", "Hey there!"]],
    [r"quit|bye|goodbye", ["Goodbye! Have a nice day!"]]
]

chatbot = Chat(pairs, reflections)
chatbot.converse()
Contributing
Contributions are welcome! You can add more conversation patterns, jokes, or integrate external APIs for advanced functionality.

License
This project is open source and available under the MIT License.

Author
[Lakshya jain] – passionate about AI and NLP