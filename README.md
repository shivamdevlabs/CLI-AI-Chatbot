# 🤖 Shivputra AI - My Personal Terminal Chatbot

Welcome to my CLI (Command Line Interface) AI project! This is a simple but powerful chatbot that lives right inside the computer terminal. I built this so I could quickly chat with an AI without needing to open a web browser.

## 📖 The Story: How I Built This

I wanted to make my own AI assistant, so I decided to build one using Python. Here is the step-by-step journey of how this program came to life in very simple words:

1. **The Brains of the Operation:**
   Instead of building a brand-new AI from scratch (which is super hard!), I decided to connect my program to Google's Gemini AI. To do this, I used a Python library that lets my code talk directly to Google's servers.

2. **Keeping Secrets Safe:**
   To talk to Google's AI, I needed a special "API Key" (which is basically a secret password). I didn't want to leave this password out in the open in my code. So, I used a clever trick called `dotenv`. This lets me hide my secret key in a special, hidden `.env` file that the code can read safely behind the scenes.

3. **Teaching It to Listen:**
   I wrote a loop in the code that constantly waits for me to type something. But I didn't want the AI to answer _everything_. I gave it a "wake word". Now, the AI only wakes up and responds if I start my sentence with `"hey"`. If I forget to say "hey", it politely reminds me!

4. **Remembering the Conversations:**
   I wanted to keep a record of all the cool things the AI and I talked about. So, I added a neat little feature to the code: every time I ask a question and the AI answers, it automatically saves our entire conversation into a simple text file called `chat_history.txt`. Now I have a permanent diary of my chats!

5. **Making Life Easier (The 1-Click Launch):**
   Typing terminal commands like `python main.py` every time I wanted to chat was getting a bit annoying. So, I created a simple Windows file called `Start_ShivputraAI.bat`. Now, I just double-click that file (or a shortcut I placed on my desktop), and the chatbot opens instantly, ready to talk!

## 🚀 How to Run It

If you want to run this project yourself, here is all you need to do:

1. Make sure you have **Python** installed on your computer.
2. Open your terminal in this project folder and install the necessary tools by typing:
   ```bash
   pip install -r requirements.txt
   ```
3. Create a new file named `.env` in this folder and put your Google API key inside it like this:
   ```env
   API_KEY=your_actual_api_key_here
   ```
4. Double-click the **`Start_ShivputraAI.bat`** file, type "hey" followed by your question, and enjoy chatting!

---

_Built with ❤️ and Python._
