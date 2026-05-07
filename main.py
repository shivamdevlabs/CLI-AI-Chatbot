from google import genai
from dotenv import load_dotenv
import os

load_dotenv()
API_KEY = os.getenv("API_KEY")

client = genai.Client(api_key=API_KEY)


def shivputraAI():
    while True:
        prompt = input(">>> User Said: ")
        if prompt.lower() == "exit":
            break

        # Check for wake word
        if not prompt.lower().startswith("hey"):
            print("Shivputra AI: Please say 'hey' to wake me up.")
            continue

        # Extract the actual question
        question = prompt[3:].strip()

        if not question:
            print("Shivputra AI: Please ask a question.")
            continue

        try:
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=question,
            )
            ai_response = response.text
            print("Shivputra AI: ", ai_response)

            # Save the conversation to a text file
            with open("chat_history.txt", "a", encoding="utf-8") as f:
                f.write(f"User: {prompt}\n")
                f.write(f"Shivputra AI: {ai_response}\n\n")
        except Exception as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    shivputraAI()
